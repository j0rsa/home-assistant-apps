"""Home Assistant Ingress front end for ThirtyFile.

ThirtyFile can't be served under a sub-path and has no "trusted header" sign-in, both of
which Ingress needs. This proxy sits between the Supervisor's Ingress and ThirtyFile
(127.0.0.1:8080) and provides them:

* Sign-in: everyone who opens the sidebar panel uses one shared ThirtyFile account
  (``admin``). The proxy keeps that account's session on the server side (also across
  restarts) and adds it to every request; the browser never holds a ThirtyFile session.
  The account's password is the app's ``admin_password`` option (or the one generated on
  the first start), which the user also uses for WebDAV, SFTP and confirmations. If it no
  longer works (changed inside ThirtyFile), the proxy sets it back to the option's value
  with ThirtyFile's own CLI; two-factor sign-in on this account is turned off likewise.
* Sub-path: HTML, CSS and redirects are rewritten to the Ingress prefix, a small script
  (/__ha_ingress.js) points the app's own requests and links at the prefix, and the React
  Router gets the prefix as its basename.
* Home Assistant folders: once signed in, each mapped folder is added as a space owned by
  the shared account (once; later starts leave them alone).

Only the Supervisor (172.30.32.2) may connect, as Home Assistant recommends for Ingress.

``proxy.py --self-check`` fetches the running ThirtyFile's web app and verifies that the
rewrites still find what they need, so an upstream change that would break Ingress fails
the image build instead of shipping.
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import re
import sys
from pathlib import Path

import aiohttp
from aiohttp import web

UPSTREAM = os.environ.get("TF_UPSTREAM", "http://127.0.0.1:8080")
LISTEN_PORT = int(os.environ.get("TF_INGRESS_PORT", "8099"))
ALLOWED_PEERS = set(os.environ.get("TF_INGRESS_ALLOWED", "172.30.32.2").split(","))
STATE_DIR = Path(os.environ.get("TF_INGRESS_STATE", "/data/thirtyfile-ingress"))
SECRET_FILE = STATE_DIR / "admin.secret"
SESSION_FILE = STATE_DIR / "session"
# Written by run.sh when the admin_password option changed: sign in with (or set) the new
# password instead of reusing the saved session
APPLY_PASSWORD = STATE_DIR / "apply-password"
FOLDERS_MARKER = Path(os.environ.get("THIRTYFILE_DATA", "/data/thirtyfile")) / ".ha-folder-spaces"
ONLY_FOLDERS_MARKER = Path(os.environ.get("THIRTYFILE_DATA", "/data/thirtyfile")) / ".ha-only-folders"
# The space the sidebar panel opens in
START_SPACE = "Home Assistant"
ACCOUNT = "admin"
HA_FOLDERS = [
    ("Home Assistant", "/homeassistant"),
    ("Share", "/share"),
    ("Media", "/media"),
    ("Backup", "/backup"),
    ("SSL", "/ssl"),
    ("App configs", "/app_configs"),
    ("Local apps", "/local_apps"),
]

PREFIX_RE = re.compile(r"/api/hassio_ingress/[A-Za-z0-9_-]+")
SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}
# Request headers not passed to ThirtyFile: hop-by-hop, the browser's own session and
# origin (checked here instead), and what the Supervisor/Home Assistant add
DROP_REQUEST = {
    "host", "cookie", "origin", "referer", "connection", "keep-alive", "upgrade", "te", "trailer",
    "transfer-encoding", "proxy-authorization", "proxy-connection", "accept-encoding",
    "x-ingress-path", "x-hass-source", "x-forwarded-for", "x-forwarded-host", "x-forwarded-proto",
    "x-forwarded-prefix", "x-remote-user-id", "x-remote-user-name", "x-remote-user-display-name",
    "x-remote-user-groups",
}
DROP_RESPONSE = {"connection", "keep-alive", "transfer-encoding", "set-cookie", "content-length", "content-encoding"}

# --- rewriting ------------------------------------------------------------------------
ATTR_RE = re.compile(r"""(\s(?:src|href|action|poster)\s*=\s*["'])/(?!/)""", re.IGNORECASE)
SCRIPT_BLOCK_RE = re.compile(r"(<script\b[^>]*>)(.*?)(</script\s*>)", re.IGNORECASE | re.DOTALL)
TAG_RE = re.compile(r"<[A-Za-z][^>]*>")
CSS_URL_RE = re.compile(r"""url\(\s*(["']?)/(?!/)""")
# function BrowserRouter({basename, children, ...}): the only function parameter that
# destructures `basename` without a default (Router's has `basename = "/"`). Give it the
# Ingress prefix as its default. Object literals such as `{basename: e, children: t}`
# passed on to Router must not match: a default there would be a syntax error.
ROUTER_RE = re.compile(r"(function\s*[A-Za-z_$]?[\w$]*\s*\(\s*)\{basename:([A-Za-z_$][\w$]*),children:")
# window.location.replace("/login…") and friends can't be intercepted by a script
NAV_RE = re.compile(r"""location\.(replace|assign)\((["'`])/(?!/)""")

SHIM = r"""(function () {
  var P = __PREFIX__;
  if (window.__HA_INGRESS__) return;
  window.__HA_INGRESS__ = P;
  function under(u) { return u === P || u.indexOf(P + "/") === 0 || u.indexOf(P + "?") === 0 || u.indexOf(P + "#") === 0; }
  function fix(u) {
    if (typeof u !== "string" || !u) return u;
    if (u.charAt(0) === "/" && u.charAt(1) !== "/") return under(u) ? u : P + u;
    var o = location.origin;
    if (u.indexOf(o + "/") === 0) { var r = u.slice(o.length); return under(r) ? u : o + P + r; }
    return u;
  }
  window.__HA_INGRESS_FIX__ = fix;
  var oFetch = window.fetch;
  window.fetch = function (input, init) {
    if (typeof input === "string") input = fix(input);
    else if (input instanceof URL) input = fix(input.href);
    else if (input instanceof Request) { var nu = fix(input.url); if (nu !== input.url) input = new Request(nu, input); }
    return oFetch.call(this, input, init);
  };
  var oOpen = XMLHttpRequest.prototype.open;
  XMLHttpRequest.prototype.open = function (m, u) {
    arguments[1] = u instanceof URL ? fix(u.href) : fix(u);
    return oOpen.apply(this, arguments);
  };
  var ATTRS = { src: 1, href: 1, action: 1, poster: 1, formaction: 1 };
  var oSet = Element.prototype.setAttribute;
  Element.prototype.setAttribute = function (n, v) {
    if (typeof v === "string" && ATTRS[String(n).toLowerCase()]) v = fix(v);
    return oSet.call(this, n, v);
  };
  [[window.HTMLImageElement, "src"], [window.HTMLScriptElement, "src"], [window.HTMLLinkElement, "href"],
   [window.HTMLAnchorElement, "href"], [window.HTMLAreaElement, "href"], [window.HTMLSourceElement, "src"],
   [window.HTMLMediaElement, "src"], [window.HTMLIFrameElement, "src"], [window.HTMLEmbedElement, "src"],
   [window.HTMLObjectElement, "data"], [window.HTMLFormElement, "action"], [window.HTMLVideoElement, "poster"],
   [window.HTMLButtonElement, "formAction"], [window.HTMLInputElement, "formAction"]].forEach(function (p) {
    if (!p[0]) return;
    var d = Object.getOwnPropertyDescriptor(p[0].prototype, p[1]);
    if (!d || !d.set) return;
    Object.defineProperty(p[0].prototype, p[1], {
      configurable: true, enumerable: d.enumerable, get: d.get,
      set: function (v) { d.set.call(this, typeof v === "string" ? fix(v) : v); }
    });
  });
  var oWinOpen = window.open;
  window.open = function (u) { if (typeof u === "string") arguments[0] = fix(u); return oWinOpen.apply(this, arguments); };
  var oPush = history.pushState, oReplace = history.replaceState;
  history.pushState = function (s, t, u) { return oPush.call(this, s, t, typeof u === "string" ? fix(u) : u); };
  history.replaceState = function (s, t, u) { return oReplace.call(this, s, t, typeof u === "string" ? fix(u) : u); };
  if (navigator.sendBeacon) {
    var oBeacon = navigator.sendBeacon.bind(navigator);
    navigator.sendBeacon = function (u, d) { return oBeacon(fix(u), d); };
  }
  ["Worker", "SharedWorker", "EventSource"].forEach(function (k) {
    var C = window[k];
    if (!C) return;
    var W = function (u, o) { return new C(typeof u === "string" ? fix(u) : (u instanceof URL ? fix(u.href) : u), o); };
    W.prototype = C.prototype;
    window[k] = W;
  });
})();
"""


def rewrite_html(html: str, prefix: str) -> str:
    def tags(text: str) -> str:
        return TAG_RE.sub(lambda m: ATTR_RE.sub(lambda a: a.group(1) + prefix + "/", m.group(0)), text)

    out, pos = [], 0
    for m in SCRIPT_BLOCK_RE.finditer(html):
        out.append(tags(html[pos:m.start()]))
        # Only the opening tag; inline script bodies are left alone (their CSP hashes must match)
        out.append(tags(m.group(1)) + m.group(2) + m.group(3))
        pos = m.end()
    out.append(tags(html[pos:]))
    html = "".join(out)
    shim = f'<script src="{prefix}/__ha_ingress.js"></script>'
    return re.sub(r"(<head\b[^>]*>)", lambda m: m.group(1) + shim, html, count=1, flags=re.IGNORECASE)


def rewrite_css(css: str, prefix: str) -> str:
    return CSS_URL_RE.sub(lambda m: "url(" + m.group(1) + prefix + "/", css)


def rewrite_js(js: str) -> tuple[str, int]:
    js, routers = ROUTER_RE.subn(lambda m: m.group(1) + "{basename:" + m.group(2) + "=window.__HA_INGRESS__,children:", js)
    js = NAV_RE.sub(lambda m: "location." + m.group(1) + "(window.__HA_INGRESS__+" + m.group(2) + "/", js)
    return js, routers


# --- the shared ThirtyFile session ----------------------------------------------------
class SharedSession:
    """Signs in as the shared account and keeps its session cookie (server side only)."""

    def __init__(self, http: aiohttp.ClientSession):
        self.http = http
        self.cookie: str | None = self.load_session()
        self.lock = asyncio.Lock()

    @staticmethod
    def read_secret() -> str:
        return SECRET_FILE.read_text().strip()

    @staticmethod
    def load_session() -> str | None:
        try:
            return SESSION_FILE.read_text().strip() or None
        except OSError:
            return None

    @staticmethod
    def save_session(value: str | None) -> None:
        STATE_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
        tmp = SESSION_FILE.with_suffix(".tmp")
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(value or "")
        os.replace(tmp, SESSION_FILE)

    def remember(self, cookie: str | None) -> None:
        if cookie and cookie != self.cookie:
            self.cookie = cookie
            self.save_session(cookie)

    async def session_works(self, cookie: str) -> bool:
        async with self.http.get(f"{UPSTREAM}/api/auth/me", headers={"Cookie": f"tf_session={cookie}"}) as r:
            if r.status != 200:
                return False
            me = await r.json(content_type=None)
            return me.get("username") == ACCOUNT and not me.get("must_change_password")

    async def _login(self, password: str) -> tuple[int, dict, str | None]:
        async with self.http.post(f"{UPSTREAM}/api/auth/login", json={"username": ACCOUNT, "password": password}) as r:
            body = await r.json(content_type=None) if r.content_type == "application/json" else {}
            return r.status, body or {}, cookie_from(r)

    async def _cli(self, *args: str, stdin: str | None = None) -> bool:
        proc = await asyncio.create_subprocess_exec(
            "thirtyfile", *args, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT
        )
        out, _ = await proc.communicate((stdin + "\n").encode() if stdin is not None else None)
        ok = proc.returncode == 0
        log.log(logging.INFO if ok else logging.ERROR, "thirtyfile %s: %s", args[0], out.decode(errors="replace").strip()[-300:])
        return ok

    async def ensure(self, force: bool = False) -> str | None:
        async with self.lock:
            if self.cookie and not force:
                return self.cookie
            self.cookie = None
            password = self.read_secret()
            status, body, cookie = await self._login(password)
            if status == 200 and body.get("two_factor"):
                log.warning(
                    "Two-factor sign-in is on for '%s', which the sidebar panel can't answer; turning it off. "
                    "For two-factor sign-in, use another account for direct access.", ACCOUNT
                )
                await self._cli("reset-two-factor", ACCOUNT)
                status, body, cookie = await self._login(password)
            if status != 200 or not cookie:
                log.warning(
                    "Setting the '%s' password to the app's admin_password (it was different). As with any "
                    "password change, ThirtyFile signs that account out elsewhere and removes its app passwords", ACCOUNT
                )
                if not await self._cli("reset-password", ACCOUNT, stdin=password):
                    return None
                status, body, cookie = await self._login(password)
            if status != 200 or not cookie or body.get("two_factor"):
                log.error("Could not sign in as '%s' (HTTP %s)", ACCOUNT, status)
                return None
            if body.get("must_change_password"):
                # Set by reset-password. Confirm the same password (from the app option) so the
                # panel isn't stuck on "choose a new password"
                async with self.http.put(
                    f"{UPSTREAM}/api/auth/password", json={"current": password, "new": password}, headers={"Cookie": f"tf_session={cookie}"}
                ) as r:
                    if r.status >= 300:
                        log.error("Could not confirm the '%s' password (HTTP %s): %s", ACCOUNT, r.status, (await r.text())[:200])
                        return None
            self.remember(cookie)
            log.info("Signed in to ThirtyFile as '%s' for Ingress", ACCOUNT)
            return cookie

    async def add_ha_folders(self) -> None:
        if FOLDERS_MARKER.exists():
            return
        cookie = await self.ensure()
        if not cookie:
            return
        added = 0
        for name, path in HA_FOLDERS:
            if not os.path.isdir(path):
                continue
            async with self.http.post(
                f"{UPSTREAM}/api/drives", json={"name": name, "source_path": path}, headers={"Cookie": f"tf_session={cookie}"}
            ) as r:
                if r.status in (200, 201):
                    added += 1
                    log.info("Added %s as the space '%s'", path, name)
                elif r.status == 409:
                    log.info("%s is already shown as a space", path)
                else:
                    log.warning("Could not add %s as a space (HTTP %s): %s", path, r.status, (await r.text())[:200])
        FOLDERS_MARKER.touch()
        log.info("Home Assistant folders added as spaces: %d", added)


    async def api(self, method: str, path: str, **kwargs) -> tuple[int, object]:
        cookie = await self.ensure()
        if not cookie:
            return 503, None
        async with self.http.request(method, f"{UPSTREAM}/api{path}", headers={"Cookie": f"tf_session={cookie}"}, **kwargs) as r:
            body = await r.json(content_type=None) if r.content_type == "application/json" else await r.text()
            return r.status, body

    async def space_is_empty(self, drive: dict) -> bool:
        """Nothing in the space, not even in its trash"""
        status, children = await self.api("GET", f"/nodes/{drive['root_id']}/children")
        if status != 200 or children:
            return False
        status, trash = await self.api("GET", "/trash")
        return status == 200 and isinstance(trash, dict) and not any(i.get("drive_id") == drive["id"] for i in trash.get("items", []))

    async def only_ha_folders(self) -> None:
        """Once: the panel shows just the Home Assistant folders, as File Browser did. ThirtyFile's own
        spaces, "My files" (the account's personal space) and "All files" (the space for everyone),
        are kept in the app's /data and only make the panel confusing here. Each goes only while it
        is empty, so nothing is deleted; both can be brought back in the Control panel."""
        if ONLY_FOLDERS_MARKER.exists():
            return
        status, me = await self.api("GET", "/auth/me")
        status_drives, drives = await self.api("GET", "/drives")
        if status != 200 or status_drives != 200 or not isinstance(me, dict) or not isinstance(drives, list):
            log.warning("Could not read the ThirtyFile account and spaces (HTTP %s/%s)", status, status_drives)
            return
        if me.get("root_id"):
            # ThirtyFile itself refuses to remove a personal space that holds anything
            status, job = await self.api("DELETE", f"/admin/users/{me['id']}/personal-space")
            if status == 200 and isinstance(job, dict) and job.get("state") == "done":
                log.info("Removed the empty 'My files' of '%s': the panel shows the Home Assistant folders", ACCOUNT)
            else:
                error = job.get("error") if isinstance(job, dict) else job
                log.info("Kept 'My files' of '%s', which holds files (%s)", ACCOUNT, str(error)[:200])
        settings: dict[str, bool] = {"personal_spaces": False}
        company = next((d for d in drives if d.get("kind") == "company" and not d.get("disabled")), None)
        if company:
            if await self.space_is_empty(company):
                settings["shared_enabled"] = False
                log.info("Turned off the empty 'All files' space")
            else:
                log.info("Kept the 'All files' space, which holds files")
        status, body = await self.api("PATCH", "/admin/settings", json=settings)
        if status >= 300:
            log.warning("Could not change the ThirtyFile settings (HTTP %s): %s", status, str(body)[:200])
            return
        ONLY_FOLDERS_MARKER.touch()

    async def start_folder(self) -> str | None:
        status, drives = await self.api("GET", "/drives")
        if status != 200 or not isinstance(drives, list):
            return None
        return next((d["root_id"] for d in drives if d.get("kind") == "team" and d.get("name") == START_SPACE and not d.get("disabled")), None)


def cookie_from(resp: aiohttp.ClientResponse) -> str | None:
    for header in resp.headers.getall("Set-Cookie", []):
        name, _, rest = header.partition("=")
        if name.strip() == "tf_session":
            value = rest.split(";", 1)[0].strip()
            return value or None
    return None


# --- request handling -----------------------------------------------------------------
def expected_origin(request: web.Request) -> str:
    proto = request.headers.get("X-Forwarded-Proto", request.scheme).split(",")[0].strip()
    host = request.headers.get("X-Forwarded-Host", request.host).split(",")[0].strip()
    return f"{proto}://{host}"


async def health(request: web.Request) -> web.Response:
    try:
        async with request.app["http"].get(f"{UPSTREAM}/api/health") as r:
            ok = r.status == 200
    except aiohttp.ClientError:
        ok = False
    return web.json_response({"ok": ok}, status=200 if ok else 503)


async def handle(request: web.Request) -> web.StreamResponse:
    if request.path == "/__health":
        # Used by the container's HEALTHCHECK; reveals nothing but up/down
        return await health(request)
    if request.remote not in ALLOWED_PEERS:
        return web.Response(status=403, text="Only Home Assistant Ingress may connect here.")
    prefix = request.headers.get("X-Ingress-Path", "").rstrip("/")
    if not PREFIX_RE.fullmatch(prefix):
        return web.Response(status=400, text="Open ThirtyFile from the Home Assistant sidebar.")
    if request.path == "/__ha_ingress.js":
        return web.Response(
            text=SHIM.replace("__PREFIX__", json.dumps(prefix)),
            content_type="application/javascript",
            headers={"Cache-Control": "no-store"},
        )
    if request.path == "/api/auth/logout" and request.method == "POST":
        # The account is shared and signed in by Home Assistant: nothing to sign out of
        return web.Response(status=204)
    if request.method not in SAFE_METHODS:
        origin = request.headers.get("Origin")
        if origin and origin != expected_origin(request):
            return web.Response(status=403, text="Cross-origin request refused.")

    shared: SharedSession = request.app["shared"]
    cookie = await shared.ensure()
    if not cookie:
        return web.Response(status=503, text="ThirtyFile isn't ready yet, or Ingress couldn't sign in; see the app's log.")

    if request.path == "/" and request.method == "GET":
        # Opening the panel: start in the Home Assistant folder rather than the first space by name
        try:
            start = await shared.start_folder()
        except (aiohttp.ClientError, ValueError) as err:
            log.debug("Could not look up the start folder: %s", err)
            start = None
        if start:
            return web.Response(status=302, headers={"Location": f"{prefix}/files/{start}", "Cache-Control": "no-store"})

    headers = {k: v for k, v in request.headers.items() if k.lower() not in DROP_REQUEST}
    headers["Accept-Encoding"] = "identity"
    url = f"{UPSTREAM}{request.rel_url.path_qs}"
    replayable = request.method in SAFE_METHODS or not request.can_read_body
    data = request.content if request.can_read_body else None
    http: aiohttp.ClientSession = request.app["http"]

    for attempt in (1, 2):
        headers["Cookie"] = f"tf_session={cookie}"
        try:
            upstream = await http.request(request.method, url, headers=headers, data=data, allow_redirects=False)
        except aiohttp.ClientError as err:
            return web.Response(status=502, text=f"ThirtyFile is unreachable: {err}")
        if upstream.status == 401 and attempt == 1 and replayable:
            upstream.release()
            cookie = await shared.ensure(force=True)
            if not cookie:
                return web.Response(status=503, text="Ingress couldn't sign in to ThirtyFile; see the app's log.")
            continue
        break

    async with upstream:
        shared.remember(cookie_from(upstream))
        out_headers = {k: v for k, v in upstream.headers.items() if k.lower() not in DROP_RESPONSE}
        location = upstream.headers.get("Location")
        if location:
            if location.startswith(UPSTREAM + "/"):
                location = location[len(UPSTREAM):]
            if location.startswith("/") and not location.startswith("//") and not location.startswith(prefix + "/"):
                location = prefix + location
            out_headers["Location"] = location

        ctype = upstream.headers.get("Content-Type", "").split(";")[0].strip().lower()
        rewritable = ctype in ("text/html", "text/css", "application/javascript", "text/javascript")
        if request.method != "HEAD" and upstream.status == 200 and rewritable:
            text = (await upstream.read()).decode("utf-8", errors="surrogateescape")
            if ctype == "text/html":
                text = rewrite_html(text, prefix)
            elif ctype == "text/css":
                text = rewrite_css(text, prefix)
            else:
                text, routers = rewrite_js(text)
                if routers:
                    log.debug("Gave the router the Ingress prefix in %s", request.path)
            for k in ("ETag", "Last-Modified"):
                out_headers.pop(k, None)
            return web.Response(status=upstream.status, headers=out_headers, body=text.encode("utf-8", errors="surrogateescape"))

        resp = web.StreamResponse(status=upstream.status, headers=out_headers)
        if upstream.headers.get("Content-Length") and request.method != "HEAD":
            resp.content_length = int(upstream.headers["Content-Length"])
        await resp.prepare(request)
        async for chunk in upstream.content.iter_chunked(64 * 1024):
            await resp.write(chunk)
        await resp.write_eof()
        return resp


# --- self-check -----------------------------------------------------------------------
async def self_check() -> int:
    """Verifies the rewrites still apply to the running ThirtyFile's web app."""
    asset_re = re.compile(r"""["'`(](/assets/[\w.\-]+\.js)|["'`]\./([\w\-]+-[\w\-]{8}\.js)""")
    async with aiohttp.ClientSession() as http:
        for _ in range(60):
            try:
                async with http.get(f"{UPSTREAM}/api/health") as r:
                    if r.status == 200:
                        break
            except aiohttp.ClientError:
                pass
            await asyncio.sleep(0.5)
        async with http.get(f"{UPSTREAM}/") as r:
            index = await r.text()
        html = rewrite_html(index, "/api/hassio_ingress/SELFCHECK")
        problems = []
        if '<script src="/api/hassio_ingress/SELFCHECK/__ha_ingress.js"></script>' not in html:
            problems.append("could not add the Ingress script to index.html")
        outside_scripts = SCRIPT_BLOCK_RE.sub(lambda m: m.group(1) + m.group(3), html)
        if re.search(r"""\s(?:src|href)\s*=\s*["']/(?!/|api/hassio_ingress/SELFCHECK/)""", outside_scripts):
            problems.append("index.html still has root-absolute links")
        seen, todo, routers = set(), [p for m in asset_re.finditer(index) for p in m.groups() if p], 0
        while todo:
            p = todo.pop()
            p = p if p.startswith("/") else "/assets/" + p
            if p in seen:
                continue
            seen.add(p)
            async with http.get(f"{UPSTREAM}{p}") as r:
                if r.status != 200:
                    continue
                js = await r.text()
            routers += rewrite_js(js)[1]
            todo += [q for m in asset_re.finditer(js) for q in m.groups() if q]
        if routers != 1:
            problems.append(f"found the router's basename {routers} times in {len(seen)} scripts (expected 1)")
    if problems:
        print("Ingress self-check FAILED: " + "; ".join(problems))
        return 1
    print(f"Ingress self-check OK: index.html rewritten, router basename patched once across {len(seen)} scripts")
    return 0


# --- startup --------------------------------------------------------------------------
log = logging.getLogger("ingress")


async def main() -> None:
    logging.basicConfig(level=os.environ.get("TF_INGRESS_LOG", "INFO"), format="[ingress] %(levelname)s: %(message)s", stream=sys.stdout)
    if not SECRET_FILE.exists():
        log.error("%s is missing; the app's start script creates it", SECRET_FILE)
        sys.exit(1)
    http = aiohttp.ClientSession(
        # Bodies pass through as they are; the proxy's own API calls ask for uncompressed ones
        auto_decompress=False, headers={"Accept-Encoding": "identity"}, cookie_jar=aiohttp.DummyCookieJar(), timeout=aiohttp.ClientTimeout(total=None, sock_connect=10)
    )
    app = web.Application(client_max_size=0)
    app["http"] = http
    app["shared"] = SharedSession(http)
    app.router.add_route("*", "/{path:.*}", handle)
    runner = web.AppRunner(app, access_log=None)
    await runner.setup()
    await web.TCPSite(runner, "0.0.0.0", LISTEN_PORT).start()
    log.info("Listening for Home Assistant Ingress on port %d", LISTEN_PORT)

    async def warm_up() -> None:
        for _ in range(120):
            try:
                async with http.get(f"{UPSTREAM}/api/health") as r:
                    if r.status == 200:
                        break
            except aiohttp.ClientError:
                pass
            await asyncio.sleep(1)
        shared: SharedSession = app["shared"]
        # A session saved before the restart is reused while it still works, so the password
        # is only needed now and then
        changed = APPLY_PASSWORD.exists()
        if changed or (shared.cookie and not await shared.session_works(shared.cookie)):
            shared.cookie = None
        elif shared.cookie:
            log.info("Reusing the saved ThirtyFile session for Ingress")
        if await shared.ensure():
            if changed:
                APPLY_PASSWORD.unlink(missing_ok=True)
                log.info("The 'admin' account now uses the admin_password option")
            await shared.add_ha_folders()
            try:
                await shared.only_ha_folders()
            except (aiohttp.ClientError, ValueError, KeyError) as err:
                log.warning("Could not tidy up ThirtyFile's own spaces: %s", err)
        if await self_check_quiet():
            log.info("Ingress rewrites match this ThirtyFile version")

    async def self_check_quiet() -> bool:
        try:
            code = await self_check()
        except Exception as err:  # never take the proxy down over the check
            log.warning("Ingress self-check could not run: %s", err)
            return False
        if code:
            log.error("Ingress self-check failed: parts of the sidebar panel may not work with this ThirtyFile version")
        return code == 0

    task = asyncio.create_task(warm_up())
    try:
        await asyncio.Event().wait()
    finally:
        task.cancel()
        await http.close()


if __name__ == "__main__":
    if "--self-check" in sys.argv[1:]:
        sys.exit(asyncio.run(self_check()))
    asyncio.run(main())

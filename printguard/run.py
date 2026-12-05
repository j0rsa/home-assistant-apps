"""Home Assistant app entry point for PrintGuard.

Translates the app options in /data/options.json into PrintGuard's
deployment-level environment variables, then replaces itself with the
upstream ``printguard`` command (exec), so PrintGuard runs as PID 1 and
receives SIGTERM from the Supervisor directly, exactly as in the upstream
image.

Everything else (cameras, MQTT, monitors, notifications, tokens...) is managed
in the PrintGuard dashboard and persisted by PrintGuard itself in
/data/state.json. This script never reads or writes that file.

Only the Python standard library is used; the upstream image ships Python.
Pass --dry-run to print the resulting environment changes without starting
PrintGuard.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

OPTIONS_FILE = Path(os.environ.get("PRINTGUARD_ADDON_OPTIONS", "/data/options.json"))
DATA_DIR = "/data"
PORT = "8000"
LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
DEFAULTS = {
    "log_level": "INFO",
    "allowed_origins": [],
    "plugins_enabled": False,
    "usb_camera_discovery": False,
}
# Variables this wrapper owns; shown by --dry-run. Values are not secrets.
MANAGED = ("LOG_LEVEL", "PRINTGUARD_ORIGINS", "PRINTGUARD_PLUGINS", "PRINTGUARD_CAMERAS", "PORT", "DATA_DIR", "TZ")
ORIGIN_RE = re.compile(r"^https?://[^\s,/?#@]+/?$", re.IGNORECASE)


def log(level: str, message: str) -> None:
    """Writes one wrapper log line to stderr, which the app log shows."""
    print(f"[printguard-app] {level}: {message}", file=sys.stderr, flush=True)


def load_options(path: Path) -> dict:
    """Reads the app options, falling back to defaults for anything missing or malformed."""
    options = dict(DEFAULTS)
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        log("WARNING", f"{path} not found, using default options")
        return options
    except (OSError, ValueError) as err:
        log("WARNING", f"could not read {path} ({type(err).__name__}), using default options")
        return options
    if not isinstance(raw, dict):
        log("WARNING", f"{path} is not a JSON object, using default options")
        return options
    for key, default in DEFAULTS.items():
        value = raw.get(key, default)
        if isinstance(default, bool) and not isinstance(value, bool):
            log("WARNING", f"option {key} is not a boolean, using {default}")
            value = default
        options[key] = value
    return options


def origins_value(entries: object) -> str:
    """Builds PRINTGUARD_ORIGINS from the allowed_origins list.

    Each entry must be a bare origin with an http:// or https:// scheme. Paths,
    queries, embedded credentials, whitespace and commas are rejected, since
    PrintGuard compares origins (scheme, host and port) only. Rejected entries
    are reported by position, not by value, so nothing sensitive is logged.
    """
    if not isinstance(entries, list):
        if entries not in (None, ""):
            log("WARNING", "allowed_origins is not a list, ignoring it")
        return ""
    accepted: list[str] = []
    for index, entry in enumerate(entries, start=1):
        origin = entry.strip() if isinstance(entry, str) else ""
        if not origin:
            continue
        if not ORIGIN_RE.match(origin) or not urlsplit(origin).hostname:
            log(
                "WARNING",
                f"allowed_origins entry {index} ignored: use a bare origin with its scheme, "
                "for example https://ha.example.com or https://ha.example.com:8123",
            )
            continue
        origin = origin.rstrip("/")
        if origin not in accepted:
            accepted.append(origin)
    return ",".join(accepted)


def build_environment(options: dict, base: dict[str, str]) -> dict[str, str]:
    """Returns the environment PrintGuard should start with."""
    env = dict(base)

    level = str(options["log_level"]).upper()
    if level not in LOG_LEVELS:
        log("WARNING", "log_level is not recognised, using INFO")
        level = "INFO"
    env["LOG_LEVEL"] = level

    origins = origins_value(options["allowed_origins"])
    if origins:
        env["PRINTGUARD_ORIGINS"] = origins
    else:
        env.pop("PRINTGUARD_ORIGINS", None)

    # Upstream only recognises the exact value "off"; unset keeps its default (on).
    if options["plugins_enabled"]:
        env.pop("PRINTGUARD_PLUGINS", None)
    else:
        env["PRINTGUARD_PLUGINS"] = "off"

    # Upstream registers passed-in USB cameras only when this is exactly "auto".
    env["PRINTGUARD_CAMERAS"] = "auto" if options["usb_camera_discovery"] else "off"

    # Fixed deployment settings. MODEL_DIR, STATIC_DIR, MEDIAMTX_* and PATH are
    # inherited unchanged from the upstream image. TZ is set by the Supervisor.
    env["PORT"] = PORT
    env["DATA_DIR"] = DATA_DIR
    return env


def main(argv: list[str]) -> int:
    """Configures the environment and execs PrintGuard."""
    dry_run = "--dry-run" in argv[1:]
    options = load_options(OPTIONS_FILE)
    env = build_environment(options, dict(os.environ))

    origins = env.get("PRINTGUARD_ORIGINS", "")
    log(
        "INFO",
        f"log_level={env['LOG_LEVEL']} "
        f"plugins={'on' if 'PRINTGUARD_PLUGINS' not in env else 'off'} "
        f"usb_camera_discovery={env['PRINTGUARD_CAMERAS']} "
        f"allowed_origins={len(origins.split(',')) if origins else 0}"
        f"{' (' + origins + ')' if origins else ''} "
        f"tz={env.get('TZ') or 'unset'}",
    )

    if dry_run:
        for key in MANAGED:
            print(f"{key}={env[key]}" if key in env else f"{key} (unset)")
        return 0

    # state.json holds camera, MQTT and printer credentials. PrintGuard already
    # writes it owner-only; also keep anything else created here private.
    os.umask(0o077)
    try:
        if os.stat(DATA_DIR).st_mode & 0o077:
            os.chmod(DATA_DIR, 0o700)
    except OSError as err:
        log("WARNING", f"could not restrict permissions on {DATA_DIR} ({type(err).__name__})")

    os.chdir("/app")
    log("INFO", "starting PrintGuard")
    # Resolved through the image PATH (/app/.venv/bin first), exactly like upstream CMD ["printguard"].
    os.execvpe("printguard", ["printguard"], env)  # noqa: S607
    return 1  # not reached


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# ThirtyFile

Self-hosted file manager that looks and works like Windows File Explorer, in your browser.

![Supports aarch64 Architecture][aarch64-shield]
![Supports amd64 Architecture][amd64-shield]

[ThirtyFile](https://github.com/ThirtyFile/ThirtyFile) gives you tabs, a folder tree, drag
and drop and right-click menus for the files on your Home Assistant host, plus share links
(password, expiry, download limit), WebDAV, SFTP, Office previews, version history, spaces
for people and teams, and sign-in with two-factor or single sign-on.

This app runs the official ThirtyFile server binary (pinned by version and digest) on the
Home Assistant base image.

## Installation

1. Add this repository to Home Assistant and install **ThirtyFile**.
2. Optionally set **Admin password** on the Configuration tab (used on the first start only).
3. Start the app and click **Open Web UI** (port `8088` by default).
4. Sign in as `admin`. Without an admin password, ThirtyFile creates a random one and prints
   it to this app's **Log** tab once. Change it right after signing in.

## Configuration

```yaml
admin_password: ""              # first start only; empty = random password in the log
storage_path: /share/thirtyfile # your files, as ordinary folders; under /share or /media
trash_days: 30                  # 0 keeps deleted items forever
max_upload_mb: 0                # 0 = no limit
secure_cookie: false            # true when reached over HTTPS (reverse proxy / tunnel)
trust_proxy: ""                 # addresses of that reverse proxy, e.g. 172.30.32.0/23
log_level: info                 # error | warn | info | debug | trace
```

Everything else (users, spaces, share links, storage locations, single sign-on, SFTP,
WebDAV, email) is configured in ThirtyFile's **Control panel** and kept by ThirtyFile.

## Where things are kept

| Path | Contents |
|---|---|
| `/data/thirtyfile` | Database, settings, `secret.key` (encrypts saved passwords), thumbnails. Part of the app's backup |
| `storage_path` (default `/share/thirtyfile`) | Your files as ordinary folders: `company`, `teams/<space>`, `users/<user>`. Back up `/share` (or `/media`) as well |

The Home Assistant folders `/share` and `/media` (read and write) and `/backup` (read-only)
are mapped into the app. To show one of them in ThirtyFile, add it under **Control panel ›
Storage locations**, for example `/media`.

## Access and security

- The web interface, API and WebDAV are on port `8088` and are protected by ThirtyFile's
  own sign-in (password, two-factor, passkeys or single sign-on). There is no Home
  Assistant sidebar panel: ThirtyFile doesn't support being served under a sub-path, which
  Ingress needs.
- To reach it from outside your home, put it behind HTTPS (for example a reverse proxy or
  Cloudflare Tunnel app), then turn on `secure_cookie` and set `trust_proxy` to the proxy's
  address. Don't port-forward plain HTTP.
- WebDAV clients sign in with an **app password** (account menu › App passwords), never the
  account password.
- SFTP (port `2022`) is off by default: publish the port on the Network tab and turn on
  SFTP in **Control panel › General › Apps and protocols**.
- The server runs as root inside the container so it can read and write the mapped Home
  Assistant folders.

Upstream licence: Apache-2.0. The notices of the bundled libraries are kept in the image
under `/usr/share/licenses/thirtyfile/`. Source: <https://github.com/ThirtyFile/ThirtyFile>.

[aarch64-shield]: https://img.shields.io/badge/aarch64-yes-green.svg
[amd64-shield]: https://img.shields.io/badge/amd64-yes-green.svg

---

## ⭐ Support this app

All the apps in this repository are maintained by one person. I check every upstream
update for security and that it still works before it ships, so you get updates on time.
If this app is useful to you, a little support goes a long way:

- **Like this app?** [Give the repository a ⭐ on GitHub](https://github.com/j0rsa/home-assistant-apps). It takes a second and helps other Home Assistant users find it.
- **Like it a lot?** I would appreciate it if you could buy me a coffee. It would help keep the updates coming.

[![Buy Me A Coffee](https://buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/j0rsa)
[![Donate with PayPal](https://www.paypalobjects.com/en_US/DK/i/btn/btn_donateCC_LG.gif)](https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=H337RKJSC4YG4&source=url)

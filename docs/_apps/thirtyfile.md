---
name: thirtyfile
title: ThirtyFile - File Manager
description: "Self-hosted file manager for Home Assistant that looks and works like Windows File Explorer, with read-write access to every Home Assistant folder, share links, WebDAV and SFTP."
category: Backup & Storage
version: 1.5.1
architectures:
  - amd64
  - aarch64
ports:
  - 8088
faq:
  - q: "What is the admin password?"
    a: "The one you set in admin_password before the first start. If it was empty, a random password was printed once to the app's Log tab on the first start. The option is used on the first start only; change the password inside ThirtyFile."
  - q: "Where are my Home Assistant folders?"
    a: "On the first start the app adds /homeassistant, /share, /media, /backup, /ssl, /app_configs and /local_apps as spaces owned by admin. They appear next to My files. A removed one can be added again under Control panel › Spaces › New folder space."
  - q: "Why is there no sidebar panel like File Browser Quantum has?"
    a: "ThirtyFile can't be served under a sub-path, which Home Assistant Ingress needs, and doesn't allow being embedded in another site. Use Open Web UI (port 8088); ThirtyFile has its own sign-in with two-factor and single sign-on."
  - q: "Why does WebDAV reject my password?"
    a: "WebDAV clients sign in with an app password, created under the account menu › App passwords, never with the account password."
---

# ThirtyFile

[ThirtyFile](https://github.com/ThirtyFile/ThirtyFile) is a self-hosted file manager that looks and works like Windows File Explorer, in your browser. This app runs the official ThirtyFile server (pinned by version and digest) on the Home Assistant base image and gives it read-write access to every main Home Assistant folder. It is meant as a replacement for File Browser Quantum.

## Features

- Every Home Assistant folder as a space, like drives in File Explorer
- Tabs, folder tree, drag and drop, right-click menus and keyboard shortcuts
- Share links with password, expiry date and download limit; receive files through a link
- WebDAV (map it as a drive) and SFTP
- Trash and earlier versions; preview Word, PowerPoint and Excel; edit text, Word and Excel online
- Sign-in with password, two-factor, passkeys, or Microsoft, Google, GitHub and OpenID Connect

## Installation

1. Add the J0rsa repository to Home Assistant
2. Install **ThirtyFile**, optionally set `admin_password`
3. Start the app and click **Open Web UI**
4. Sign in as `admin` (a random password is in the app log if you left it empty)

## Home Assistant folders

| Space | Folder |
|-------|--------|
| Home Assistant | `/homeassistant` |
| Share | `/share` |
| Media | `/media` |
| Backup | `/backup` |
| SSL | `/ssl` |
| App configs | `/app_configs` |
| Local apps | `/local_apps` |

All are read-write and added as spaces owned by `admin` on the first start. Deleted items go to a hidden `.thirtyfile-trash` folder inside each folder until the trash is emptied.

## Configuration

```yaml
admin_password: ""     # first start only
trash_days: 30
max_upload_mb: 0
secure_cookie: false   # true behind HTTPS
trust_proxy: ""        # reverse proxy addresses, e.g. 172.30.32.0/23
log_level: info
```

Users, spaces, share links, single sign-on, SFTP and WebDAV are configured in ThirtyFile's Control panel.

## Access

| Endpoint | URL |
|----------|-----|
| Web UI, API | `http://homeassistant.local:8088/` |
| WebDAV | `http://homeassistant.local:8088/dav/` (sign in with an app password) |
| SFTP (optional) | `homeassistant.local:2022` (publish the port and enable SFTP in the Control panel) |

## Data and backups

ThirtyFile's database, settings, `secret.key` and its own storage ("My files", "All files") are in the app's `/data` and part of its backup (cold). Files in the Home Assistant folders are backed up with those folders.

## Support

- Upstream: [https://github.com/ThirtyFile/ThirtyFile](https://github.com/ThirtyFile/ThirtyFile)
- App repository: [https://github.com/j0rsa/home-assistant-apps](https://github.com/j0rsa/home-assistant-apps)

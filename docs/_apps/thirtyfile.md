---
name: thirtyfile
title: ThirtyFile - File Manager
description: "Self-hosted file manager for Home Assistant that looks and works like Windows File Explorer: tabs, folder tree, share links, WebDAV, SFTP and Office previews."
category: Backup & Storage
version: 1.5.1
architectures:
  - amd64
  - aarch64
ports:
  - 8088
faq:
  - q: "What is the admin password?"
    a: "The one you set in admin_password before the first start. If it was empty, ThirtyFile created a random password and printed it once to the app's Log tab. The option is used on the first start only; change the password inside ThirtyFile."
  - q: "Why is there no sidebar panel?"
    a: "ThirtyFile doesn't support being served under a sub-path, which Home Assistant Ingress needs. Use Open Web UI (port 8088); ThirtyFile has its own sign-in with two-factor and single sign-on."
  - q: "How do I browse /media or /share?"
    a: "Both are mapped into the app. Add the folder under Control panel › Storage locations in ThirtyFile, for example /media."
  - q: "Why does WebDAV reject my password?"
    a: "WebDAV clients sign in with an app password, created under the account menu › App passwords, never with the account password."
---

# ThirtyFile

[ThirtyFile](https://github.com/ThirtyFile/ThirtyFile) is a self-hosted file manager that looks and works like Windows File Explorer, in your browser. This app runs the official ThirtyFile server (pinned by version and digest) on the Home Assistant base image.

## Features

- Tabs, folder tree, drag and drop, right-click menus and keyboard shortcuts
- Share links with password, expiry date and download limit; receive files through a link
- WebDAV (map it as a drive) and SFTP
- Preview Word, PowerPoint and Excel; edit text, Word and Excel online; earlier versions kept
- Personal, company and team spaces with roles and quotas; guests
- Sign-in with password, two-factor, passkeys, or Microsoft, Google, GitHub and OpenID Connect

## Installation

1. Add the J0rsa repository to Home Assistant
2. Install **ThirtyFile**, optionally set `admin_password`
3. Start the app and click **Open Web UI**
4. Sign in as `admin` (a random password is in the app log if you left it empty)

## Configuration

```yaml
admin_password: ""              # first start only
storage_path: /share/thirtyfile # under /share or /media
trash_days: 30
max_upload_mb: 0
secure_cookie: false            # true behind HTTPS
trust_proxy: ""                 # reverse proxy addresses, e.g. 172.30.32.0/23
log_level: info
```

Users, spaces, storage locations, share links, single sign-on, SFTP and WebDAV are configured in ThirtyFile's Control panel.

## Access

| Endpoint | URL |
|----------|-----|
| Web UI, API | `http://homeassistant.local:8088/` |
| WebDAV | `http://homeassistant.local:8088/dav/` (sign in with an app password) |
| SFTP (optional) | `homeassistant.local:2022` (publish the port and enable SFTP in the Control panel) |

## Data and backups

- `/data/thirtyfile`: database, settings and `secret.key`, included in the app's backup (cold)
- `storage_path` (default `/share/thirtyfile`): your files as ordinary folders; include `/share` in your backups

## Support

- Upstream: [https://github.com/ThirtyFile/ThirtyFile](https://github.com/ThirtyFile/ThirtyFile)
- App repository: [https://github.com/j0rsa/home-assistant-apps](https://github.com/j0rsa/home-assistant-apps)

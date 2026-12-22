---
name: thirtyfile
title: ThirtyFile - File Manager
description: "File manager for Home Assistant that looks and works like Windows File Explorer, in the sidebar with automatic sign-in and read-write access to every Home Assistant folder."
category: Backup & Storage
version: 1.5.3-1
architectures:
  - amd64
  - aarch64
ports: []
faq:
  - q: "Do I need a password?"
    a: "Not for the sidebar panel: it signs in to ThirtyFile's admin account by itself, and only Home Assistant administrators see it. The admin password (the admin_password option, or the one printed to the log on the first start) is for SFTP, direct sign-in and confirming actions such as creating WebDAV app passwords."
  - q: "Where are my Home Assistant folders?"
    a: "On the first start the app adds /homeassistant, /share, /media, /backup, /ssl, /app_configs and /local_apps as spaces. The panel opens in Home Assistant, and ThirtyFile's own empty \"My files\" and \"All files\" are turned off, so only these folders are listed. A removed one can be added again under Control panel › Spaces › New folder space."
  - q: "Why are the Home Assistant folders listed under Shared spaces?"
    a: "ThirtyFile is built for teams and calls every space that isn't someone's personal one a shared space. It doesn't make the folders public or shared with anyone: only the panel and the admin account can open them."
  - q: "How do I use WebDAV or share links with people outside Home Assistant?"
    a: "Publish port 8080 on the Network tab, create a user (or an app password for WebDAV) in ThirtyFile's Control panel, and set the Site URL under Control panel › General to the address people should use."
  - q: "Can it replace File Browser Quantum?"
    a: "Yes: it maps the same Home Assistant folders read-write and opens in the sidebar without a separate sign-in, and adds a trash, version history, share links and WebDAV."
---

# ThirtyFile

[ThirtyFile](https://github.com/ThirtyFile/ThirtyFile) is a self-hosted file manager that looks and works like Windows File Explorer. This app runs the official ThirtyFile server (pinned by version and digest) in the Home Assistant sidebar, signs you in automatically and gives it read-write access to every main Home Assistant folder. It is meant as a replacement for File Browser Quantum.

## Features

- Sidebar panel through Ingress, signed in automatically
- Every Home Assistant folder as a space, like drives in File Explorer
- Tabs, folder tree, drag and drop, right-click menus and keyboard shortcuts
- Trash and earlier versions; preview Word, PowerPoint and Excel; edit text, Word and Excel online
- Optional direct access for WebDAV, phones and share links; optional SFTP

## Installation

1. Add the J0rsa repository to Home Assistant
2. Install and start **ThirtyFile**
3. Open **ThirtyFile** in the sidebar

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

All are read-write and added as spaces on the first start. Deleted items go to a hidden `.thirtyfile-trash` folder inside each folder until the trash is emptied.

## Configuration

```yaml
admin_password: ""     # admin password for SFTP/direct sign-in/confirmations; empty = generated, in the log
trash_days: 30
max_upload_mb: 0
secure_cookie: false   # direct access behind HTTPS only
trust_proxy: ""        # direct access behind a reverse proxy only
log_level: info
```

## Access

| Way in | How |
|--------|-----|
| Sidebar panel | Home Assistant administrators, signed in automatically |
| Direct web, share links (optional) | Publish port 8080; `admin` with the admin password, or your own users |
| WebDAV (optional) | Port 8080, `/dav/`, with an app password |
| SFTP (optional) | Publish port 2022 and enable SFTP in the Control panel; account password |

## Data and backups

ThirtyFile's database, settings, `secret.key`, its own storage ("My files", "All files") and the panel's session are in the app's `/data` and part of its backup (cold). Files in the Home Assistant folders are backed up with those folders.

## Support

- Upstream: [https://github.com/ThirtyFile/ThirtyFile](https://github.com/ThirtyFile/ThirtyFile)
- App repository: [https://github.com/j0rsa/home-assistant-apps](https://github.com/j0rsa/home-assistant-apps)

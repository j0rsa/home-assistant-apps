# ThirtyFile

Self-hosted file manager that looks and works like Windows File Explorer, in the Home
Assistant sidebar.

![Supports aarch64 Architecture][aarch64-shield]
![Supports amd64 Architecture][amd64-shield]

[ThirtyFile](https://github.com/ThirtyFile/ThirtyFile) gives you tabs, a folder tree, drag
and drop and right-click menus for every Home Assistant folder, plus a trash and version
history, Office previews, WebDAV and SFTP. It is meant as a replacement for File Browser
Quantum.

This app runs the official ThirtyFile server binary (pinned by version and digest) on the
Home Assistant base image, behind a small Ingress proxy that adds what ThirtyFile doesn't
have on its own: running under the Home Assistant sidebar and signing you in automatically.

## Installation

1. Add this repository to Home Assistant and install **ThirtyFile**.
2. Optionally set **Admin password** on the Configuration tab (see below).
3. Start the app.
4. Open **ThirtyFile** in the sidebar. You are signed in automatically.

The sidebar panel is shown to Home Assistant administrators only, because it can read and
change every Home Assistant folder.

## Your Home Assistant folders

All main Home Assistant folders are mapped read-write. On the first start the app adds each
of them to ThirtyFile as a space, like drives in File Explorer, and the panel opens in
"Home Assistant":

| Space | Folder | Contents |
|---|---|---|
| Home Assistant | `/homeassistant` | Home Assistant configuration |
| Share | `/share` | Shared folder |
| Media | `/media` | Media folder |
| Backup | `/backup` | Home Assistant backups |
| SSL | `/ssl` | Certificates |
| App configs | `/app_configs` | Every app's public configuration |
| Local apps | `/local_apps` | Locally developed apps |

Changes made in ThirtyFile are made in the folder itself. Deleted items go to a hidden
`.thirtyfile-trash` folder in that folder and can be restored until the trash is emptied or
`trash_days` pass. ThirtyFile also keeps a small `.thirtyfile-space` marker (and, when used,
`.thirtyfile-versions` and `.thirtyfile-journal`) there.

Files changed outside ThirtyFile (by Home Assistant, Samba or another app) show up within
seconds; a file that is still being written appears once it has stopped changing. **Check
for changes** on a space refreshes it at once.

If you remove a space, add it again under **Control panel › Spaces › New folder space** with
the folder from the table.

ThirtyFile is built for teams, so it lists these under **Shared spaces**: spaces of more
than one person, as opposed to someone's personal one. That is only its name for them; it
doesn't make them public or shared with anyone. Who can open them is what the panel and the
`admin` account allow, nothing else.

ThirtyFile's own spaces, "My files" (each account's personal space) and "All files" (a
space for everyone), would keep files inside the app rather than in Home Assistant, so on
the first start the app removes the empty "My files" of `admin`, turns off the empty "All
files" and stops giving new accounts a "My files". Neither is removed if it holds anything.
To bring them back: **Control panel › General** ("All files", "My files" for new users) and
**Control panel › Users › admin** ("My files").

## How signing in works

**The sidebar panel opens by itself.** Home Assistant already checked who you are (and only
administrators see the panel), so the panel signs in to ThirtyFile's `admin` account without
asking. **Sign out** in ThirtyFile does nothing in the panel.

**Passwords stay for everything else.** The `admin` account's password is the **Admin
password** option. You need it for:

- confirming sensitive actions inside ThirtyFile (creating users, app passwords for WebDAV),
- SFTP and direct sign-in on port 8080 (if you publish them).

Leave the option empty and a password is created on the first start and printed once to this
app's **Log** tab. Change it with the option, not inside ThirtyFile: the panel always signs in
with the option's password and sets the account back to it if it differs. As with any password
change in ThirtyFile, changing it signs `admin` out elsewhere and removes its app passwords,
so create new ones afterwards.

Two-factor sign-in can't be answered by the panel, so the app turns it off for `admin` if it
gets turned on. For people who should use two-factor or their own password, create more users
under **Control panel › Users** (each with their own WebDAV app passwords and SFTP sign-in).

## Configuration

```yaml
admin_password: ""     # 'admin' account password (8+ characters); empty = generated, shown in the log once
trash_days: 30         # 0 keeps deleted items forever
max_upload_mb: 0       # 0 = no limit
secure_cookie: false   # direct access only: true when reached over HTTPS
trust_proxy: ""        # direct access only: addresses of that reverse proxy
log_level: info        # error | warn | info | debug | trace
```

Everything else (users, spaces, share links, storage locations, single sign-on, SFTP,
WebDAV, email) is configured in ThirtyFile's **Control panel** and kept by ThirtyFile.

## Direct access, WebDAV and share links (optional)

The sidebar panel needs no published port, and none is published by default. For WebDAV
clients, phones, other devices or **share links** that people outside Home Assistant can
open, publish port `8080` on the **Network** tab. That port uses ThirtyFile's own sign-in:
`admin` with the Admin password, or a user you created. WebDAV clients use an **app password**
(account menu › App passwords), never the account password. Then set **Site
URL** under Control panel › General to the address people should use, so share links point
there rather than at Home Assistant.

To reach it from outside your home, put it behind HTTPS (for example a reverse proxy or
Cloudflare Tunnel app), turn on `secure_cookie` and set `trust_proxy` to the proxy's address.
Don't port-forward plain HTTP.

SFTP (port `2022`) is off by default: publish the port and turn on SFTP in **Control panel ›
General › Apps and protocols**.

## Where ThirtyFile keeps its own data

| Path | Contents |
|---|---|
| `/data/thirtyfile` | Database, settings, `secret.key` (encrypts saved passwords), thumbnails |
| `/data/storage` | ThirtyFile's built-in storage: "My files", "All files" and spaces not made from a folder |
| `/data/thirtyfile-ingress` | The `admin` password and the panel's session, readable by the app only |

All of it is part of this app's backup (cold: the app is stopped briefly while it is backed
up). Files you keep in the Home Assistant folders are backed up with those folders.

## How the sidebar panel works

ThirtyFile itself can't run under the sub-path the sidebar uses, so the app's Ingress proxy
rewrites the page's links, points the app's requests at the sidebar's address and keeps the
panel's session on the server side. It only accepts connections from the Home Assistant
Supervisor. Every image build checks that these rewrites still fit the bundled ThirtyFile
version, so an update that would break the panel fails before it is published.

The server runs as root inside the container, as the Home Assistant folders belong to root.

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

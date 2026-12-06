# Borg

[Borg](https://borgui.com) is a web interface for [BorgBackup](https://www.borgbackup.org/). Browse archives, manage repositories, and restore individual files from your browser — no terminal required.

## Features

- Browse BorgBackup archives and restore files via the web UI
- Create and manage local or SSH-backed repositories
- Schedule automated backups with pre/post hooks
- Access Home Assistant's share, backup, and media folders as backup sources
- Ingress support — opens inside the HA sidebar, no extra port or login required

## Installation

1. Add the J0rsa repository to Home Assistant
2. Install **Borg**
3. Start the app — it opens via the HA sidebar (no extra credentials needed)

## Access

Borg opens through the Home Assistant ingress panel. HA handles authentication so no separate login is required.

## Backup Sources

The following Home Assistant folders are available as local mount points inside Borg:

| Path in Borg | Content |
|-----------------|---------|
| `/share` | HA share folder |
| `/backup` | HA backup snapshots |
| `/media` | HA media folder (read-only) |

Create repositories at local paths like `/share/borg-repos/my-repo` to keep backups on the HA host.

## Persistent Data

App state (database, SSH keys, Borg keyfiles) is stored under the app's private config directory and survives restarts and updates.

## Support

- Upstream project: [https://borgui.com](https://borgui.com)
- App repository: [https://github.com/j0rsa/home-assistant-apps](https://github.com/j0rsa/home-assistant-apps)

---

## ⭐ Support this app

All the apps in this repository are maintained by one person. I check every upstream
update for security and that it still works before it ships, so you get updates on time.
If this app is useful to you, a little support goes a long way:

- **Like this app?** [Give the repository a ⭐ on GitHub](https://github.com/j0rsa/home-assistant-apps). It takes a second and helps other Home Assistant users find it.
- **Like it a lot?** I would appreciate it if you could buy me a coffee. It would help keep the updates coming.

[![Buy Me A Coffee](https://buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/j0rsa)
[![Donate with PayPal](https://www.paypalobjects.com/en_US/DK/i/btn/btn_donateCC_LG.gif)](https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=H337RKJSC4YG4&source=url)

# Copyparty

[Copyparty](https://github.com/9001/copyparty) turns folders into a browser file server with resumable uploads, downloads, and WebDAV.

## Mapped folders

Matches `map:` in `config.yaml`:

| URL path | Container path | HA mount |
|----------|----------------|----------|
| `/app-config` | `/config` | `app_config:rw` |
| `/app-configs` | `/app_configs` | `all_app_configs:rw` |
| `/homeassistant` | `/homeassistant` | `homeassistant_config:rw` |
| `/share` | `/share` | `share:rw` |
| `/backup` | `/backup` | `backup:rw` |
| `/media` | `/media` | `media:rw` |
| `/ssl` | `/ssl` | `ssl:ro` |

> Home Assistant’s configuration folder is mapped as `homeassistant_config` (not legacy `config`), because `config` cannot be combined with `app_config`.

## Configuration

| Option | Description |
|--------|-------------|
| `password` | Password for the hardcoded `admin` account (full access) |
| `readonly_password` | Password for the hardcoded `readonly` account (read-only). Leave empty to disable |
| `anonymous_access` | `none`, `read`, or `readwrite` for guests |
| `enable_indexing` | File + media indexing |
| `server_name` | Name shown in the UI |

Accounts:
- `admin` — read/write/move/delete/admin on all volumes (`/ssl` is read-only)
- `readonly` — read-only on all volumes (enabled when `readonly_password` is set)

Advanced: place extra `*.conf` files in the app config folder (`/config` in the container).

## Access

- Web UI: `http://homeassistant.local:3923/`
- Paths: `/app-config`, `/app-configs`, `/homeassistant`, `/share`, `/backup`, `/media`, `/ssl` (read-only)

---

## ⭐ Support this app

All the apps in this repository are maintained by one person. I check every upstream
update for security and that it still works before it ships, so you get updates on time.
If this app is useful to you, a little support goes a long way:

- **Like this app?** [Give the repository a ⭐ on GitHub](https://github.com/j0rsa/home-assistant-apps). It takes a second and helps other Home Assistant users find it.
- **Like it a lot?** I would appreciate it if you could buy me a coffee. It would help keep the updates coming.

[![Buy Me A Coffee](https://buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/j0rsa)
[![Donate with PayPal](https://www.paypalobjects.com/en_US/DK/i/btn/btn_donateCC_LG.gif)](https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=H337RKJSC4YG4&source=url)

# Changelog

## 1.5.3

- Initial release, running the official ThirtyFile `1.5.3` server ([notes](https://github.com/ThirtyFile/ThirtyFile/releases/tag/v1.5.3))
- Sidebar panel through Home Assistant Ingress that signs in by itself (as `admin`; administrators only)
- `admin_password` option: the `admin` password for SFTP, direct sign-in and confirmations (generated and logged once if empty)
- All main Home Assistant folders mapped read-write (`/homeassistant`, `/share`, `/media`, `/backup`, `/ssl`, `/app_configs`, `/local_apps`) and added as spaces on the first start
- Optional direct access on port 8080 (web, WebDAV, share links) and SFTP on 2022, both off by default
- Database, settings and built-in storage in the app's `/data` (cold backups)

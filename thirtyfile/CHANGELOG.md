# Changelog

## 1.5.1

- Initial release, running the official ThirtyFile `1.5.1` server ([notes](https://github.com/ThirtyFile/ThirtyFile/releases/tag/v1.5.1))
- All main Home Assistant folders mapped read-write (`/homeassistant`, `/share`, `/media`, `/backup`, `/ssl`, `/app_configs`, `/local_apps`) and added as spaces owned by `admin` on the first start
- Web UI, WebDAV and API on port 8088 with ThirtyFile's own sign-in; optional SFTP on port 2022
- Database, settings and built-in storage in the app's `/data` (cold backups)

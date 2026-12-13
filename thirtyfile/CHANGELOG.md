# Changelog

## 1.5.1

- Initial release, running the official ThirtyFile `1.5.1` server ([notes](https://github.com/ThirtyFile/ThirtyFile/releases/tag/v1.5.1))
- Web UI, WebDAV and API on port 8088 with ThirtyFile's own sign-in; optional SFTP on port 2022
- Database and settings in the app's `/data` (cold backups); files in `/share/thirtyfile` by default
- `/share` and `/media` mapped read-write and `/backup` read-only, to add as storage locations

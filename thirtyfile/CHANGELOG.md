# Changelog

## 3.25

- Update upstream from `3.24` to `3.25` ([compare](https://github.com/home-assistant/docker-base/compare/v3.24...v3.25))
## 1.5.3-1

- The sidebar panel opens in the Home Assistant folder
- Only the Home Assistant folders are listed: on the first start the empty "My files" of `admin` is removed and the empty "All files" turned off (neither is touched if it holds anything; both can be brought back in the Control panel)

## 1.5.3

- Initial release, running the official ThirtyFile `1.5.3` server ([notes](https://github.com/ThirtyFile/ThirtyFile/releases/tag/v1.5.3))
- Sidebar panel through Home Assistant Ingress that signs in by itself (as `admin`; administrators only)
- `admin_password` option: the `admin` password for SFTP, direct sign-in and confirmations (generated and logged once if empty)
- All main Home Assistant folders mapped read-write (`/homeassistant`, `/share`, `/media`, `/backup`, `/ssl`, `/app_configs`, `/local_apps`) and added as spaces on the first start
- Optional direct access on port 8080 (web, WebDAV, share links) and SFTP on 2022, both off by default
- Database, settings and built-in storage in the app's `/data` (cold backups)

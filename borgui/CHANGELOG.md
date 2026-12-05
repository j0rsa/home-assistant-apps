# Changelog

## 2.4.11-1

- Fix startup failure "Borg command failed with return code 127": upstream 2.4.11 moved the
  borg 1 launcher to `/usr/local/libexec/borg-ui/borg` (and added `/opt/borg1-read`), which
  the app image did not copy

## 2.4.11

- Update upstream from `2.4.10` to `2.4.11` ([compare](https://github.com/karanhudia/borg-ui/compare/v2.4.10...v2.4.11))
- Release 2.4.11 ([notes](https://github.com/karanhudia/borg-ui/releases/tag/v2.4.11))
- chore(release): bump version to 2.4.11 (23ed3872)
- fix: release blockers reported on 2.4.10 after #1604 (#1609) (bb7bdd8b)
- feat(install): support openSUSE Tumbleweed and Slowroll in the native installer (#1608) (1af3cb13)
- fix(ui): show tooltips above their target by default (#1605) (3ff4551d)
- fix(schedule): allow availability check intervals up to 365 days (#1606) (c8f728bd)
- fix: close out the dashboard errors reported on 2.4.10 (#1604) (8d954f51)
- fix(operations): work a managed agent runs goes on through a server restart (#1592) (b5e7887e)
- chore(runtime-base): adopt rclone 1.76.0 (#1599) (022253a4)
- fix(retention): keep the logs the log save policy still shows (#1589) (dcace973)
- chore(deps-dev): bump @testing-library/jest-dom in /frontend (#1597) (8fbb8050)
- chore(deps): bump the frontend-minor-patch group (#1596) (c92c8ecd)
- chore(deps-dev): bump the vitest group in /frontend with 3 updates (#1595) (0b76bec8)
- chore(deps): bump the backend-minor-patch group across 1 directory with 5 updates (#1598) (cec03835)
- chore(agent): move the macOS Python runtime to 3.12.16 (#1600) (8975dc3f)
- fix(agent): leave --stats out of a Borg 1 dry-run prune (#1593) (b8d7db70)
- fix(plans): take over the trigger mode when creating a plan from a repository (#1594) (4c097666)
- fix: show the SSH key name in SSH connection dropdowns (#1602) (8f80a8e2)
- docs: Borg UI Vault beta spec and app implementation plan (#1528) (f9ec3c73)
- fix(schedule): count every scheduled run against the scheduled backup limit (b8e3503d)
- fix(schedule): decide scheduler starts on what is committed under their locks (f93cb6e6)
- perf(api): read handlers hold no pooled connection while Borg runs (db419ff2)
- fix(licensing): serialize the first licensing lookup and check plan access under the start lock (fad1cc31)
- fix(agents): hand agent jobs only to an active agent's current session (5b948be7)
- feat(this-machine): protect the host and back up Borg UI itself (phase 1) (#1587) (e9661202)
- feat(announcements): Black Friday sale starts 20 November (#1586) (874d40aa)
- feat(mcp): manage tools, reveal-once passphrases and hand-off links (phase 4) (#1585) (4e1e1c81)
- fix(docs): escape literal braces so VitePress builds the usage guide (#1583) (91d2474f)
## 2.4.10

- Pin upstream image to `ainullcode/borg-ui:2.4.10` instead of the floating `edge` tag,
  so Renovate can track upstream releases
- Add-on version now follows the upstream release version

## 0.1.2

- Fix exit code 111: use CMD instead of ENTRYPOINT so the base image's s6 init runs first,
  initialising /run/s6/container_environment before with-contenv bashio is called

## 0.1.0

- Add configurable borg_path option (default /share/borg-mounts)
- Symlink /config/mounts → borg_path so archive FUSE mounts land at the configured path
- Remove unused BORG_BACKUP_PATH env var

## 0.0.9

- Rename app from Borg to BorgUI; slug and image changed to borgui
- Change sidebar icon to mdi:backup-restore

## 0.0.8

- Replace proxy auth with ALLOW_INSECURE_NO_AUTH: HA ingress handles auth, no multi-user needed

## 0.0.7

- Fix proxy auth: set PROXY_AUTH_HEADER=X-Hass-User-ID so borgui reads HA's user header instead of expecting X-Forwarded-User

## 0.0.6

- Fix ingress BASE_PATH: fetch real ingress_entry from HA Supervisor API at startup
  (hostname is the slug, not the ingress token; SUPERVISOR_TOKEN gives the correct path)

## 0.0.5

- Fix ingress asset/API paths: set BASE_PATH from container hostname (HA token — was wrong)
- App rewrites index.html and injects window.__BASE_PATH__ at startup for correct routing

## 0.0.4

- Fix apt package names for Ubuntu 26.04: libcrypt1 (was libxcrypt1), drop libfuse3-3 (fuse3 pulls libfuse3-4)

## 0.0.3

- Fix missing Python extension libs (libsqlite3, liblzma, libbz2, libreadline, libncursesw, etc.)
- Replace libfuse3-dev with libfuse3-3 (runtime library only)

## 0.0.2

- Fix privileged field: use list format `[SYS_ADMIN]` instead of boolean (HA Supervisor requirement)
- Fix startup: replace /data symlink approach with DATA_DIR=/config (HA auto-mounts /data)

## 0.0.1

- Add initial Home Assistant app release based on ainullcode/borg-ui:edge
- Bundles borg 1.4.5, borg2 2.0.0b25, and rclone 1.75.0
- Add ingress support with authentication bypass via DISABLE_AUTHENTICATION
- Add access to share, backup, and media volumes as local mount points
- Add ingress support with authentication bypass via DISABLE_AUTHENTICATION
- Add access to share, backup, and media volumes as local mount points

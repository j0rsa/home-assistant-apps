# Changelog

## 2.4.15

- Update upstream from `2.4.14` to `2.4.15` ([compare](https://github.com/karanhudia/borg-ui/compare/v2.4.14...v2.4.15))
- Release 2.4.15 ([notes](https://github.com/karanhudia/borg-ui/releases/tag/v2.4.15))
- After login, a dialog asks whether to allow analytics, with "Allow analytics" and "No thanks" as equal choices and nothing pre-selected. No page view or usage event is sent unless you choose Allow, and anything done before that is not recorded. People who turned analytics off in Settings are not asked. (#1730)
- Error reports are different: they are sent from the start and stop when you choose No thanks. MCP server events do not wait for the answer either. [docs/trust.md](https://github.com/karanhudia/borg-ui/blob/main/docs/trust.md) lists what is sent and how to stop it.
- The trust page now also names the update feed (`updates.borgui.com`) that the app reads for notices and plan details. (#1786)
- Login:** pressing Enter after typing a two-factor code now verifies it. Before, it asked for a new code in a loop. (#1784)
- Restore:** a restore that prints very many lines no longer fills the server's memory or stops it from answering. (#1762)
- Restore:** Borg 2 restores count their files, so a restore that ended with a warning after writing every file is no longer reported as failed. (#1772)
- Backup:** a repository's pre-backup script can mount the drive or share that holds the repository, because the path is now checked after the script runs. Thanks to @SomSamantray. (#1763)
- Backup:** a very long line in Borg's output no longer makes a backup hang. (#1758)
- Archive delete:** on Borg 2, cancelling a delete no longer starts the compact that follows it, and the one-hour limit is gone. (#1757)
- Borgmatic:** a disabled prune stays disabled on export and import, and two repositories with the same directory name are both imported. Thanks to @Bungic. (#1775, #1776)
- Notifications:** names, paths and messages with characters such as `<` and `&` show correctly in HTML mails. (#1778)
- Icons:** every icon file now has the complete logo, so it is readable on dark pages in TrueNAS, CasaOS and Homarr. (#1774)
- Restore checks on agents:** a check of chosen paths now compares the size and SHA-256 of every restored file with the archive. Links and other items are checked for presence only. Update the agent to get this. (#1773)
- chore(release): bump version to 2.4.15 (df895c8ef)
- chore(release): prepare 2.4.15 (#1790) (002d197e4)
- fix(announcements): open sale links at the prices, document the update feed (#1786) (3f7d93770)
- feat(announcements): year-end sale notice and holiday badge (#1785) (954bf8572)
- fix(login): verify the TOTP code when Enter is pressed (#1784) (a9ffd3f9d)
- fix(analytics): ask for consent in a dialog, send no usage data before Allow (#1730) (8f815069a)
- fix(import): import both borgmatic repositories with the same directory name (#1776) (364350018)
- fix(export): keep a disabled prune disabled in borgmatic exports and imports (#1775) (07e8eba07)
- test(main): import the app before the shutdown tests patch sys.modules (#1779) (68c5f9087)
- fix(notifications): escape values in HTML mails (#1778) (ee3fd6a0d)
- feat(restore-check): compare probe paths with the archive on agents (#1773) (028f5d08e)
- test(borg-ops): run the operations on repositories reached over SSH (#1771) (72a6ab6ef)
- fix(branding): use the complete logo in every icon file (#1774) (386d490f0)
- test(borg_ops): restore while Borg writes dense output (#1770) (732868504)
- fix(restore): count the files a Borg 2 restore extracts (#1772) (da4615f52)
- chore(deps): bump croniter from 7.0.0 to 8.0.0 (#1767) (ecfeb3ff8)
- chore(deps): bump the frontend-minor-patch group (#1765) (5c31d084f)
- chore(deps): bump es-toolkit from 1.42.0 to 1.54.0 in /frontend (#1769) (06fab3f16)
- chore(deps): bump the backend-minor-patch group across 2 directories with 8 updates (#1766) (497c8818d)
- test(borg_ops): run restore through the suite on both Borg majors (#1760) (e653a1693)
- fix(backup): validate local repository access after repository pre-backup hooks (#1763) (517d5c8c9)
- fix(restore): bound what a restore keeps of Borg's output (#1762) (76ad5c9d0)
- refactor(backup): run Borg through the shared job process (#1758) (c47b73278)
- refactor(services): run Borg 2 archive delete through the shared job process (#1757) (5091d9c8c)
## 2.4.14

- Update upstream from `2.4.13` to `2.4.14` ([compare](https://github.com/karanhudia/borg-ui/compare/v2.4.13...v2.4.14))
- Release 2.4.14 ([notes](https://github.com/karanhudia/borg-ui/releases/tag/v2.4.14))
- Restore checks**: coverage across every repository, where each check ran, a CSV verification report, and restored probe paths compared with the archive.
- Personal notifications**: each user can set up their own notification services, with stale alerts and reports.
- Security
- GHSA-2mcq-c44x-83c2:** Apply configured proxy and origin settings, centralize forwarded-header trust, and bind access tokens to revocable server-side login sessions with an absolute lifetime. Personal access tokens and MCP calls cannot mint renewable browser sessions.
- GHSA-8gwc-cvv6-gghw:** Bind OIDC transactions to the browser that started them, require explicit account confirmation before linking an identity, and reject cloud OAuth callbacks without matching, unused state. Protect HTTPS OIDC exchange cookies against sibling-subdomain injection.
- GHSA-2hqc-jv89-6jvh:** Encrypt persisted agent-job credentials and legacy script password parameters, redact secrets from browser responses, migrate retained data, and remove credentials from finished job history.
- Back up the application database and keep its existing encryption key before upgrading. Migrations must finish before the new version serves requests.
- New login sessions expire after seven days by default (`SESSION_MAX_LIFETIME_MINUTES`). Tokens issued before this upgrade cannot refresh, so users may need to sign in again.
- Restart any OIDC sign-in that was in progress. Linking an account now asks the signed-in user to confirm the returned identity.
- `TRUSTED_PROXIES` now takes effect.** It had no effect before. With trusted-header authentication, a value that does not contain your proxy's address as Borg UI sees it refuses every request with 401 (`127.0.0.1` is wrong for a proxy in another container). Check it before upgrading. If sign-in fails, the log line "Proxy identity headers refused from an untrusted peer" names the address that connected. A blank value counts as not set.
- `FORWARDED_ALLOW_IPS` is no longer read. Set `TRUSTED_PROXIES` to your proxy, or at least `PUBLIC_BASE_URL`, or Borg UI builds `http://` addresses behind an HTTPS proxy.
- The migration protects the current database. Older exports and backups can still hold plaintext credentials; rotate them where appropriate.
- chore(release): bump version to 2.4.14 (3cd05fb8a)
- docs(announcements): announce Borg UI 2.4.14 with This machine and MCP (#1759) (c721bb3ce)
- refactor(services): one shared way to run Borg for the maintenance jobs (#1756) (4ba16f954)
- test: put SessionLocal back after tests that replace it (#1755) (67312ad1a)
- feat(restore-checks): compare restored probe paths with the archive (#1174 phase 4) (#1754) (547b90665)
- Merge commit from fork (c464739c8)
- feat(restore-checks): show where each restore check ran (#1174 phase 5) (#1752) (5a83b1b57)
- test(storybook): mock /settings/permissions/me so usePermissions gets a list (#1751) (09b736e7b)
- feat(restore-checks): restore verification report as CSV (#1174 phase 3) (#1749) (9511518c2)
- refactor(services): run Borg 1 compact through a shared job process (#1746) (89fac250b)
- test(e2e): backup cases for skipping hooks and late, early and loud cancels (#1744) (486eced1e)
- test: remove the data a test run leaves behind (#1750) (502fb8d47)
- fix(restore-check): stop warning about the unused canary location on agents (#1747) (#1748) (3f2546039)
- feat(restore-checks): coverage across every repository (#1174 phase 2) (#1742) (5e3014d23)
- feat(notifications): stale alerts and reports per personal service, phase 3 (#1745) (8024e2f29)
- feat(notifications): personal notifications UI, phase 2 (#1743) (b284c196c)
## 2.4.13

- Update upstream from `2.4.12` to `2.4.13` ([compare](https://github.com/karanhudia/borg-ui/compare/v2.4.12...v2.4.13))
- Release 2.4.13 ([notes](https://github.com/karanhudia/borg-ui/releases/tag/v2.4.13))
- chore(release): bump version to 2.4.13 (c08948fdf)
- feat(operations): cancel a queued or running operation from the UI (#1739) (ff77138a4)
- test(e2e): Borg operations suite with one driver per Borg major (#1732) (18a32df32)
- feat(notifications): personal notification services, phase 1 (#1736) (034a74fbd)
- fix(backup): a cancel that reaches Borg after it finished keeps the archive's verdict (#1734) (691180e8c)
- fix(api): run seven more await-less handlers in the threadpool, guard the rest (#1737) (3f78f4d16)
- fix(agents): show the enrollment name instead of the hostname (#1738) (817c0fe50)
- feat(reports): restore checks in the scheduled backup report (#1741) (6273dffcc)
- fix(ui): keep source path row controls next to their labels (#1731) (e6d72ef33)
- fix(native): start.sh supplies host defaults an env file leaves out (#1728) (b09eb07a8)
- fix(hooks): a skip after a hard pre-backup failure fails the backup (#1735) (a8f570ab1)
- feat(agent): install the agent on Fedora and RHEL-like distributions (#1740) (8d0751ed7)
- feat(licensing): pin the instance id with BORG_UI_INSTANCE_ID (#1733) (09ee8e009)
- fix(plans): translate a run's stored message keys on the run card (#1729) (ffc45ed28)
- fix(borg2): record a delete's warning exit code as completed with warnings (#1724) (2433f4161)
- fix(delete): end Borg before a cancelled Borg 1 delete reads cancelled (#1726) (895a1f7bc)
- fix(backup): a cancel during the pre-backup hooks ends the script (#1725) (5121e8559)
- fix(prune): record Borg 2 prune warning exit codes as completed with warnings (#1723) (ddf8a9e38)
- feat(this-machine): back up and restore Borg UI's state on PostgreSQL (#1716) (a37586b3b)
- fix(restore): show managed agent name in restore review (#1719) (fce1b0e05)
- chore(deps): bump the frontend-minor-patch group (#1721) (149c7a797)
- chore(deps): bump the backend-minor-patch group across 2 directories with 6 updates (#1722) (ab5077665)
- fix(plans): queue a plan's backup behind another plan on the same repository (#1706) (#1720) (a775bcb4d)
- fix(this-machine): set up again after the repository was removed (#1718) (32fe3e353)
- chore(runtime-base): adopt rclone 1.76.1 (#1710) (6b24eec51)
- fix(remote-backup): end the remote Borg when the local ssh ends (#1704) (c8422843a)
- feat(this-machine): add THIS_MACHINE_ENABLED to turn the feature off (#1714) (ff2be659b)
- fix(this-machine): detect Kubernetes pods as containers, add RUNNING_IN_CONTAINER (#1713) (2961f6232)
- fix(database): escape % in the URL handed to Alembic's config (#1715) (e0378006d)
- fix(repositories): allow prepared directories under read-only parents (#1711) (f68157287)
- test(migrations): the release seeder leaves the search index tables alone (#1709) (dea34888e)
- ci(migrations): split upgrade paths over three shards with measured weights (#1708) (9a7253e1c)
## 2.4.12

- Update upstream from `2.4.11` to `2.4.12` ([compare](https://github.com/karanhudia/borg-ui/compare/v2.4.11...v2.4.12))
- Release 2.4.12 ([notes](https://github.com/karanhudia/borg-ui/releases/tag/v2.4.12))
- MCP** (Pro): connect an AI client to Borg UI. It now has guided prompts, tools that can create and manage things, and full access in which every destructive action shows a preview and waits for your confirmation. Passphrases are shown once and never pass through the AI client.
- MQTT**: no longer marked beta. The Retain toggle, which never took effect, is gone.
- Pre-restore and post-restore hooks**, which also run on agents and finish after a server restart.
- Windows PC preset** for SSH connections, and key deployment that works with Windows OpenSSH hosts.
- Plan scripts run on the source host**, and remote execution goes through the host a plan's locations share.
- Repository dialog**: the Advanced step is now two steps, Performance and Scripts.
- Installable web app**: browsers can install Borg UI as an app.
- Welcome flow**: it confirms that this machine is protected before offering Quick Start.
- Cancel and restart**: cancelled jobs keep reading their output to the end and still escalate to SIGKILL after a second cancel. Restores, restore checks and their hooks continue on agents through a server restart.
- Agents**: jobs whose command left a process holding its output are now reported instead of hanging. A replaced session ends quietly, and agents never signal a reused process-group id.
- Remote backups**: progress is recorded while Borg runs, and output of any length is read. Borg ends when the SSH command fails, and the database rolls back before the failure is written.
- Scheduling**: a run waiting for an offline agent no longer takes a slot. Reports are sent once around their tick, and a plan run that skipped every repository no longer counts toward the minimum interval.
- Performance**: backup, check, compact, prune, restore and the operations runner keep their periodic database work off the event loop. Request handlers release their database connection while Borg runs.
- Database**: SQLite tables that lost AUTOINCREMENT get it back.
- Borg 2**: `/stats` works for server repositories, and info, archive and stats calls wait for the repository's turn.
- Dashboard errors reported on 2.4.11**: OIDC behind NO_PROXY, Quick Setup, SSH timeouts, cancelled agent jobs and CI reports.
- Downloads**: a streamed agent download that ends early is marked incomplete, and a server folder download stops when the client goes away.
- Docker images** now include an SBOM.
- chore(release): bump version to 2.4.12 (3a0a5a80)
- fix(services): keep reading a cancelled job's output to the end (#1698) (c7136e82)
- perf(prune_compare): the comparison's dry runs check out no connection on the loop (#1700) (8f45fc4e)
- test(migrations): drop the duplicate upgrade checks of the AUTOINCREMENT test (#1702) (228cbbee)
- fix(mqtt): drop the Retain toggle that never took effect (#1707) (6c37427f)
- feat(mqtt): take MQTT out of beta (#1705) (b5c53126)
- feat(mcp): take MCP out of beta (#1703) (c1f55b45)
- fix: open dashboard errors on 2.4.11 (OIDC NO_PROXY, quick setup, SSH timeout, canceled agent jobs, CI reports) (#1701) (c7823f75)
- feat(search): time-first file history with icon actions and download (#1699) (f14c1c97)
- perf(operations): the runner gives its connection back while Borg runs (#1683) (66bca82e)
- docs(spec): mark universal search phase 3 done (#1697) (7c7cf951)
- feat(search): view and compare small text files from file history (phase 3) (#1695) (ad192db9)
- fix(remote-backup): end Borg when the SSH command fails; roll back before the failure writes (#1685) (4fa3ef63)
- fix(schedule): a run waiting for an agent that is away takes no slot (#1686) (9bdd228c)
- fix(process-cancel): keep the SIGKILL escalation through a second cancel (#1684) (d5df50e2)
- fix(agent): do not signal a process-group id that was taken again (#1696) (e6de456f)
- fix(db): declare AUTOINCREMENT on the SQLite tables that lost it (#1688) (3dc3308c)
- feat(search): universal search page and header box (phase 2) (#1693) (7402ce0a)
- feat(search): universal filename search across repositories (backend) (#1692) (1f78cc6c)
- fix(mcp): show the confirmation preview in structured content (#1691) (69305fcc)
- feat(ssh): add a Windows PC setup preset (#1689) (9487a150)
- fix(ssh): deploy keys to Windows OpenSSH hosts (#1687) (429af6d6)
- fix(mcp): proxy /mcp in the Vite dev server and tidy the connect dialog (#1690) (0b566b8c)
- chore(deps): bump the backend-minor-patch group across 1 directory with 7 updates (#1679) (465db2e7)
- feat(welcome): say This machine is protected before offering Quick Start (#1682) (b23c11ba)
- fix(self-restore): fit the restore wizard to its content (#1681) (e026acb0)
- chore(deps-dev): bump Storybook to 11.0.3 (combined) (#1680) (142276e3)
- fix(restart): finish the post-restore hooks of an agent restore after a restart (#1671) (f85a1286)
- chore(deps): bump the frontend-minor-patch group (#1673) (b50ac7a2)
- chore(deps): bump cryptography from 50.0.2 to 51.0.1 (#1678) (e92149cc)
- Bound agent output reads after detached pipe holders (#1665) (c9259e60)
- fix(backup): bound resumed post-backup hooks by the server time of the agent's outcome (#1662) (682e95a0)
- fix(repositories): refuse Borg 2 info, archives and stats before the repository turn (#1668) (8165e7bb)
- fix(archives): take back an agent download's job when the response ends before its body starts (#1664) (16ba0865)
- fix(agents): end a replaced agent session quietly (#1666) (7b8fa9c8)
- fix(events): keep one queue per SSE connection instead of one per user (#1663) (8d465f69)
- ci(runtime-base): rebuild the final stage without the build cache (#1661) (d2473122)
- test(rclone): stub the remote listing in the repository storage update test (#1670) (0eceeed1)
- test(archives): synchronize the streamed download cancel tests on events (#1667) (378c39a0)
- fix(agent): report short jobs whose command left a pipe holder; cancel and bound the archive listing (#1659) (61d16692)
- fix(restart): a restore and a restore check on an agent go on through a server restart (#1650) (ecaa0118)
- fix(restart): finish the post-backup hooks of an agent repository after a restart (#1655) (c6821698)
- fix(backup-plans): run a plan's remote execution through the host its locations share (#1658) (543291b2)
- test: make two flaky tests robust (process-cancel reader, PostgreSQL schema drop) (#1660) (3f03dcb8)
- fix(this-machine): UI gaps from the recorded walkthrough (#1635) (815cd848)
- perf(services): read the archive delete's heartbeat off the event loop and end a maintenance job with its process (#1654) (1b8e0faf)
- fix(borg2): make /stats work for a server repository (#1652) (1b99eadf)
- test(this-machine): narrow the smoke's plan so it finishes in CI (#1656) (21a187b2)
- fix(agent): report a job whose command left a process holding its output (#1634) (470f13de)
- fix(restore): run the post-restore hooks of a restore a restart interrupted (#1651) (9507ada0)
- fix(remote-backup): record progress while Borg runs and read output of any length (#1648) (33928c28)
- fix(operations): keep the verdict of work an agent finished before a cancel reached it (#1649) (72aa74b8)
- test(agents): start the two sessions of the two-hellos test one after the other (#1647) (7304c1ad)
- test(this-machine): live smoke and an end-to-end testing handoff (#1633) (9d5cc95e)
- feat(repositories): split the repository dialog's Advanced step into Performance and Scripts (#1636) (e494ec7f)
- perf(services): keep the periodic database work of check, compact, prune, restore and remote backup off the event loop (#1637) (f75564b0)
- fix(schedule): send a report once around its tick and probe changed or grouped sources (#1641) (23697127)
- fix(archives): end a streamed agent download incomplete unless its job succeeded (#1638) (39ce2d15)
- fix(borg): a closed stream no longer waits for output nobody read (#1639) (203be817)
- fix(backup-plans): a run that skipped every repository does not count toward the minimum interval (#1640) (e6aa5afa)
- fix(this-machine): a restored instance no longer shows its snapshot as failed (#1632) (e68d108b)
- … truncated upstream notes ([full notes](https://github.com/karanhudia/borg-ui/releases/tag/v2.4.12))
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

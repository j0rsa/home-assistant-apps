# Changelog

## 3.65.0

- Update upstream from `v3.62.1` to `v3.65.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.62.1...v3.65.0))
- Upstream v3.62.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.62.2))
- Password managers no longer fill the token fields with your login** (#645, thanks @eliasfloreteng). Saved tokens are not sent back to the page, so the token fields on the Configuration page load empty, and next to a username field they looked like a login form. Browsers filled in the gitea-mirror email and password there, and since the page saves every change, the email became the source or destination username and the password its token, so every request to it failed with 401. The token, secret and username fields on the Configuration page now tell browsers and password managers to leave them alone.
- Only the interface changed. No migration and no change to how mirrors sync.
- Upstream v3.63.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.63.0))
- Container images** (#656, #633, thanks @zwimer). The images a repository publishes to GitHub Packages can now be copied into the container registry of its Gitea or Forgejo destination, under the mirror's owner. Turn on **Container images** under Mirror Content, or set `MIRROR_CONTAINER_IMAGES=true`. The copy is exact, every platform and the same digests, so a `docker pull` from the mirror gets what a pull from ghcr.io gets. **Keep latest** (3 by default), **Always copy** (`latest` by default) and **Skip tags** decide which tags go over, and later syncs send only the layers the destination does not have yet. Each package is attached to its mirror, and nothing is ever deleted from the destination. It needs a classic GitHub token with `read:packages` and a destination token with `write:package`. See [Configuration](https://gitea-mirror.raylabs.io/docs/configuration/).
- Pull request comments and reviews** (#653, #630, thanks @zwimer). Mirrored pull requests now get their comments, their reviews and their comments on lines of code, like mirrored issues get their comments. A line comment names the file and line with a link to it in the mirror and quotes the last lines of the diff. The new option **Copy comments and reviews** under Pull Requests is on by default and can be set per organization and repository.
- Discussions** (#654, #632, thanks @zwimer). A repository's GitHub discussions can now be mirrored, off by default: turn on **Discussions** under **Metadata to mirror**, or set `MIRROR_DISCUSSIONS=true`. Each one becomes an issue titled `[GH-DISCUSSION #n]` and labeled `discussion`, `category: ` and the discussion's own labels, with its comments and replies, the accepted answer named, and closed when the discussion is. Later syncs read only the discussions that changed. Discussions come from GitHub's GraphQL API, which has its own hourly limit: when it runs out, only discussions wait. They need a GitHub source with a token, or a GitHub App with the Discussions permission.
- Pull request issues carry the pull request's labels** (#650, #631, thanks @zwimer). A mirrored pull request only got `pull-request`. Its own labels are now set next to it, and labels Gitea does not have yet are created with their GitHub color.
- Incomplete pull request issues are completed later** (#649, #629, thanks @zwimer). When GitHub did not give a pull request's details, its issue kept the short version until the pull request changed. These issues are now tried again on every sync until GitHub answers, and **Sync** on the repository tries right away. When only the commits or the changed files are missing, the issue gets everything else and that section says it is missing. See [Pull requests become issues](https://gitea-mirror.raylabs.io/docs/architecture/#pull-requests-become-issues).
- Log lines name their repository** (#655, #652, thanks @zwimer). Lines written while a repository is mirrored or synced now carry it after the level, as in `WARN [bar/foo] [Pull Requests] Could not sync PR #18174 in full`, so `grep -F 'bar/foo'` finds everything about one repository.
- Log times in your time zone** (#648, #646, thanks @zwimer). Set `TZ` to a time zone name, such as `TZ=Europe/Berlin`, and log lines show the local time with its offset instead of UTC. Unset, nothing changes. See [Logs](https://gitea-mirror.raylabs.io/docs/deployment/#logs).
- Every start sent refused requests to Gitea for each repository not yet mirrored** (#647). A repair pass before the server started looked up every imported or failed repository in Gitea with the encrypted token, so every lookup was refused and it never repaired anything. The pass is gone: mirroring a repository already checks whether it exists on the destination.
- No database migration.
- Copy comments and reviews** is on by default. Where pull requests are mirrored, the next sync of each repository goes through all of its pull requests once to add their comments, at about one GitHub request each. Pull request labels come with the next full pass at no extra cost.
- Discussions and container images are off by default.
- `GITEA_REPAIR_REQUEST_TIMEOUT_MS` and `GITEA_REPAIR_PROGRESS_INTERVAL` no longer do anything and can be removed.
- Upstream v3.64.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.64.0))
- Public container images without a packages token** (#658, #633, thanks @zwimer). v3.63.0 needed a classic GitHub token with `read:packages` to copy container images, even public ones, and warned on every source with a fine-grained token. With a fine-grained token, a GitHub App or no token, the app now copies the public image named after the repository, `ghcr.io//`, which is the name GitHub's own publishing workflow gives it. The newest tags are the ones pushed last, in the order ghcr.io lists them. A repository with no public image is skipped without a warning, and the log says once that only public images named after their repository are copied. A classic token with `read:packages` still finds every image linked to the repository, private ones and other names included. See [Configuration](https://gitea-mirror.raylabs.io/docs/configuration/) and [Tokens](https://gitea-mirror.raylabs.io/docs/tokens/).
- Signature tags no longer count as images** (#658). Signature and attestation tags such as `sha256-.sig` could take places under **Keep latest** and were copied. They are now left out.
- No database migration.
- Container images are still off by default.
- Upstream v3.65.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.65.0))
- Branches to watch** for force-push protection (#659, #657, thanks @zwimer). Smart and Block & Approve watched every branch, so on a repository where people force-push their own branches, each rewrite took a snapshot or held the sync, and with five snapshots kept per repository a few of them could push out the one that saved the default branch. **Branches to watch**, under the mode tiles on the Automation tab, can now be set to **Default branch**: only a rewrite or deletion of the default branch counts, and other branches sync straight through. The default branch is read from GitHub at each sync. For new setups, `PRE_SYNC_BACKUP_BRANCHES=default` sets it. See [Force-Push Protection](https://gitea-mirror.raylabs.io/docs/force-push-protection/#branches-to-watch).
- Deleted branches that were already merged no longer take a snapshot** (#659). A branch deleted on GitHub, for example after its pull request was merged, took a snapshot or held the sync even when all its commits were on the default branch. Such a deletion now counts for nothing, in both settings. A branch whose commits are not on the default branch, as after a squash merge, still counts. The check costs one GitHub request per deleted branch, once.
- No database migration.
- Branches to watch** starts at **All branches**, so nothing changes until you pick **Default branch**.
## 3.62.1

- Update upstream from `v3.61.4` to `v3.62.1` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.61.4...v3.62.1))
- Upstream v3.62.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.62.0))
- Security
- A mirror turns private when its source does** (#636, GHSA-xwcj-2r6m-pxrh, thanks @tiennm99). A repository's visibility was stored once, when it was imported. If it was public then and made private later, its mirror stayed public and kept receiving the now private commits, so anyone who could read the destination could read them. Each scheduled run now notices repositories that turned private and makes their mirrors private right away, ignored repositories included. Every sync checks again before it pulls, and when the destination refuses the change the sync stops and says why. GitHub and GitLab destinations get the same checks before a push. The Activity Log shows a **Made the mirror private** entry. It only goes one way: a mirror is never made public. See [Visibility](https://gitea-mirror.raylabs.io/docs/destinations/#visibility).
- A new source token reaches the existing mirrors** on Gitea 1.27 and later (#640). A pull mirror keeps the token it was created with, so after a source's token was replaced with one that sees less, Gitea could still pull a repository the new token could not read, including one that had turned private. The app now records when a source's token changes, including a source deleted and added again, and gives the new token to that source's mirrors right away. You no longer need to enter it in each mirror's settings by hand. Forgejo and older Gitea cannot take a new token through the API; there, a mirror whose repository the new token no longer finds is made private. See [When a token changes](https://gitea-mirror.raylabs.io/docs/tokens/#when-a-token-changes).
- A leftover test endpoint is removed** (#635). `POST /api/cleanup/auto` started the hourly activity log cleanup for every account that had it turned on and due, and any signed-in account could call it. It could only remove entries that were already past their retention. **Run now** on the Database Maintenance card does the same for your own account.
- The repository now has a `SECURITY.md` that says how to report a vulnerability and what we look for in a report.
- Size limit for starred repositories** (#638, thanks @eliasfloreteng). Starring a big project such as a browser or a kernel rarely means you want a backup of it, and a few of them could fill a small host. **Size limit** under starred repositories on the Configuration page, or `STARRED_MAX_SIZE_MB`, sets a limit in MB. Starred repositories above it are not imported, and ones imported before it was set are left out of auto-mirroring and **Mirror All** but can still be mirrored one at a time. Empty means no limit, and mirrors that already exist keep syncing.
- Mirrored pull requests lost their details on a later sync** (#628, thanks @zwimer). When GitHub answered with an error for a pull request's details, commits or changed files, the sync replaced the full issue on Gitea or Forgejo with a short version, and `[MERGED]` or `[CLOSED]` dropped out of the title. A copy that has the full version now keeps it, and only its title, state and milestone are brought up to date.
- Notification cards of different heights** (#634). The two cards on the Notifications tab are now the same height and their footers line up.
- No more purple on the Configuration page** (#641). Switches, the selected option cards, badges and a few buttons were indigo, a color nothing else in the app uses. They now use the app's own black and white. Color stays where it means something: status colors, the syncing tone, the Storage bar and the role and type dots.
- Settings rows stack on phones** (#639). A row with a dropdown, number box or button puts the control under its label on a narrow screen, so the text keeps the full width. Switches stay on the right.
- The Force-Push Protection docs said a branch deleted on the source never reaches the mirror. Gitea removes it at the next sync; the docs now say so.
- A database migration adds two columns that record which token each mirror holds. It runs on its own at startup.
- On Gitea 1.27 and later, the first scheduled run after the upgrade gives each existing mirror its source's current token once, one request per mirror to your Gitea.
- Upstream v3.62.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.62.1))
- No more purple on the Storage page.** The Git + LFS part of the bars uses the app's black and white now, dark in light mode and light in dark mode. Release assets stay amber, so the two parts of a bar are still easy to tell apart.
- Storage cards fit on one line.** The Total stored card says "Your mirrors, not the whole destination" without the count, which the Measured card already shows. The Measured card says "The rest at their next sync" when some mirrors have no size yet. On a screen 1440px wide or more, the four cards keep a single line and the same height.
- Sources and the destination card line up** on the Connections tab (#642). Side by side, the Sources card takes the destination card's height, with Import repositories at the bottom, and a long list of sources scrolls inside it. While a source is being added or edited, the card grows to fit the form. On a phone the cards stack as before.
- Only the interface changed. No migration and no change to how mirrors sync.
## 3.61.4

- Update upstream from `v3.60.0` to `v3.61.4` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.60.0...v3.61.4))
- Upstream v3.61.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.61.0))
- Several statuses at once in the Activity Log** (#611, #614, thanks @zwimer). The status filter is the same checkbox list as on the Repositories page, with **Select all** and **Clear**, so it can show Failed and Warning together, or everything except Synced. Each status shows how many entries have it. The chips at the top add their status to the filter, and a second click takes it out. The address keeps the choice as `?status=failed,warning`; links with a single status still work.
- Unchanged and missing GitHub answers were logged as errors** (#606, #608). "Nothing changed" (304) was an `ERROR` line, so a quiet sync of four repositories wrote over 20 of them and a metadata re-run hundreds. The per request lines are `DEBUG` now.
- A deleted source repository** was asked for its releases, milestones, issues, pull requests and advisories on every sync, with an error for each (#608). The sync now skips them and writes one line, a `WARN` until cleanup notices the repository is gone, then an `INFO` saying since when.
- The concurrency warning repeated for every repository** (#607). It is said once, at `INFO`, with the variable to set if you want the source order.
- A rate limit filled the log** (#612). The line showed the route pattern instead of the request, and one limit wrote about 45 lines, 30 of them `ERROR`. It is now one warning with the real path, plus the lines saying which sync stopped.
- Old jobs stayed "in progress"** in the Activity Log (#610). A shutdown could leave jobs stopped but not finished, and restarts only pick up jobs still marked as running. Startup now closes them as failed, "Interrupted by a restart and never resumed". Per repository "started" entries no longer spin.
- Dropdowns inside the mobile filter panels** could not be used (#614). On a phone, the status, owner, organization and destination filters on the Repositories page and the name filter in the Activity Log opened their list, but a tap went through it.
- `HOST=*` and IPv6** (#605). The docs now say that `::` or `*` listens on IPv6 and IPv4 both, and `0.0.0.0` only on IPv4. The MCP tools use 127.0.0.1 with a wildcard `HOST`.
- An item that keeps failing gets one `ERROR` line instead of two blocks with a stack trace, and a manual sync logs one line per repository.
- Security
- A failed **Mirror** request no longer writes the request headers to the log. They included the session cookie or API key of whoever clicked it.
- Upstream v3.61.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.61.1))
- Custom CA certificates could stop the container from starting** (#617). The entrypoint built its bundle inside `/app/certs` and then read the bundle back as one of the certificates. When a certificate's file name sorted before `ca-bundle.crt`, such as `a-root.crt` or any name starting with a capital letter (`HomeLab-CA.crt`), the container exited on every start with `input file is output file`. A read-only `/app/certs` stopped it too. The bundle now goes to `/tmp`, or the data folder when `/tmp` is read-only, so `/app/certs` can be mounted read-only (a Kubernetes ConfigMap works there now), and a `ca-bundle.crt` left by older versions is skipped.
- A data folder owned by another user started a broken app** (#617). When the container could not read its saved secrets, it started with empty ones and a read-only database while the health check still passed. It now stops with a message naming the uid and the `chown` that fixes it.
- Reading the database from outside the app made its writes fail** (#618). While another program read `gitea-mirror.db`, such as the `sqlite3 ... ".backup ..."` command on the backups page, any write failed at once with `database is locked`, taking mirror jobs and sign-ins with it. The app now waits up to five seconds.
- The MCP tools failed with `HOST=::` when IPv6 was turned off** in the container (#616, thanks @zwimer). Every wildcard `HOST` now reaches the app at 127.0.0.1.
- Unraid** (#619). The guide pointed at a Community Applications template "maintained by RayLabsHQ" that was never listed there. It now links our template in [RayLabsHQ/Unraid-CA-Templates](https://github.com/RayLabsHQ/Unraid-CA-Templates), which was rewritten for this release: it runs as `nobody:users`, so the container can write to the appdata folder Unraid creates, and it leaves the secrets and tokens to the app.
- Upstream v3.61.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.61.2))
- Bun 1.4.5** in the Docker image, the Nix package and CI (#615). The image ran Bun 1.3.14 and the Nix package 1.3.1. Bun 1.4.5 is a security release (SQLite, BoringSSL, c-ares and its HTTP parser), and Bun 1.3 gets no more fixes. On a test install the app used less memory: 140 MB at start instead of 198 MB, and 165 MB after syncing instead of 345 MB.
- DNS answers are cached for 30 seconds** (#615). Bun 1.4 stopped caching DNS lookups, so the address check before every request to a source would have sent one DNS query per API call.
- The Nix package** reports its real version instead of 3.14.1 and builds against current nixos-unstable (#615). Intel Macs are no longer listed: nixpkgs dropped them, and the package never built there. Pull requests that touch the Nix files are now built and started on CI.
- Upstream v3.61.3 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.61.3))
- Scheduled syncs now pick up where they left off after a restart** (#623, thanks @zwimer for #620). Syncs started with the buttons already resumed, but scheduled syncs and auto-mirror runs kept no record of their progress, so a restart in the middle left their repositories `failed` until the next scheduled run. They now resume the repositories they had not reached, with the same limit of 3 restarts without progress.
- A restart skipped the scheduled sync that was due and pushed the next one a whole interval out** (#623). Every start set the next run to the interval from then, so a sync that came due while the app was down never ran, and with restarts more often than the interval, scheduled syncs never ran at all. The planned time is kept now, and an overdue sync starts right after the app comes back.
- Resuming after a restart no longer looks like a failure** (#623). The activity log said repositories were reset to failed so they could be retried, a moment before their job carried on with them, and the log showed `ERROR ... Middleware recovery timeout` when the resume took longer than 15 seconds. Repositories waiting for their job now say so, and both messages are `INFO`.
- Pull requests turned off on a GitHub repository showed up as an error on every sync** (#622, thanks @zwimer for #621). GitHub answers the pull request list of such a repository with `Not Found`. Those are now skipped quietly, and any other `Not Found` is still an error.
- Repositories with nothing to mirror listed everything from GitHub on every sync** (#622). With no issues, no pull requests or pull requests turned off, every sync took the empty destination for a recreated one and ran a full pass, logging `No mirrored ... found in Gitea`. That only happens now when the destination really lost items it had.
- Upstream v3.61.4 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.61.4))
- The Automation tab no longer has a gap in the middle** (#624). Since the Configuration page was split into tabs, Destructive Update Protection sat beside the other two cards and left an empty space under it. Automatic Syncing and Database Maintenance are side by side again at the same height, and Destructive Update Protection runs across the full width below them like Repository Cleanup. When only one of the two top cards is on, each gets its own row instead of the switched off card being stretched into an empty box.
- The last and next run lines in those two cards no longer break apart** on narrower windows (#624). They stack instead, in both cards at once, so the footers line up.
- The protection card's footer describes the selected mode** (#624). It said "Applies to Always Backup and Smart modes" under every mode, although approving a held sync in Block & Approve takes a snapshot too. With Database Maintenance off, its footer no longer says old activity logs are removed automatically.
- The arm64 image is built on an arm64 machine** (#625). It used to be built under emulation, where the build was much slower and sometimes hung. Nothing changes in the image itself, and `docker pull` still picks the right one for your machine.
## 3.60.0

- Update upstream from `v3.59.0` to `v3.60.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.59.0...v3.60.0))
- Upstream v3.59.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.59.1))
- Release files added as a link were downloaded again on every sync** (#596, #598, thanks @zwimer). Forgejo lists such a file with a size of 0, so it never matched the copy on Gitea. Each sync deleted that copy, downloaded the file and uploaded it again, and a failed download left the release without it until a later sync. When the source gives no size, a file with the same name already on the release now counts as mirrored, and the log says "size not given by the source" instead of "0 bytes".
- All releases / Keep latest snapped back to 10 when cleared** (#595, #598, thanks @zwimer), while the note under the release table said empty means no limit. That box always needs a number. It can now be cleared while typing and goes back to the saved number if left empty. The note says only the other boxes can stay empty, and the empty **Pre-releases** box reads "all" like the others.
- Upstream v3.59.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.59.2))
- Repository cleanup never checked repositories that came in through your stars while Starred repositories was off** (#600, #602, thanks @zwimer). Such a repository stays marked as starred after an unstar, and with the option off cleanup skipped every one of them, so a deleted source behind one was never found. Cleanup now reads your stars for them and looks up any that are no longer starred: a deleted source counts as gone, an unstar alone does not. With **Starred repositories** on, an unstar still counts as gone.
- The destination switch on the Repository Cleanup card sits right under the action** and is named after it: **Archive on the destination too** or **Delete from the destination too** (#601, #602, thanks @zwimer). It used to sit below Wait before acting as **Apply to the destination too**, which made it look as if the action only happened with it on. Off, the action still happens, in gitea-mirror's own list only.
- The Storage page says it counts only your mirrors** (#599, #602, thanks @zwimer), at the size the destination reports for each. **Total stored** read like the whole destination, whose data folder also holds its database, search indexes, wikis and repositories gitea-mirror doesn't manage.
- Upstream v3.60.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.60.0))
- Log level** (#603, #604, thanks @zwimer). The server log showed every GitHub request and every release, issue and pull request each sync looked at, so once setup was done it ran to thousands of lines an hour and real problems got buried. `LOG_LEVEL` picks `debug`, `info`, `warn` or `error`. Unset, it is `auto`: everything for the first day after the first account is created, then `info`, which says what happened (syncs, mirrors, releases and files added, cleanup actions, warnings and errors) and leaves the step by step detail to `debug`. It is read when the app starts and never stored, so environment seeding does not apply. See [Logs](https://gitea-mirror.raylabs.io/docs/deployment/#logs).
- Time and level on every log line.** Lines now start with the time in UTC and `DEBUG`, `INFO`, `WARN` or `ERROR`:
- Existing installs get a shorter log right after the upgrade.** They are past their first day, so `auto` goes straight to `info`, and the log says so. Set `LOG_LEVEL=debug` to keep the full detail.
- Levels match what a line says.** Retries, fallbacks, interrupted jobs and repaired migrations are `WARN` now; they were plain lines before. Startup and shutdown steps are `DEBUG`, so a start and stop is 27 lines instead of 50.
- Log lines have a new start.** If something of yours reads the log and expects lines to begin with the message, it needs updating.
- The compose files cap Docker's log** for the container at three files of 10 MB. Docker keeps it forever otherwise. If you run your own compose file or `docker run`, the docs have the lines to add.
## 3.59.0

- Update upstream from `v3.56.1` to `v3.59.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.56.1...v3.59.0))
- Upstream v3.57.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.57.0))
- Move mirrors to match your settings** (#581, closes #550, thanks @zwimer). Changing the mirror strategy or an organization's destination only applied to new mirrors. The Organization Structure card now says when existing mirrors sit somewhere else, and **Review and move** shows what will move where, what is blocked and why, before anything changes. Mirrors are transferred on the destination, so nothing is deleted or downloaded again. Gitea and Forgejo destinations only.
- Two-factor authentication** with an authenticator app (#577, closes #552, thanks @zwimer). Set it up from the account menu under **2FA**, which also gives you ten backup codes. It covers the email and password login. `bun run disable-2fa -- --email=...` turns it off for someone who lost both the phone and the codes.
- Wait before acting** for repository cleanup (#575, closes #549, thanks @zwimer). The Repository Cleanup card can wait a number of days before archiving or removing a repository whose source is gone. If the source comes back during the wait, nothing happens. Also `CLEANUP_ORPHANED_REPO_GRACE_DAYS`.
- Repository cleanup notifications** (#573, closes #554, thanks @zwimer). A new switch under Notification Events sends one notification per cleanup run listing what it archived or removed. Off by default. Webhooks get the new type `repo_cleanup`.
- Security advisories** can be mirrored as issues (#574, closes #561, thanks @zwimer). With **Security advisories** on under **Metadata to mirror**, each published GitHub security advisory becomes an issue labeled `security-advisory` and is kept up to date. Needs a GitHub source. Off by default, also `MIRROR_SECURITY_ADVISORIES`.
- Pre-release limit** (#570, closes #560 and #538, thanks @zwimer and @MajMcCloud). With pre-releases on, **At most** keeps the newest N pre-releases and gives the other places to stable releases, so nightly builds no longer push real releases out. Also `RELEASE_PRERELEASE_LIMIT`.
- Same as other repos** for starred repositories (#571, closes #551, thanks @zwimer). Starred repositories can follow the mirror strategy like everything else. Also `STARRED_REPOS_MODE=follow-strategy`.
- Several statuses at once** in the Repositories page's status filter (#582, closes #580, thanks @zwimer). Tick any statuses, or Select all and untick one. Each status shows its count, and the address keeps the choice as `?status=mirrored,synced`.
- Security
- Only the instance owner, the first account created, can manage SSO providers (GHSA-c6c2-hr73-h7hw, #566, thanks @naroSEC and @lml20000827). Any signed-in account could add a provider for another user's email domain and get linked into that user's account. Providers another account added earlier stop working for sign-in until the owner edits and saves them. Accounts linked through one of them are signed out once, their OAuth tokens are deleted and their API keys turned off.
- Only the instance owner can create and manage OAuth applications (#569). Another account could create one with a familiar name and its own redirect address, and collect a token from anyone who approved it. Deleting an application now also ends the tokens it gave out.
- A repository that isn't ours is never deleted or archived** (#579). A mirror run deleted a regular repository that had the name it needed; it now leaves it alone and fails with a message saying what to do. Repository cleanup with **Apply to the destination too** could act on a repository that was not the orphan's mirror; it now only acts on one it has confirmed mirrors that source.
- Hitting GitHub's rate limit during a mirror, sync or retry started from the UI no longer shuts the app down (#565, closes #557, thanks @zwimer and @nyrixx).
- A job that keeps taking the app down is no longer resumed on every restart (#568, closes #564, thanks @nyrixx). Jobs left by a crash resume right at startup, and one resumed 3 times without progress is marked failed.
- The Repository Cleanup card has the **Apply to the destination too** switch (#567, closes #558, thanks @zwimer). It was only available as `CLEANUP_DELETE_FROM_GITEA`.
- Repository cleanup during a scheduled sync ignored **Protected repositories** and sent no notification. It now runs the same cleanup as Run now (#575).
- Creating an OAuth application with a refused redirect URL answers 400 with the reason instead of a 500 (#578), and `PUT /api/sso/applications` can change an application, where every change was refused (#569).
- GitHub App sources reuse GitHub's free "not modified" answers, as sources with a token already did, so scheduled syncs spend far less of the installation's rate limit (#563, thanks @cypherbits).
- Dependency updates for the open image scan alerts, including Better Auth 1.7.7 (#572).
- If other people have accounts on your instance, look at the SSO providers after upgrading. Providers they added are marked and stay off until you edit and save them; delete any you don't recognise.
- Upstream v3.58.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.58.0))
- The Configuration page has five tabs** (#584). Connections now holds only the sources and the destination. A new **Mirroring** tab holds Repository Selection, Mirror Content and Organization Structure. Destructive Update Protection moved to Automation, next to the sync settings, and the Authentication tab is now called **Access**. No setting changed, only where it sits.
- Import repositories** is at the bottom of the Sources card instead of the page header (#584). It imports from every source, so it no longer names one.
- A bar at the bottom of the Configuration page** says when a change leaves existing mirrors out of place, with **Review and move** and **Not now** (#583, follow-up to #550). The count was only in the Organization Structure card's footer, which is often below the fold on a laptop. A move started from the bar shows its progress there.
- Looking for a setting? Release, metadata and organization options are on the new Mirroring tab, and force-push protection is on Automation.
- Upstream v3.58.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.58.1))
- New screenshots** on the website, in the README and in the docs (#585). The homepage gallery and the README showed screens from v3.8 and v3.23, and the docs still had the Configuration page from before v3.58.0. Everything is retaken from v3.58.0, and the Sources page and the backup guide get screenshots of their own.
- The guides name the **Repository Cleanup** card instead of a "Handle orphaned repositories automatically" switch that no longer exists, and suggest sync intervals the Automatic Syncing card actually offers (#585).
- No changes to the app itself. Upgrading from v3.58.0 is optional.
- Upstream v3.59.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.59.0))
- Export and import settings** (#587, #592, #593, thanks @zwimer). **Export settings** at the top of the Configuration page downloads the settings, the sources and the organization and repository choices as a JSON file, without tokens, passwords or webhook URLs. It is sorted so it diffs cleanly in git. **Import settings** reads it back, on the same instance or a new one, and shows what would change before anything is saved. Tokens are not in the file, so sources that need one come back turned off until you enter it, and the dialog lists what is left to do. Also `GET /api/config/export` and `POST /api/config/import`.
- Pre-releases with assets** (#588, #591, thanks @zwimer). A separate cap on how many pre-releases keep their assets, so a run of release candidates keeps its notes without filling the disk. With assets at 8 and pre-releases at 3, the three newest pre-releases and the five newest stable releases get their files. The release numbers now sit in one table under **Releases & tags**. Also per organization and repository, and `RELEASE_PRERELEASE_ASSET_LIMIT`.
- Fewer beta labels** (#594). GitLab and Gitea / Forgejo sources (Codeberg included), the Forgejo destination and Git LFS mirroring have had three months of use and fixes and are no longer marked beta. The Git URL source and the GitHub and GitLab push destinations stay in beta.
- Repository cleanup now checks public only sources** (#589, #590, thanks @zwimer). For a source without a token, cleanup asked for the account's own repositories, which failed on every run, so a repository deleted there was never noticed. It now checks the organizations added to that source and looks up its other repositories one at a time.
- The per organization and repository **Mirror options** dialog uses the table's words: **Releases to keep**, **Releases with assets**, **Pre-releases to keep** and **Pre-releases with assets**.
## 3.56.1

- Update upstream from `v3.54.0` to `v3.56.1` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.54.0...v3.56.1))
- Upstream v3.54.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.54.1))
- Release asset uploads no longer fill the disk (#540, closes #539).
- When the destination answered before reading the whole upload, such as a reverse proxy refusing a large asset with 413, the temporary file stayed open after it was deleted. Its space only came back on a restart, and every sync that retried the asset leaked another one.
- Updating frees the space already taken, because the restart releases it. Nothing else to do.
- `AUTO_IMPORT_REPOS=false` now also holds for the run right after startup (#537, closes #532). With a schedule on, that run imported every repository from the sources on each restart.
- Mirrors follow a Gitea or Forgejo server that moved to a new address (#536, closes #535, thanks @tiennm99).
- Every repository recorded on the old address failed, and nothing updated the address. A repository is now repointed when the configured server already has a pull mirror of the same source in the expected place, and the token can push to it.
- The health check no longer asks GitHub on every call after one failed check for the latest release (#534, closes #533, thanks @tiennm99). A failed check is now kept for 15 minutes, along with the last version it knew.
- Release assets refused with 413:** the log shows `Failed to upload asset : 413`. A proxy in front of Gitea or Forgejo is limiting upload size. Raise the limit above your largest asset (`client_max_body_size` in nginx), or those assets keep failing.
- Upstream v3.55.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.55.0))
- Auto-import new repositories** switch on the Automation tab (#542, closes #541, thanks @zwimer for the idea).
- It sits next to Auto-mirror new repositories. When it's off, scheduled syncs and the run after startup only update the repositories you already have.
- Before this, auto import could only be turned off with `AUTO_IMPORT_REPOS=false`.
- `ENVIRONMENT_SEEDING`** decides whether environment variables are copied into the settings (#542, closes #541).
- They used to be copied only when `GITHUB_USERNAME`, `GITHUB_TOKEN`, `GITEA_URL`, `GITEA_USERNAME` or `GITEA_TOKEN` was set, so keeping your tokens in the UI meant giving up variables like `AUTO_IMPORT_REPOS`.
- `true` copies them without any of those five, and leaves the tokens and URLs saved in the UI alone. `false` never copies them. Leaving it unset changes nothing.
- `AUTO_IMPORT_REPOS`, when set, still wins over the new switch on every restart, like any other environment variable.
- Upstream v3.56.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.56.0))
- Run now** buttons for cleanup on the Automation tab (#553, closes #547, thanks @zwimer).
- Database Maintenance gets a Run now row at the bottom of the card. It trims the activity log with your retention period and says how many entries it removed.
- Repository Cleanup gets a Run now button next to Reconcile. It checks your sources right away instead of at the next check, and asks first when its action would change anything.
- While a run is going, the card shows its progress. When it finishes it says what it did, and the info button next to the result lists the repositories and any errors.
- Database maintenance can also be run with `POST /api/cleanup/maintenance`.
- Database maintenance's next run follows the retention period (#553, closes #548, thanks @zwimer).
- Changing the retention period kept the old next run, so going from 3 months to 1 day still waited up to a week. Shortening it now brings the next run forward, and lengthening it never pushes back a run that's due.
- Repository cleanup also moved the next maintenance run a day out whenever it found a repository whose source was gone. It no longer touches it.
- The compose files and the Docker examples in the docs drop all Linux capabilities and set `no-new-privileges` (#545, closes #544, thanks @zwimer). The app never used any of them, so nothing changes day to day. If you run the container as root, remove `cap_drop` or make sure the data directory belongs to root.
- The Repository Cleanup card now says it checks every 6 hours and with each scheduled sync, which is when it actually runs.
- Data Retention only controls how long the activity log is kept. Repositories whose source is gone are handled by Repository Cleanup on its own schedule.
- Upstream v3.56.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.56.1))
- Issue and pull request syncs make fewer GitHub requests that count against the rate limit (#555, thanks @cypherbits).
- The incremental listing carries the time of the last pass, so every sync asked for a new URL and never got GitHub's "not modified" answer, which is free.
- That time is now rounded down to the hour, so the pull request pass gets the free answer for the listing the issue pass just made, and syncs less than an hour apart share it too.
- A sync may look again at up to an hour of issues and pull requests that are already mirrored. They are updated in place, not copied again.
- Issues that GitHub lists with no comments no longer get a separate request for their comments (#556, thanks @cypherbits). The listing already says how many there are, so this saves one request per such issue, most of all on a full pass.
## 3.54.0

- Update upstream from `v3.53.0` to `v3.54.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.53.0...v3.54.0))
- Upstream v3.53.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.53.1))
- Mirroring release assets no longer eats the machine's memory (#523).
- Each asset was held in memory while it was copied from the source to the destination, and copied again on the way, so one asset took up to about three times its size, and the memory was not given back between assets. A 300 MB asset took about 1 GB, and a repository with large assets could push the machine into swap.
- Assets now pass through a file in the data directory (`data/tmp/release-assets`, next to the database), so a sync holds only a small piece of an asset at a time. In testing, a 1 GB asset peaked at about 160 MB instead of 1.3 GB.
- The data directory needs free space for the largest asset while it is copied. Each file is removed after its upload, and anything a crash leaves behind is cleared after a day.
- Uploads to the destination now use chunked transfer encoding instead of a Content-Length header.
- A large repository whose first mirror took longer than five minutes no longer fails (#521, #502).
- gitea-mirror stops waiting for a request after five minutes, but Gitea and Forgejo keep importing. The first mirror failed with `Network error: The operation timed out.`, and Retry then failed with "not a mirror" and `HTTP 400: Bad Request`, because the repository has no mirror settings until the import ends.
- When the migrate call gets no answer, from that timeout or from a proxy, gitea-mirror now checks the destination and follows the import if one is running. Retry, Sync and scheduled syncs also wait for a running import, up to 30 minutes.
- A failed import stays on the destination looking exactly like one still running. The message after the wait, and the "not a mirror" error, now say to delete the repository there and retry.
- Upstream v3.54.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.54.0))
- Security
- Saved tokens and secrets can no longer be read back (#528).
- `GET /api/config` and `GET /api/sources` returned the source and destination tokens, the ntfy, Apprise and Gotify tokens and the webhook signing secret in plain text, so anything that could read settings, a read only API key included, could copy them.
- They now come back empty, with `hasToken` (`hasSecret` for the webhook signing secret) saying whether one is saved. An empty field keeps the saved value and a new one replaces it. The optional ntfy token and webhook signing secret get a **Remove** button.
- A saved token is only sent to the address it was saved for: the same scheme, host and port. Pointing the destination, a source or a notification service somewhere else without entering a new token is refused with a message saying so.
- SSO no longer creates an account for anyone the identity provider knows (#530).
- Email sign-up closes once the first account exists, but SSO kept creating accounts, so with Google as a provider any Google account could get in.
- Once an account exists, SSO now only creates one when the email belongs to the provider's Email Domain. `AUTH_ALLOW_SIGNUP=true` lets anyone in, as it does for email sign-up.
- An SSO sign-in is no longer linked to a local account from another domain (#530).
- When the provider said the email was verified, the sign-in was linked to the local account with that email whatever the provider's Email Domain, so someone who could get that email at the provider could take over the account. Linking now only happens for emails in the provider's domain.
- Settings saved on the Configuration page no longer turn back off at every restart when a GitHub or Gitea credential is set through environment variables (#525).
- A true/false variable that was not set counted as false and was saved over the stored value on each start. That switched off topics, metadata mirroring, private repositories, the schedule and more, and reset the mirror strategy.
- A variable that is not set now keeps the stored value. One that is set still wins.
- Discover** on the SSO provider form no longer fills the Domain field with the provider's hostname, such as `accounts.google.com` (#531). The form and the provider list warn when Domain is the provider's hostname.
- The docs website now holds all the user docs, with new pages for tokens and permissions, repositories and organizations, reverse proxies, backups and upgrades, and troubleshooting, plus a full API reference (#526, #527, #529).
- Broken links between pages work again, and many pages were corrected against the code. The README is a short overview, and the pages in `docs/` that repeated the website now point to it.
- SSO:** check that each provider's Domain is your users' email domain (`example.com`), not the provider's hostname. A provider saved with the hostname now refuses new people with `SIGNUP_CLOSED` and won't link existing accounts that sign in through it for the first time. The provider list shows a warning on those. People who have already signed in through SSO are not affected.
- Scripts** that read tokens back from `/api/config` or `/api/sources` need to keep their own copy.
## 3.53.0

- Update upstream from `v3.51.8` to `v3.53.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.51.8...v3.53.0))
- Upstream v3.52.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.52.0))
- Git URL source** (beta): mirror any repository that can be cloned over http(s), for hosts with no API this app knows, such as cgit, gitweb, Gitflic or kernel.org (#514, #508).
- Connect the host as a source on the Configuration page. A username and password are only needed if the host asks for a login.
- Add repositories one at a time by pasting their clone URL on the Repositories page.
- Branches and tags are mirrored. There is nothing to list on such a host, so there is no import, no organizations or stars, and no releases or issues. Cleanup never treats these repositories as deleted upstream.
- Force push detection needs the GitHub API, so use the Always Backup snapshot strategy for these repositories.
- SSH remotes are not supported.
- Upstream v3.53.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.53.0))
- `GITLAB_PAGE_SIZE`** sets how many projects a GitLab listing asks for at a time, from 10 to 100 (default 100) (#506).
- Listings start at 100 and drop to 50, 20, then 10 when a page times out. On a slow GitLab that cost about 30 s per step on every import and scheduled run.
- Set it lower, for example `GITLAB_PAGE_SIZE=20`, to start there instead. The step down still runs below it.
- Any other value is ignored with a warning in the log.
- Security
- The app now uses Astro 7.4.7 and its node adapter 11.1.13 (GHSA-r3h5-4585-7x3w: Astro's image endpoint could read files from a folder whose name differs from the build output folder only in letter case, on case-sensitive filesystems. GHSA-mh32-jxcr-mh9f: attribute injection in dynamic tag names). The docs site got the same bump.
## 3.51.8

- Update upstream from `v3.51.7` to `v3.51.8` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.51.7...v3.51.8))
- Upstream v3.51.8 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.8))
- A mirror the destination refuses to create now says why (#511). Gitea and Forgejo reject the request with a plain sentence, such as "You can not import from disallowed hosts." for a source on a private address when `ALLOW_LOCALNETWORKS` is off, but the error only read "HTTP 422: Unprocessable Entity". That sentence is now added to the error, cut to one short line.
- The Dashboard's repository list links to the destination for repositories that are mirroring, syncing or archived, like the Repositories page does, and its status labels are capitalized the same way (#512).
## 3.51.7

- Update upstream from `v3.51.5` to `v3.51.7` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.51.5...v3.51.7))
- Upstream v3.51.6 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.6))
- GitLab imports timing out on slow instances** (#507, fixes #506, thanks @tiennm99 for the report and measurements). Importing from a busy self-hosted GitLab failed with `TimeoutError: The operation timed out.`, because projects were listed 100 to a page and the instance needed longer than the 30 second request limit to answer. Projects are now listed 20 to a page, which answers in a few seconds on the same instance. The group list stays at 100.
- A GitLab import now makes more, smaller requests: about 5 times as many project listing requests as before.
- Upstream v3.51.7 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.7))
- GitLab project listing back to full speed** (#509, follow-up to #507 and #506). v3.51.6 listed GitLab projects 20 to a page so a slow instance would not time out, which made the listing about twice as slow on a fast one: 300 projects from gitlab.com took about 11 s at 100 a page and 20 s at 20. Listings ask for 100 a page again. When a page times out, the listing carries on from the same place at 50, then 20, then 10 a page, and keeps the smaller size for the rest of that listing.
- A slow GitLab instance still imports, after losing 30 seconds to each timeout on the way down to a page size it can answer.
## 3.51.5

- Update upstream from `v3.51.3` to `v3.51.5` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.51.3...v3.51.5))
- Upstream v3.51.4 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.4))
- Backup environment variables were ignored** (#504, fixes #503, thanks @tiennm99 for the report). `PRE_SYNC_BACKUP_STRATEGY`, `PRE_SYNC_BACKUP_ENABLED`, `PRE_SYNC_BACKUP_KEEP_COUNT` and `PRE_SYNC_BACKUP_RETENTION_DAYS` had no effect, because a new configuration stored the built-in backup settings and a stored setting wins over the environment. They now set the starting values, and so does `PRE_SYNC_BACKUP_DIR`, which a first sign in also overrode.
- Backups turned back on by a restart.** With environment configuration, a configuration from before backup strategies existed that had backups off was stored as Smart on restart. It now stays disabled.
- Existing configurations keep their backup settings. The variables only apply when a configuration is created, so change existing settings on the Configuration page.
- If you had backups off from before backup strategies and run with environment configuration, check the backup mode on the Configuration page, since an earlier restart may have stored Smart.
- Upstream v3.51.5 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.5))
- A Postgres `DATABASE_URL` started the app over with an empty database** (#505, refs #502 and #358). gitea-mirror only supports SQLite. Until v3.25.0 it did not read `DATABASE_URL` at all, so a setup with a `postgresql://` URL there kept its data in `data/gitea-mirror.db`. From v3.25.0 the URL was read as a file path, which opened a new, empty database outside the data volume, and the push engine put its clones next to it. Any scheme other than `sqlite://` and `file:` is now ignored with a warning, and the app uses `data/gitea-mirror.db` again.
- If your setup looked wiped after an upgrade and you have a `postgresql://` or other non-SQLite `DATABASE_URL`, this release opens your earlier data again. Remove the variable, or set it to `file:data/gitea-mirror.db`, to drop the warning.
- Anything you set up again after hitting this lived in that other file, outside the data volume, and is not carried over.
## 3.51.3

- Update upstream from `v3.51.2` to `v3.51.3` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.51.2...v3.51.3))
- Upstream v3.51.3 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.3))
- Security
- Forgejo release assets linked by URL** (#501). The owner of a mirrored Forgejo repository could run the mirror out of memory with an asset linked to their own server. The download read whatever that server sent with no limit, and a redirect with an endless body kept streaming after the outbound guard had refused it, because Bun keeps reading a response whose body was cancelled. Linked assets are now capped at 512 MB and 15 minutes and skipped with a warning past either, and every response a download does not use is aborted, which is what closes its connection. This affects v3.38.0 and later.
- Release asset downloads that hang** (#501). Downloads had no timeout, so a connection that stopped sending held the sync for good. Every asset download now gives up after two minutes without data. The asset fails and the next sync tries again.
- A linked asset larger than 512 MB, or one that takes longer than 15 minutes, is now skipped with a warning in the logs. Assets stored on the source itself have no size cap.
## 3.51.2

- Update upstream from `v3.51.1` to `v3.51.2` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.51.1...v3.51.2))
- Upstream v3.51.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.2))
- Security
- Forgejo release assets linked by URL.** Forgejo lets a repository's owner attach a release asset as a link to any address. Mirroring that repository with release mirroring on sent your source token to that address and stored the response as a release asset on your mirror. The owner needed no account on your instance. These assets now download without the token and only from public addresses, checked on every redirect. This affects v3.38.0 and later.
- GitLab and GitHub destinations.** The address is now checked on every request and every redirect, not only when the destination is saved, so a name that later resolves to the cloud metadata address, or a redirect to it, is refused. A destination token no longer follows a redirect to another host.
- Outbound guard.** It now connects to the address its check saw. It used to look the name up twice and could send the request unpinned if the second answer was a blocked address.
- If you mirror releases from a Forgejo source such as Codeberg with a token, and mirror repositories you do not fully trust, rotate that token.
- An external asset on a private or local address is now skipped with a warning in the logs, for example a self hosted Forgejo linking to a file on its LAN.
## 3.51.1

- Update upstream from `v3.51.0` to `v3.51.1` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.51.0...v3.51.1))
- Upstream v3.51.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.1))
- Mirrors left without releases after a gateway timeout** (#498, fixes #496). A reverse proxy in front of Gitea can time out on the import while Gitea carries on. The retry then found the repository in place, marked it mirrored and stopped, so it stayed green with no releases, issues or other metadata, and with scheduling off nothing ever came back for them. Finding an existing mirror now runs a full sync, after waiting up to 30 minutes for an import Gitea is still running.
- Release assets of private GitHub repositories** (#497, thanks @zfb132). Every asset failed with `404 Not Found`, because the browser download URL does not accept API tokens on a private repository. They now download through GitHub's REST asset URL. Each of those downloads spends one API request and stops when the rate limit gate closes. Public repositories keep the browser URL, which spends none.
- Repositories already left without releases this way catch up on their next sync. With scheduling off, press **Sync** on them.
- Pressing **Mirror** on a repository that is already in Gitea now runs a full sync, and its status ends as synced rather than mirrored.
## 3.51.0

- Update upstream from `v3.50.0` to `v3.51.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.50.0...v3.51.0))
- Upstream v3.51.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.51.0))
- Stalled sync warning** (#494, follow-up to #493). Gitea and Forgejo accept a mirror sync request with a 200 and queue it, so a stuck mirror queue used to look like a working sync while commits and releases stopped arriving. gitea-mirror now checks on each sync whether Gitea ran the previous request, using the repository's last mirror run time it already reads, so it adds no API calls. A request Gitea has not run after an hour gets a warning in the Activity Log that points at **Site Administration > Monitoring > Queues > mirror** in Gitea, and a notification through the **Sync errors** switch, at most one every six hours.
- The Dashboard's Repositories and Recent Activity lists run down to the bottom of the screen instead of stopping at eight rows, so a large screen shows more and a small one fewer (#495). They follow the window as it is resized.
- Organization cards no longer cut off their Gitea and GitHub buttons on large screens (#495). Cards are a little wider now, and a longer label such as Forgejo moves the buttons onto a second line.
- The stalled sync check only covers syncs gitea-mirror requests, on its schedule or from **Sync**. A mirror left only to Gitea's own interval is not checked.
## 3.50.0

- Update upstream from `v3.49.0` to `v3.50.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.49.0...v3.50.0))
- Upstream v3.50.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.50.0))
- Issue filters** (#491, thanks @cypherbits). Under **Mirror Content > Repository metadata**, Issues now has three options of its own, and each can be overridden per organization and repository in **Mirror options**:
- State**: all issues, open only or closed only. The filter decides which issues get created. An issue that is already mirrored keeps following GitHub, so closing it there still closes the copy.
- Copy comments**: off skips comments, and with them the comment listing for each issue.
- Copy images and attachments**: off removes images, videos and files attached on GitHub from issue bodies and new comments, and leaves `[media omitted]` in their place.
- Destination filter on Repositories** (#492, thanks @cypherbits). The new **All destinations** filter lists repositories by the owner or organization they mirror into, worked out the way the mirror does it: the starred organization, the repository's own destination, its organization's destination, then the mirror strategy.
- The Organization column on the Repositories page shows the same destination the mirror uses (#492). It used to show the Gitea user for personal repositories under the mixed strategy, though those mirror into the organization.
- Changing the issue state filter runs a full issue pass on the next sync, so issues the old filter left out are picked up.
- With images and attachments off, mirrored issue bodies lose their media the next time they sync. Comments that are already mirrored keep theirs.
## 3.49.0

- Update upstream from `v3.46.0` to `v3.49.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.46.0...v3.49.0))
- Upstream v3.47.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.47.0))
- Storage page** (#480, #479). A new **Storage** page in the sidebar shows how much space your mirrors take on the destination: the total, Git + LFS, release assets and how many mirrors are measured, bars by destination owner and for the largest repositories, and a table you can sort, search and filter by owner. A repository whose release assets are most of its size gets a hint that a lower release limit removes the oldest releases on the next sync. The same numbers are available from `GET /api/storage`. Thanks to @MajMcCloud for the idea and the first design.
- Sizes are recorded during syncs, from responses the sync already fetches (the destination repository lookup and the destination release listing), so this adds no requests to GitHub or to your destination.
- The page starts empty after the upgrade and fills in as each repository syncs. The Git + LFS size is read before the sync pulls, so it trails by one sync. Release asset sizes are recorded for repositories that mirror releases.
- Only Gitea and Forgejo destinations are measured. Mirrors pushed to GitHub or GitLab do not appear on the page.
- The database gets four new columns on the `repositories` table at startup (migration 0021).
- Upstream v3.48.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.48.0))
- Refresh sizes** on the Storage page (#483). The Storage page no longer has to wait for every mirror to sync before it fills in. **Refresh sizes** measures every mirror now, with its progress on the button. It only reads your destination: one repository listing per owner, the single repository lookup for a mirror the listing does not have, and the release listing of repositories that mirror releases. Nothing is requested from GitHub. The same refresh is available as `POST /api/storage/refresh`.
- Pages keep their data** (#484). Dashboard, Repositories, Organizations, Storage and Activity Log keep what they last showed in this browser tab. Going back to one shows its data at once and refreshes it in the background, instead of starting from a skeleton and loading the whole list again. Nothing is written to browser storage; a reload or a new tab starts fresh.
- Large libraries stay light** (#484). The Repositories page built a card for every repository even on desktop, where the cards are hidden, and the Storage table rendered every row. Only the layout on screen renders now, and both lists only draw the rows near the viewport. With 3,000 repositories the Repositories page went from about 124,000 elements to under 1,000.
- Smoother table scrolling** (#484). Scrolling the desktop Repositories table re-rendered the filters and every visible row on each step. Only the rows coming into view render now. With the CPU slowed 4x, a scroll frame went from about 31 ms to about 13 ms.
- Destination release listings stopped after 30 releases (#483). Gitea and Forgejo ignore `per_page` and return 30 releases a page, and the listing treated that short page as the end. Because of that:
- the release limit only trimmed within the newest 30 releases on each sync
- the Storage page counted at most 30 releases per repository
- the release filter preview listed only the newest 30 tags.
- The sync button on an archived repository says **Sync** like the other rows, instead of **Manual Sync**, which pushed the status badge out of line (#482). Hovering it explains that automatic syncs are off for archived mirrors.
- Security
- zod 4.6.7 (#481, GHSA-mrhx-c7xc-m3w5). Older zod validated every element of an array longer than its `.max()`, so an oversized list could run the process out of memory. In this app that list is the MCP tools' `repositoryIds`, which needs an API key.
- The next sync can delete older releases.** Retention and the release filters used to see only the newest 30 releases in the destination. They now see all of them, so a repository with more releases than its release limit, or with older releases your filters exclude, has those removed on its next sync. A release limit of 30 or more never trimmed anything before.
- Upstream v3.49.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.49.0))
- Remove old release assets** (#489, closes #485, thanks @MajMcCloud). **Assets for latest** only decides what a sync uploads, so files already on Gitea stayed when you set or lowered it. A new switch under the release settings, **Remove old release assets**, deletes the attachments of every mirrored release past that count on each sync. The releases, their notes and their tags stay. It is off by default and can also be set with `PRUNE_OLD_RELEASE_ASSETS=true`. A release whose attachments cannot be listed is left alone until the next sync, and releases that already have no attachments cost no extra requests.
- The Activity Log failed to load once a sync had written a release filter warning (#488, thanks @MajMcCloud). Since v3.44.0, when the release filters remove every release a repository had, the sync records an "All releases removed" warning. The activity feed did not accept that status and answered with an error instead of the list.
- The owner and organization filters on the Repositories page and the name filter on the Activity Log sort names alphabetically regardless of case (#487, thanks @MajMcCloud, and #490).
- Remove old release assets deletes files from your destination.** On the first sync after you turn it on, every mirrored release past **Assets for latest** loses its attachments. The switch is global, but the count comes from each repository's own asset limit, including organization and repository overrides.
## 3.46.0

- Update upstream from `v3.45.0` to `v3.46.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.45.0...v3.46.0))
- Upstream v3.46.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.46.0))
- MCP endpoint** (#478). Gitea Mirror now serves [MCP](https://modelcontextprotocol.io) at `/api/mcp`, so Claude, Cursor and other MCP clients can check on your mirrors, find failures, add repositories and organizations, and start syncs and retries. It takes an API key in `x-api-key`. Eight tools: `list_repositories`, `get_repository`, `list_failures`, `list_organizations`, `add_repository`, `add_organization`, `sync_repositories` and `retry_repositories`. None of them delete, archive or change settings. Setup is on the [MCP docs page](https://gitea-mirror.raylabs.io/docs/mcp/). For Claude Code:
- Read only API keys** (#478). **Create key** in the **API Keys** card has an **Access** choice, and read only keys get a badge in the list. A read only key can call every `GET` endpoint; any `POST`, `PUT`, `PATCH` or `DELETE`, and every `/api/auth/*` call except `get-session`, gets `403` with the code `API_KEY_READ_ONLY`. The MCP tools go through the same check, so a read only key can look but not change anything. Existing keys keep full access.
- The MCP tools call the app's own REST API at the address it listens on (`HOST` and `PORT`, under `BASE_URL`). If that address is not reachable from inside the app, set `MCP_INTERNAL_URL`, for example `http://127.0.0.1:4321`.
- `gitea-mirror-mcp`, the stdio bridge for Claude Desktop and Cursor in `mcp/`, is not on npm yet, so the `npx -y gitea-mirror-mcp` command in the docs does not work for now. Until it is published, build it from a checkout (`cd mcp && npm ci && npm run build`, needs Bun) and use `node /path/to/gitea-mirror/mcp/dist/index.js` as the command.
## 3.45.0

- Update upstream from `v3.43.0` to `v3.45.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.43.0...v3.45.0))
- Upstream v3.44.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.44.0))
- Release filters** (#471, thanks @MajMcCloud). Under the Releases switch in the mirror settings there is now a **Pre-releases** switch: turn it off to skip releases the source marks as pre-release. **Custom tag rules...** opens a dialog with **Include tags** and **Exclude tags** lists. A pattern is a glob over the whole tag (`v1.*`, `*-rc.*`) or a regular expression in slashes (`/^v\d+\.\d+\.\d+$/`), matched case-insensitively, and an excluded tag wins over an included one. Both settings can also be set per organization and per repository in **Mirror options**, where Inherit (or empty lists) means the level above. The filters need a GitHub or Gitea/Forgejo source.
- The release limit counts the releases that match, so "the newest 10" means the newest 10 matching releases.
- `RELEASE_TYPE` (`all` or `stable`), `RELEASE_INCLUDE_TAGS` and `RELEASE_EXCLUDE_TAGS` set the global defaults.
- Security
- git-lfs in the image is built with Go 1.27.3, golang.org/x/net 0.61.0 and golang.org/x/crypto 0.58.0, which clears the Go standard library and x/net findings Docker Scout reported against it. (#473)
- npm packages bumped in the app and the docs site: sharp 0.35.5, smol-toml 1.9.1, source-map-js 1.2.2 and http-cache-semantics 4.3.0, plus vite 8.1.6 for the site. http-cache-semantics 4.3.0 is outside the advisory's range but does not change the affected code; it is only used by Astro at build time, so nothing in the running app loads it. (#473)
- The VEX statement for zlib CVE-2026-85091 (no fix in any Debian release) never matched the published image because its product ID put the registry in the wrong place, so Scout kept reporting it on ghcr.io. The statements now use `pkg:docker/raylabshq/gitea-mirror?repository_url=ghcr.io`. (#473)
- Filters remove releases that are already mirrored.** When a filter is active, the next sync deletes releases in Gitea that no longer match. The tag rules dialog lists the releases the destination holds and crosses out the ones your draft rules would delete, so check a pattern there before saving. If the filters remove every release a repository had, the activity log shows an "All releases removed" warning, and the Sync errors notification sends the same alert.
- Nothing changes until you turn a filter on: the default is all releases and no tag rules. No migration.
- Upstream v3.45.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.45.0))
- API additions for integrations** (#476, for #472). `GET /api/repositories/{id}` and `GET /api/organizations/{id}` return a single repository or organization, so a script can watch one mirror without fetching the whole list. When a repository or organization is already tracked, the `409` from `POST /api/sync/repository` and `POST /api/sync/organization` now includes the stored record, so its `id` is there to start a mirror.
- `role` is optional on `POST /api/sync/organization`. A new organization without one is added as `member`, and a forced re-add without one keeps the stored role instead of overwriting it. An unknown role is refused with `400`. (#476)
- A path or method under `/api` that has no endpoint answers with a JSON `404` that names the method and path, instead of the HTML "Page Not Found" page. (#476)
- Adding a user account as an organization still answers `404`, and the message now says that user accounts cannot be added as organizations. (#476)
- The API docs list the organization endpoints with their status codes, the `host` and `path` fields for pasted URLs, and where the ids come from. They also note that every `POST`, `PUT`, `PATCH` and `DELETE` from a script needs `Content-Type: application/json`, even without a body; without it the request is refused with `403`. (#476)
- Security
- astro 7.3.5 in the app and the docs site, for GHSA-mpr7-6m5w-76rw (CSS injection in View Transitions, low). @astrojs/node moves to 11.1.6 with it. (#475)
- The app's own lockfile still had vite 8.0.0 and 8.1.5, inside the October vite advisories that #473 fixed for the docs site only. The app now uses vite 8.1.6 as well. (#475)
## 3.43.0

- Update upstream from `v3.42.0` to `v3.43.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.42.0...v3.43.0))
- Upstream v3.43.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.43.0))
- You can now pick which new repositories send a notification (#468, thanks @MajMcCloud). Under Settings, Notifications, "New repositories discovered" has three switches below it: in your account, in an organization, and starred repositories. They only apply while the main switch is on. All three are on by default, and a configuration saved before this release behaves as all three on, so nothing changes until you turn one off.
## 3.42.0

- Update upstream from `v3.41.0` to `v3.42.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.41.0...v3.42.0))
- Upstream v3.42.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.42.0))
- GitHub sources can now sign in as a GitHub App installation instead of a personal access token (#457, thanks @jwillaz). Pick "GitHub App installation" under Authentication in the Sources card and enter the App ID, installation ID and PEM private key. The private key is encrypted at rest and never returned by the API. App requests count against the installation's own rate limit, not your user account's. The App only sees the repositories it is installed on, so starred repositories and star lists still need a token. Setup and permissions are in [docs/SOURCE_PROVIDERS.md](https://github.com/RayLabsHQ/gitea-mirror/blob/main/docs/SOURCE_PROVIDERS.md).
- App installation tokens expire after an hour. Gitea Mirror stores a fresh one on each mirror before every sync and turns off Gitea's own pull schedule for App-backed repositories, so keep the Gitea Mirror scheduler on for them. This needs Gitea 1.27 or later as the destination. Gitea 1.26 and earlier, and Forgejo, cannot update a mirror's credentials through the API, so App-backed repositories are refused there with an error. Use a token for those. GitHub and GitLab destinations work with any version.
- The dashboard's last sync time now includes manual syncs, not only scheduler runs.
## 3.41.0

- Update upstream from `v3.40.4` to `v3.41.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.40.4...v3.41.0))
- Upstream v3.40.5 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.40.5))
- The server no longer shuts down when a dashboard tab disconnects on Bun 1.4 (#465, #466). On Bun 1.4.0 and later, closing the browser's event stream closed the stream before our cleanup ran, the cleanup then threw, and the uncaught exception took the whole process down. Both event stream routes now handle that order. Bun 1.3.x was never affected, so the Docker image (Bun 1.3.14) did not have this problem; source installs that take the latest Bun did, including the Proxmox community script.
- A shutdown caused by a crash now exits with status 1 instead of 0, so a service unit with `Restart=on-failure` (the Proxmox community script's unit) restarts the service instead of leaving it stopped.
- Upstream v3.41.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.41.0))
- The "New repo discovered" notification now works (#464, thanks @MajMcCloud). It was listed in the notification settings as coming soon. When a discovery pass (scheduled sync, boot auto-start or the manual organization sync) imports new repositories, you get one alert per owner or organization listing what was imported. Starred repositories arrive as a single "Starred" alert. A large import lists the first 10 names plus a count of the rest, so one pass never floods your provider. It is off by default; turn it on under Settings, Notifications.
- `bun run build` no longer runs out of memory on installs that keep repository backups inside the project directory (#465, #467). Tailwind scans every file under the project root for class names, and the default backup directory `data/repo-backups` sits there on source installs such as the Proxmox community script. Large git bundles were read into memory and the kernel killed the build. The scan is now limited to `src/`. Docker images were not affected, since the image is built without a data directory. The stylesheet also lost about 27 KB of classes that only the documentation site used.
## 3.40.4

- Update upstream from `v3.40.3` to `v3.40.4` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.40.3...v3.40.4))
- Upstream v3.40.4 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.40.4))
- Mirrored issues and pull requests are now assigned to their milestones (#460, #463). Milestones were created in Gitea, but no issue was ever put on one. Milestones now sync before issues and pull requests, new items are created with their milestone, and existing items get it set, changed or cleared when GitHub differs.
- Items mirrored before this release that have not changed on GitHub get their milestone on the next weekly full pass. Anything that changes on GitHub picks it up on its next sync.
- A milestone made in Gitea alone is never assigned or cleared by the mirror. If milestone mirroring is off for a repository, its issues' milestones are left as they are.
- Mirrored milestones now follow GitHub after they are created. Closing or reopening a milestone, changing its due date or editing its description on GitHub carries over to Gitea. Before, milestones were only ever created and then left as they were.
- A mirrored issue whose title mentions `[PR #N]`, such as "Revert [PR #12]", is no longer mistaken for the mirror of that pull request.
- The password reset CLI works again (#461, thanks @xbreaker). `bun run reset-password` failed with `TypeError: undefined is not an object (evaluating 'db.query.users.findFirst')` in both source and Docker installs, and inside the Docker image the `manage-db` scripts pointed at a source file the image does not ship. They now run the bundled `dist/scripts/manage-db.js`, so `docker exec bun run reset-password -- --email=... --new-password=...` works.
- The NixOS module no longer prints the `'system' has been renamed to 'stdenv.hostPlatform.system'` evaluation warning (#459, thanks @CrumblyLiquid).
## 3.40.3

- Update upstream from `v3.40.2` to `v3.40.3` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.40.2...v3.40.3))
- Upstream v3.40.3 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.40.3))
- The Activity Log summary no longer shows a repository as syncing after a quick sync finished (#454, #455). Events are stored to the second, and a sync that starts and finishes in the same second could come back in the wrong order, so the start event was counted as the current state. Activities now come back newest first within the same second too, and the summary counts a finish over a start from the same second.
- The documentation site builds on Cloudflare Pages again (#456). A stale `www/bun.lock` left from before the site moved to pnpm made the build image install with bun and fail. No change to the application.
## 3.40.2

- Update upstream from `v3.40.1` to `v3.40.2` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.40.1...v3.40.2))
- Upstream v3.40.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.40.2))
- Issue and pull request passes over large repositories now finish across rate limit resets (#449, #453)
- A pass stopped by the rate limit keeps the items it finished. The next run continues from there and only redoes an item if it changed in the meantime. Before, every run started over from the first item, so a repository too large for one hour of budget never completed a pass.
- The weekly full pass no longer fetches comments for issues, or the details, commits and files of pull requests, that are already in the destination and unchanged since the last completed pass. It lists everything and corrects title, body, state and labels from the listing, which is about one request per hundred items.
- A sync paused by the rate limit logs one line instead of the full error object, and its activity entry says it was paused.
## 3.40.1

- Update upstream from `v3.38.1` to `v3.40.1` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.38.1...v3.40.1))
- Upstream v3.38.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.38.2))
- Security
- Source and destination URLs stored through `POST /api/sources`, `PUT /api/sources/:id` and the configuration save now go through the outbound guard: link local and cloud metadata addresses are refused, private networks stay allowed (#448)
- The source fetch helper pins plain http to the checked address and no longer follows redirects, like the connection tests and the notification providers
- Source errors carry the URL and status only; the upstream response body never enters the message
- Errors raised by a request to another host are never forwarded to API clients, whatever words they contain
- Upstream v3.39.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.39.0))
- The watermark is stored per repository in the metadata state and only advances when a pass finishes with no failed item, so anything that failed is listed again next time.
- A full pass still runs on the first sync, after Reset metadata, when the last full pass is 7 or more days old, and when the destination has no mirrored issues or pull requests (for example after it was recreated).
- Existing installs need no action. The first sync after upgrading is a full pass and later ones are incremental.
- Upstream v3.40.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.40.0))
- The choice is remembered per browser, next to the theme and time format preferences.
- On a phone the table scrolls sideways inside its own container with the organization column pinned to the left edge.
- Upstream v3.40.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.40.1))
- Every GitHub client now holds its requests while the source is paused. A limit that resets within two minutes is waited out inside the request; a longer one fails the request at once without contacting GitHub. Only the rate limit probe endpoint stays open, so the pause can end early when GitHub reports budget again.
- The retry helper no longer retries a rate limit refusal and stops starting the remaining items of the batch.
- A refusal inside the issues, pull requests, releases, labels or milestones pass fails the repository instead of moving on to the next component. The scheduler already puts such a repository back to its previous status and retries it a minute after the reset; with the incremental sync from v3.39.0 the watermark stays put as well.
- A secondary rate limit pauses the whole client for its retry-after window, not only the request that was told to slow down.
## 3.38.1

- Update upstream from `v3.36.2` to `v3.38.1` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.36.2...v3.38.1))
- Upstream v3.37.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.37.0))
- Scheduler stuck as "already running" after a GitHub rate limit** (#437). Every rate-limited request used to sleep for the full reset window inside the scheduler run, so a large sync could hold the lock for hours and only a restart helped. Waits of up to two minutes are still slept off; a longer reset pauses the source, the run stops at the next batch or repository, and the next run is moved to just after the reset. Repositories that failed only on the limit go back to their previous status and are retried on their own.
- Sync Organization** (#429). The organization card menu can re-sync an organization that is already mirrored: it re-lists the repositories from the source, mirrors the imported ones and syncs the rest.
- CSV export** (#428). Export CSV buttons on the repositories and organizations pages, backed by `GET /api/repositories/export` and `GET /api/organizations/export`. The table minus the internal fields; API keys work on both routes. Values a spreadsheet would run as a formula are prefixed with a quote.
- Login page can open on SSO** (#438). `AUTH_DEFAULT_METHOD=sso` sets the instance default, and each browser remembers the method it last signed in with.
- Security
- devalue floor raised to 5.9.2 in the application and the documentation site (GHSA-9rgm-9g3h-6x36). Both lockfiles resolve 5.9.4.
- Upstream v3.38.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.38.0))
- Releases mirror from Gitea and Forgejo sources, Codeberg included (#440, #446)
- The release mirror lists releases through the repository's own source instead of always through the GitHub API, and keeps the same release limit, asset limit, per-destination lock, tag check and retention pruning
- Release assets are downloaded with the credentials of the host they live on: a Gitea or Forgejo source uses its own token, a public one needs none, and a GitHub repository uses its own source token
- The release switch and its two limits are enabled for Gitea and Forgejo sources; GitLab stays code only
- Upstream v3.38.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.38.1))
- Security
- `POST /api/gitea/test-connection` and `POST /api/github/test-connection` now require a signed-in user. They were the only non-public API routes without a guard and made a server side request to any URL in the body (#447)
- Email sign-up is closed server side once an account exists. `AUTH_ALLOW_SIGNUP=true` reopens it; the first account is always allowed
- SSO providers are scoped to the user who created them for listing, updating and deleting, and the OIDC client secret is no longer returned by the API. Leaving the secret blank when editing keeps the stored one
- HTTP errors from Gitea and other hosts no longer include the upstream response body in the message
- Requests to user supplied URLs (connection tests, OIDC discovery, ntfy, Gotify, Apprise and webhook notifications) refuse link local and cloud metadata addresses and no longer follow redirects. Private networks stay allowed because mirroring to a LAN Gitea is the normal deployment
## 3.36.2

- Update upstream from `v3.36.1` to `v3.36.2` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.36.1...v3.36.2))
- Upstream v3.36.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.36.2))
- `latest` image tag lagging behind a release** (#425). A merge and the version bump that follows it both built the image and both pushed `latest`; on 3.36.1 the older build finished last. The workflow now runs one build per ref at a time, `latest` is pushed only by a stable release tag build, and main builds push `edge` and the short commit sha.
- Automation card showing a schedule that was not the one running** (#427). A fresh install started with scheduling on a plain 24 hour interval counted from first login while the card showed 22:00 daily. The card now says what actually runs when a plain interval is stored (from `SCHEDULE_INTERVAL`, `GITEA_MIRROR_INTERVAL` or an older version), shows the stored timezone, and offers a one-click switch to the browser timezone.
- Ignore Organization did not stop its repositories from syncing** (#429). The organization's repositories are now ignored with it and restored on Include, and rediscovery skips ignored organizations. Cancelling a sync that is already running is still not possible; that part of #429 stays open.
- Organization cards said Gitea for a Forgejo destination** (#430).
- Nix snippets missing the module import** (#426).
- A new configuration starts with scheduling off unless `SCHEDULE_ENABLED=true`, `SCHEDULE_INTERVAL` or `GITEA_MIRROR_INTERVAL` turns it on, matching the environment loader. Enable it from the automation card and it stores the clock schedule in your browser timezone. Existing configurations are not touched.
## 3.36.1

- Update upstream from `v3.35.1` to `v3.36.1` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.35.1...v3.36.1))
- Upstream v3.36.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.36.0))
- Organization Mirror Destination equal to the organization's own name is kept instead of dropped (#416, #418). Under the single-org strategy the default destination is the configured organization, so typing the source organization's own name is a real override. The card now shows the default for the configured strategy, marks any stored destination as custom, and Reset to Default clears the override instead of saving the current value again. The Repositories page shows an organization's override as the default for its repositories. Reported by @Clear2437.
- Release assets are never duplicated on the destination (#417, #419). Gitea and Forgejo accept any number of attachments with the same name, and two overlapping mirror passes both uploaded. Release reconciliation now runs one pass at a time per destination repository, keeps a single copy of each asset and deletes surplus copies before uploading, fails closed when the destination cannot list a release's assets, and a sync no longer starts on a repository that another run is already mirroring or syncing. The next sync of an affected repository cleans up the duplicates for releases that still receive assets. Reported by @Clear2437.
- After updating, set organization destinations that did not stick again. If a reconcile ran while everything was in the default organization, individual repositories may carry their own pin; they show a custom badge on the Repositories page and the field needs to be cleared once.
- Releases that have dropped out of the newest-N asset window are not visited by a sync any more, so their duplicate assets stay until removed by hand.
- Upstream v3.36.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.36.1))
- Security
- smol-toml raised to 1.7.1 or later in both the app and the website (#422). smol-toml 1.7.0 and below can be made to hang on a malformed TOML document (GHSA-7w5x-hrqm-74c2). The app lockfile had 1.6.0 through astro, which Dependabot does not see; both now resolve to 1.8.0.
- Crash recovery no longer resumes a job that is still running (#423). A job older than two hours was treated as interrupted even while it checkpointed every two minutes, so recovery started a second pass over the same repositories alongside the original. Only a missing or stale checkpoint marks a job interrupted now. Every completed item is recorded in the checkpoint instead of one in every few, so a real resume skips exactly what was done, and concurrent progress writes no longer overwrite each other.
- The same upstream repository is no longer imported twice under two sources that point at the same host (#424). An organization pinned to a public-only github.com source next to a personal github.com token produced two rows for one repository, and both mirrored to the same destination in the same batch. Discovery and the import endpoints now identify a repository by host and full name whichever source lists it, and a scheduler pass runs one row per repository, logging any duplicate rows it skips.
- Existing duplicate rows are not deleted. The scheduler log names them ("is tracked more than once"); remove the one you do not want from the Repositories page.
## 3.35.1

- Update upstream from `v3.34.0` to `v3.35.1` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.34.0...v3.35.1))
- Upstream v3.35.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.35.0))
- Mirror public organizations without connecting an account.** With only a destination configured, the Add Organization dialog offers a Public only mode: pick GitHub, GitLab or Gitea/Forgejo, optionally point at a self-hosted instance, type the organization name, and its public repositories are imported anonymously. Behind it a tokenless source row is created for that provider and host and the organization is pinned to it, so per-source attribution, locks, scheduling and cleanup keep working exactly as they do for a connected account. Anonymous GitHub clients carry the same throttling and rate-limit backoff as authenticated ones. Adding a username and token to that row later turns it into a regular source without touching the organizations already pinned to it. Thanks to @TomRoyls. (#409)
- Mirroring, syncing, retrying, scheduling and crash recovery now require only the destination token. A source that has no account (a public-only one) no longer blocks the Sync button, the scheduler, or the recovery of an interrupted job. (#409, #411)
- Issue, pull request, label and milestone mirroring runs with whatever client the repository's own source provides, so public metadata mirrors for tokenless sources instead of failing with a configuration error on every sync. (#411)
- Import Data skips public-only sources instead of reporting them as failed, and says so when every connected source is public only. (#411)
- Re-adding an existing organization with `force` no longer moves its source pin unless the request names a source. Pins set from the organization card, and organizations left on every source, stay as they are. (#411)
- The Public only badge appears as soon as a public organization is added, without reloading the page. (#411)
- Organization cards keep their column width when only one or two are shown, instead of stretching across the page. (#410)
- No migration in this release. Tokenless sources reuse the existing nullable token column, and there are no new environment variables.
- Anonymous GitHub access is limited to 60 requests an hour per IP, shared by everyone using an instance, so a public-only setup mirrors more slowly than a connected one and metadata for large organizations can take several scheduler runs to catch up.
- Public-only sources mirror public repositories only: private repositories, starred lists and personal discovery need a token.
- Back up `data/gitea-mirror.db` before upgrading, as with every release.
- Upstream v3.35.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.35.1))
- Security
- Astro** to 7.2.8 or newer (7.3.2 resolved): remote code execution through AVIF image optimization (GHSA-26w7-cxv4-gfx2, critical), and an authorization bypass from a missing path segment boundary check when stripping the configured base (GHSA-376h-93r7-7g6f).
- @xmldom/xmldom** to 0.8.15: eight parser and serializer issues, CVE-2026-83605 through CVE-2026-83619. It reaches the image through the SAML dependencies of the SSO provider.
- sharp** to 0.35.4 (libheif), **svgo** to 4.1.0 (removeScripts sanitization) and **js-yaml** to 4.3.2 (merge key CPU use).
- Nothing to do on upgrade beyond pulling the new image. No migration, no configuration change.
- One image scan alert stays open on the repository: CVE-2026-85091 in zlib, which Debian has not fixed in any release. It sits in the gz* file writing API, which nothing in the image uses, and it is covered by the VEX statement under `.vex/`.
## 3.34.0

- Update upstream from `v3.33.0` to `v3.34.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.33.0...v3.34.0))
- Upstream v3.34.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.34.0))
- Pick a source per organization.** With more than one source connected, an organization can be pinned to the source it imports and mirrors from. The Add Organization dialog gains a Source picker that drives the wording, the URL placeholder and the role choices, each organization card gets an inline source editor with an Every source option, and the View on source link opens the right instance. A pinned organization scopes its repository counts, its mirror job and its deletion to that source. Unpinned organizations keep following every connected source's repositories of the same name, and a pin whose source was removed falls back to the same. Single-source setups see no change. Thanks to @TomRoyls. (#407)
- The bulk import only clears an organization's source pin when it created that pin itself in the same run and a second source lists the same organization. Pins set through the picker or the add dialog are kept. (#408)
- The organization mirror job filters its repository query by user, so on a multi-user instance another user's repositories with the same organization name are no longer picked up. (#407)
- Migration 0020 runs on first start.** It adds `organizations.source_id` and fills it in only for organizations whose repositories all come from one source; organizations spanning several sources, and those without repositories, stay unpinned.
- `POST /api/sync/organization` accepts an optional `sourceId`, and `PATCH /api/organizations/:id` sets it or clears it with `null`. See docs/API.md.
- Back up `data/gitea-mirror.db` before upgrading, as with every release.
## 3.33.0

- Update upstream from `v3.32.1` to `v3.33.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.32.1...v3.33.0))
- Upstream v3.33.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.33.0))
- Several sources per account.** The Configuration page now has a Sources card instead of the single GitHub connection card. Connect GitHub, GitHub Enterprise, GitLab and Gitea/Forgejo side by side, each with its own instance URL, username and token. Every repository remembers the source it was imported from, and discovery, import, scheduling, organization mirroring, retry, recovery, push targets, cleanup and reconcile use that source's credentials. A source with imported repositories is locked the same way the destination is: changing its host or removing it asks for confirmation, and removing it leaves its repositories in place; adding the same host again picks them back up. The same repository name can exist on two sources, for example github.com and a GitHub Enterprise instance. Thanks to @TomRoyls. (#404)
- Skip forks per organization.** The organization Mirror options dialog gained a Skip forks row with the usual Inherit, On and Off choices. An organization can opt out of importing and mirroring forks without touching the global switch, or keep its forks while the global switch is on. The pin is honored by the bulk organization mirror, the add-organization route, bulk import and the scheduler. Adding an organization now also respects the global Skip forks switch, which it ignored before. Thanks to @TomRoyls. (#405)
- Organizations page follows the configured source.** With a GitLab or Gitea/Forgejo source the page and the add dialog use that source's wording, icon and instance URL: groups instead of organizations on GitLab, links that open the organization on your own instance, and no billing manager role outside GitHub. Adding a nested GitLab group name is refused with a hint to add the top level group, since projects flatten onto it. Thanks to @TomRoyls. (#403)
- The GitHub only switches on the mirror settings card (issues, pull requests, releases, labels, milestones, star lists) stay available while any connected source is GitHub, not only when the oldest one is. (#406)
- The add organization dialog shows the configured instance in its URL placeholder, uses the right noun and article in its hints, and reads underscores and dots in names pasted from GitLab or Gitea URLs, including the GitLab `/groups/` form. (#406)
- The Configuration page header no longer names GitHub and Gitea specifically. (#406)
- Security
- The token settings link in the Sources card is built from the validated scheme, host and path of the instance URL rather than from the typed text, so a pasted `javascript:` URL can never become the link target (CodeQL alert on the merged multi-source code). (#406)
- CVE-2026-85091, a heap overflow in zlib's `gz_vacate()`, is reported against the Debian trixie base image with no fix available in any Debian release. It sits in the gz* file writing API, which nothing in the image uses: git links only the deflate and inflate stream functions, git-lfs is a Go binary, and Bun's zlib bindings are stream only. A VEX statement under `.vex/` marks it not affected with that reasoning, the same mechanism as the util-linux exceptions from 3.32.1. (#406)
- Migration 0019 runs on first start.** It creates the `sources` table, seeds one source from your existing connection, adds `repositories.source_id` and fills it in by provider and host, and widens the per-user unique indexes on repositories to include the source. Single-source setups carry over unchanged, and environment variable configuration keeps working: the first source row follows `SOURCE_PROVIDER`, `SOURCE_URL`, `GITHUB_USERNAME` and `GITHUB_TOKEN` as before.
- The legacy connection fields in the config keep mirroring the oldest source, so scripts that read them still work. Two things are still on the list: a toggle for pausing a source without removing it, and the scheduler's token check, which still reads that legacy field.
- Back up `data/gitea-mirror.db` before upgrading, as with every release.
## 3.32.1

- Update upstream from `v3.32.0` to `v3.32.1` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.32.0...v3.32.1))
- Upstream v3.32.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.32.1))
- Image hardening and cleared scan alerts.** Docker Scout flagged three high severity util-linux CVEs (CVE-2026-78408, CVE-2026-78409, CVE-2026-78410) in the Debian trixie base image. Debian rates them minor and ships no fix for trixie, and none of them can be reached from this image: it runs as an unprivileged user, never runs `nsenter`, and the two `mount(8)` issues need a setuid mount binary plus a user-mountable fstab entry. The runner stage now strips the setuid and setgid bit from every binary, and an OpenVEX document under `.vex/` marks the three CVEs as not affected with that reasoning. The build workflow's Scout steps read it, and it is copied into the image so `docker scout cves` on the published image reports the same. See [`.vex/README.md`](https://github.com/RayLabsHQ/gitea-mirror/blob/main/.vex/README.md). (#402)
- git-lfs rebuilt with golang.org/x/crypto 0.56.0.** The bundled git-lfs binary carried x/crypto 0.55.0, which is affected by CVE-2026-56855 and CVE-2026-78662 (a malicious SSH peer can deadlock the connection). The build stage used `go get @latest` and a cached layer had kept the old resolution; the versions are now pinned (x/crypto 0.56.0, x/net 0.58.0) so a rebuild always ships what the Dockerfile says. x/crypto 0.56.0 needs Go 1.26 or newer, so git-lfs is now built with Go 1.27.1. (#402)
## 3.32.0

- Update upstream from `v3.31.0` to `v3.32.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.31.0...v3.32.0))
- Upstream v3.32.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.32.0))
- Move mirrors to another owner from the app.** Changing a repository's destination now offers to transfer its mirror on Gitea or Forgejo as well, with its history, issues and mirror settings. Changing an organization's destination does the same for all of its mirrored repositories, after a confirmation that lists what moves and what is left alone. The target organization is created if needed, a name held by another repository refuses the move, and a mirror of the same source that already sits under the target is recorded instead of duplicated. When the token cannot create repositories under the new owner, Gitea asks its owners to accept the transfer; the mirror keeps syncing where it is and sync follows it once accepted. Nothing is deleted on either side. Also available as `POST /api/repositories/{id}/move-mirror` and `POST /api/organizations/{id}/move-mirrors`, see [API.md](https://github.com/RayLabsHQ/gitea-mirror/blob/main/docs/API.md). (#401, closes #400)
- Sync follows mirrors moved in Gitea.** When a mirror is no longer where the app recorded it, sync searches the destination for a mirror of the same source before failing, and Retry reuses it instead of creating a second copy. Reconcile lists such mirrors under "Moved on the destination" and can record their new location. (#401)
- The inline destination editor shows an "at owner" badge when a repository's label names one owner while its mirror sits under another, and says what a label-only change does. Its check button now works with the mouse. (#401)
## 3.31.0

- Update upstream from `v3.29.0` to `v3.31.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.29.0...v3.31.0))
- Upstream v3.29.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.29.1))
- A running mirror job could be picked up by recovery while it was still running.** A new job had no checkpoint until its first repository finished, and the interrupted-job check treated any missing checkpoint as a crash without looking at how recently the job started. Because that check runs on every request, keeping the live view open was enough for recovery to grab a job within seconds and mirror the same repositories a second time. Jobs now start with a checkpoint, refresh it every two minutes while a long repository is in flight, and a job without one only counts as interrupted once it is more than ten minutes old.
- Recovery could overlap itself.** A request waited at most 15 seconds for recovery and then released its lock while recovery was still running, so later requests started new attempts and logged "Recovery already in progress, skipping" followed by "Middleware recovery completed with some issues". The lock is now held until the recovery run finishes, and the wait timer no longer leaves a stray rejection behind.
- Upstream v3.30.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.30.0))
- Mirror from GitLab, Gitea and Forgejo.** The connection card has a Source dropdown: GitHub, GitLab (beta) or Gitea / Forgejo, which also covers Codeberg. Code, branches, tags, wiki, LFS, scheduled sync, auto import, cleanup and add by URL work for every source. Issues, pull requests, labels, milestones and releases stay GitHub only for now, and the switches say so. Repositories remember which host they came from, and both mirror paths refuse a repository from a different host, so a token is never sent to the wrong server. Configure with `SOURCE_PROVIDER` and `SOURCE_URL`, see [SOURCE_PROVIDERS.md](https://github.com/RayLabsHQ/gitea-mirror/blob/main/docs/SOURCE_PROVIDERS.md). (#376, #371)
- Forgejo as a named destination, and locked hosts.** The destination card has a Destination dropdown with Gitea and Forgejo, also settable with `DESTINATION_PROVIDER`. Once repositories are imported the source locks, once anything is mirrored the destination locks, and changing either goes through a confirmation that spells out what happens to existing repositories. Environment values that disagree with a locked host are ignored on boot with a warning. (#376)
- API keys.** Create keys under Configuration, Authentication, API Keys, and send them in the `x-api-key` header to use every existing endpoint from CI, workflow tools or scripts: list repositories, add one by owner and name, start a mirror. Keys are hashed at rest, can expire, can be revoked, and cannot create or revoke other keys. See [API.md](https://github.com/RayLabsHQ/gitea-mirror/blob/main/docs/API.md). (#380, closes #314)
- Release asset limit.** A new "Assets for latest" setting next to the release limit uploads assets only for the newest N releases; older releases keep their notes and tag. Zero means notes only. It can be set globally, per organization and per repository, and never deletes assets already uploaded. `RELEASE_ASSET_LIMIT` for environment configs. (#379, closes #311)
- Better Auth 1.7.2.** Accounts now carry the issuer that 1.7 looks up on sign in; the migration backfills it for existing password and SSO accounts, so nobody is locked out. Databases that ran the reverted 1.7 release candidate build from the `main` image in August are repaired on boot. One visible change: a sign-up request that carries a `username` field is now rejected with 400. The web UI never sends one. (#378)
- The README has a troubleshooting entry for `mirror repository is read-only`: a pull mirror is read-only by design, commits go to the source and arrive on the next sync. (#59)
- Upstream v3.31.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.31.0))
- Mirror to GitHub and GitLab (beta).** The Destination dropdown now offers GitHub and GitLab next to Gitea and Forgejo, including GitHub Enterprise Server and self-hosted GitLab through the instance URL. Neither host has a pull mirror API, so the app keeps a bare clone of each source repository under the data directory and pushes its branches and tags there with force and prune. The target always matches the source and is overwritten on every sync. Repositories are created under your account, an organization or a group as the mirror strategy decides, cleanup archives or deletes them through the host's API, and scheduled sync, retry and recovery all go through the same path. Issues, pull requests, releases, wiki and LFS objects are not pushed yet, and the switches say so. Configure with `DESTINATION_PROVIDER=github` or `gitlab`, plus `MIRROR_CLONE_DIR` and `PUSH_CONCURRENCY` if you need them. See [PUSH_TARGETS.md](https://github.com/RayLabsHQ/gitea-mirror/blob/main/docs/PUSH_TARGETS.md). (#384, closes #377)
- Reconcile the destination with the database.** A "Reconcile with destination" button on the Repository Cleanup card compares what is on Gitea with what the app knows about. Mirrors it did not create rows for can be adopted, and rows whose mirror has gone missing can be reset so the next run recreates them. Only mirrors whose original URL points at your configured source count as this app's; native repositories and mirrors of other hosts are listed but never touched, and nothing is deleted on either side. Also available as `POST /api/cleanup/reconcile`. (#382, closes #284)
- Helm chart on ghcr.io.** The chart is published as an OCI package with every release, and its version now equals the application version, so a default install runs the release it shipped with instead of the old pinned 3.24.0. Install or upgrade with `helm upgrade --install gitea-mirror oci://ghcr.io/raylabshq/charts/gitea-mirror`. Installing from a clone still works. (#383)
- GitHub to Gitea is the supported path; everything else is beta.** The GitLab and Gitea / Forgejo sources and the Forgejo, GitHub and GitLab destinations show a beta pill in the settings, and the docs say the same. All twelve source and destination pairs were exercised against real hosts before this release. (#386)
- Destination recorded on pull mirrors too.** The Gitea and Forgejo mirror path now stores which host a repository was mirrored to, as the push engine does. Before this, a Forgejo mirror was recorded as Gitea with no host, showed the wrong icon and escaped the guard that stops a row being mirrored to a different host after a destination switch. Reconcile no longer counts rows mirrored to a previous destination as missing; it reports them separately. (#386)
- First push into a freshly created repository is retried.** GitLab, and sometimes GitHub, answer "not found" for a second or two after creating a repository. The engine now retries that first push a few times instead of failing the job. (#386)
- Image security updates.** The runner stage of the image is no longer served from the build cache, so Debian security updates land on every build. git-lfs is built with Go 1.25.14, the TypeScript native binary is no longer shipped in the production image, and browserslist, fast-uri, js-yaml and sharp are pinned to patched versions. All Docker Scout and Dependabot alerts are cleared. (#381)
- The two `overrides` blocks that had crept into `package.json` are merged into one, so every dependency pin is honoured on the next install. (#385)
## 3.29.0

- Update upstream from `v3.28.0` to `v3.29.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.28.0...v3.29.0))
- Upstream v3.28.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.28.1))
- Settings card labels no longer wrap onto a second line.** The Database Maintenance footer read "Last cleanup" and "Next cleanup", which wrapped next to a full timestamp. The card is already titled Database Maintenance, so these are now "Last run" and "Next run". The Smart backup tile had the same problem with "Snapshot only on history rewrites" and now reads "Snapshot only on rewrites", since a force-push is the only history rewrite the sync sees.
- Upstream v3.28.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.28.2))
- The Identity Providers card now matches Sign-in Methods.** It was built on a different card primitive than the panel beside it, so the two headers were different heights and their dividers did not line up. It now uses the same markup: icon, title, divider, body, footer.
- The header description was removed. It wrapped onto a second line and ran into the Add provider button.
- Add provider moved into the header row, and the extra margin on its icon is gone. The button supplies its own icon spacing, so the margin was stacking on top of it and pushing the label off-centre.
- Provider details are easier to scan.** Issuer, Client ID, Scopes and Organization were all one muted weight with no hierarchy, and the longest label overflowed its column so its value broke the alignment. Labels now carry weight and sit in a fixed column, so every value lines up.
- Upstream v3.29.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.29.0))
- The activity log rows were rebuilt.** A row used to spend three stacked lines on a status, a repository name and a Show Details button, leaving most of its width empty. It now follows the dashboard's Recent Activity shape and uses the width for the repository or organization and the message, with the whole row toggling the details pane. Rows went from about 170px to 69px, so ten fit where six did.
- Activity stats sit above the log** and report the current state of each repository or organization rather than counting events, so a repo that failed and then synced counts once, as synced. Each one filters the log to that status.
- Both add dialogs accept a GitHub URL.** Adding something you were looking at on GitHub meant reading the URL and retyping the owner and name separately. Paste it instead and the fields fill in. Handles browser URLs, clone URLs, SSH remotes, the `owner/repo` shorthand and deep links into a repo, and rejects reserved paths like `/settings` so they cannot be read as an account name.
- Every page had two scrollbars.** The shell could grow past the viewport while the content area sized itself against a guess at the header's height, so the body scrolled behind the content area's own scroll. There is now one scroll region per page.
- Tablets in portrait got the desktop toolbar.** All three list pages switched layouts at 640px, so a tablet got the full row of six controls with the search box squeezed down to its icon. The handover moved to 1024px, and the compact layout already carries every filter in its drawer.
- Lists now fill the window.** They sized themselves with hard-coded pixel offsets that went stale whenever a toolbar changed height. The repository table shows 13 rows on an 800px window and 23 on a 1400px one, where it used to stop at the same count either way.
- The repositories filter bar was reworked.** The status, mirror options and sort dropdowns moved down to the row carrying the count, so the search box keeps its width, and the owner and organization pickers now match the dropdowns beside them.
- An unfiltered repository list no longer claims to be filtered.** The check treated an unset filter as a set one, so a clean view showed "Showing 697 of 697 repositories" with a Clear filters button and a "Filters applied" footer.
- The dashboard's Repositories and Recent Activity cards are the same height** whatever their lists contain.
- Two virtualizer bugs in the activity log.** Row measurements were dropped because the index attribute they are read from was never set, so rows only ever used their estimated height; and expanding a row discarded every measurement instead of re-measuring the row that changed.
## 3.28.0

- Update upstream from `v3.27.2` to `v3.28.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.27.2...v3.28.0))
- Upstream v3.28.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.28.0))
- Release limit can now be set per repository and per organization** (#370, requested in #361 by @MMMMMoris). The global "latest N releases" setting (default 10) can be overridden from Mirror Options, with the same precedence as the other per-object options: repository, then organization, then your global config. Leave the field empty to inherit. Only the newest N releases and their assets are kept in Gitea and older ones are pruned on the next sync, so this is the lever for repos with a long release history you do not want on disk.
- Repository description and topics are kept in sync with GitHub** (#370, reported in #361). The description was only sent when a mirror was first created, and only from gitea-mirror's own copy of it, so repositories imported before v3.13.0 or whose GitHub description changed later never got one. Both are now reconciled on every sync, read straight from GitHub, and existing mirrors pick it up on their next sync without re-mirroring. Unchanged values are not rewritten, and the check uses conditional requests so it does not eat into the GitHub rate limit.
- Behavior change**: a description edited by hand in Gitea is replaced by the GitHub one on the next sync, the same way topics already behave.
- Mobile repository cards use the full width** (#370). Name, Custom badge and menu share one aligned row, secondary badges sit under the name, and status and last sync time are on the right. Also fixes the name row sitting at a different height depending on whether the Custom badge was present.
## 3.27.2

- Update upstream from `v3.27.0` to `v3.27.2` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.27.0...v3.27.2))
- Upstream v3.27.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.27.1))
- Mirror Options is now reachable on mobile** (#365, reported by @MMMMMoris in #361). The per-repository mirror options added in v3.27.0 could only be opened from the desktop table. Mobile repository cards now have a three-dot menu with the same dialog, and show the Custom badge when a repository overrides the defaults. The Organizations page had the reverse gap, with the menu item present on mobile but missing from the desktop dropdown, which is also fixed.
- Upstream v3.27.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.27.2))
- SSO sign-in with internal identity providers works again** (#366). Since v3.21.0, the auth library's SSRF hardening rejected SSO sign-ins whose IdP hostname resolves to a private address (common homelab split-DNS setups) unless the origin was manually added to `BETTER_AUTH_TRUSTED_ORIGINS`. Registered providers' issuer and endpoint origins are now trusted automatically. Because sessions last 30 days, this breakage could surface weeks after updating, whenever you next had to sign in.
- SSO sign-in errors are now shown on the login page** instead of the button silently flipping back from "Redirecting..." with nothing in the logs.
- `CLEANUP_DELETE_FROM_GITEA` is now honored** (#366). It was documented as gating Gitea-side deletion but was never read, so orphaned-repo cleanup always archived or deleted repos on the Gitea/Forgejo side. With the flag `false` (the default), cleanup now only updates gitea-mirror's own database and leaves your Gitea/Forgejo copies untouched.
- Behavior change**: if you relied on the old unconditional Gitea-side archive/delete, set `CLEANUP_DELETE_FROM_GITEA=true` to keep it.
## 3.27.0

- Update upstream from `v3.26.2` to `v3.27.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.26.2...v3.27.0))
- Upstream v3.27.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.27.0))
- Mirror options can now be set per repository and per organization** (#362, requested in #361 by @MMMMMoris). Options that were global only, Git LFS, issues, pull requests, releases, wiki, labels and milestones, can now be overridden on individual repos and orgs.
- Options that can't take effect are now disabled and explain why**, instead of silently doing nothing. Starred repos with "starred code only" turned on show their metadata options greyed out with the reason, and the labels option explains that issues mirroring already syncs labels.
- Repository and organization updates no longer wipe the destination override.** Both endpoints previously rewrote that field on every request, so an update touching anything else would clear it. They now only change the fields you actually send.
- Scheduled syncs now honor mirror settings.** The sync path read its own copy of the options, so changes applied on the first mirror and were ignored on every sync after that.
## 3.26.2

- Update upstream from `v3.26.0` to `v3.26.2` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.26.0...v3.26.2))
- Upstream v3.26.1 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.26.1))
- Long repository names no longer wrap in the repositories table.** Names and owner/repo paths that used to break onto two lines now stay on a single line, truncated with an ellipsis. Hovering over the text scrolls it sideways so you can read the full name, and it slides back when you move the mouse away.
- Upstream v3.26.2 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.26.2))
- Smoother hover scrolling for long repository names.** The marquee added in v3.26.1 was choppy because it animated a layout property. It now uses a GPU-composited transform, so the scroll is smooth. The hover target is also bigger: hovering anywhere over the repository cell scrolls both the name and the owner/repo path together.
## 3.26.0-1

- Rebuild images after codenotary/`app_config` migration so CI publishes updated manifests

## 3.26.0

- Update upstream from `v3.25.0` to `v3.26.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.25.0...v3.26.0))
- Upstream v3.26.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.26.0))
- GitHub API calls now reuse ETags across syncs** (#356, thanks @joshfree). Every GET replays the previously seen `ETag` as `If-None-Match`, so when nothing changed GitHub answers `304 Not Modified` and the cached body is used instead of a full download. Authorized 304s do not count against the token's primary rate limit, so large mirror sets and short sync intervals are much less likely to hit throttling. The cache is in-memory and per-user, keyed by the fully expanded request URL, bounded by both entry count and a 64MB byte budget, and clients created with only a token get a hashed token scope so users never share cache entries. No configuration needed and no schema changes; sync results are identical.
## 3.25.0-1

- Remove deprecated `codenotary` field from config and build metadata
- Replace legacy `addon_config` map type with `app_config`

## 3.25.0

- Update upstream from `v3.22.0` to `v3.25.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.22.0...v3.25.0))
- Upstream v3.23.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.23.0))
- Generic webhook notification provider** (#352). Webhook joins ntfy, Apprise and Gotify as a supported notification channel. Point it at any URL and Gitea Mirror sends a JSON POST with title, message, type and timestamp whenever a mirror job finishes or fails. Set an optional signing secret and every request also carries an X-Webhook-Signature header (HMAC-SHA256 of the body, `sha256=`) so your receiver can verify it came from your instance. The secret is encrypted at rest like the other provider tokens. Configurable from Settings → Notifications, no database migration needed. Works with n8n, Home Assistant, or anything else that accepts a plain webhook. Thanks @jostrasser for the suggestion.
- Upstream v3.24.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.24.0))
- Full UI redesign of the dashboard and configuration screens** (#353). A new design language across the app: cards with icon headers and status footers, header-level enable switches, toggle switches everywhere checkboxes used to be, selection tiles with icon chips for organization strategy, destructive update protection and orphaned repo handling, segmented controls, one-line option descriptions with details behind info tooltips, and an indigo accent for active states. The Connections tab is restructured with equal-height connection cards, a token creation guide, and every mirror option surfaced including starred content and org limiting. The time format menu now shows your locale and live format examples with a live clock in the header, and the theme switcher moved to the sidebar as a compact icon control. All settings behavior, autosave and APIs are unchanged, and light mode is fully supported.
- The Automation schedule no longer displays a stored legacy "UTC" timezone as if you chose it; it falls back to your browser timezone.
- The "system" theme preference now persists across reloads and follows OS changes live.
- The configuration tab bar wraps onto two rows on narrow screens instead of overflowing.
- Upstream v3.25.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.25.0))
- Documentation moved to the website** (#354). Full docs now live at [gitea-mirror.raylabs.io/docs](https://gitea-mirror.raylabs.io/docs/) with sidebar navigation, per-page contents, mobile support and dark mode. Ten pages written fresh from the current code, including first-time coverage of notifications (all four providers with webhook signature verification), header authentication, force-push protection, and Helm and Nix deployment. The in-app docs pages are retired: old bookmarks redirect to the website, and the markdown files under `docs/` remain as the versioned offline reference. This also corrects every inaccuracy found in the docs audit, including the wrong container image name and the outdated `JWT_SECRET` guidance (use `BETTER_AUTH_SECRET`).
- `DATABASE_URL` now actually works.** The variable was documented but the SQLite path was hardcoded to `data/gitea-mirror.db`. It now accepts `sqlite://`, `file:`, or a plain path, so you can relocate the database without symlinks. Defaults are unchanged.
- The Helm chart's `appVersion` was 17 releases behind, which silently pinned old images when `image.tag` was left empty. Bumped to 3.24.0 in the chart, and the deployment docs recommend setting `image.tag` explicitly.
- `docs/NOTIFICATIONS.md` no longer claims the "new repo discovered" notification works; it is designed but not yet implemented.
## 3.22.0

- Update upstream from `v3.21.0` to `v3.22.0` ([compare](https://github.com/RayLabsHQ/gitea-mirror/compare/v3.21.0...v3.22.0))
- Upstream v3.22.0 ([notes](https://github.com/RayLabsHQ/gitea-mirror/releases/tag/v3.22.0))
- Gotify notification provider** (#337). Gotify joins ntfy and Apprise as a supported notification channel. Point it at your Gotify server URL, paste an application token (encrypted at rest like the other providers), and pick a default priority — errors are always sent at priority 8 so failures cut through. Configurable from Settings → Notifications, no database migration needed. Thanks @yunyuyuan for the contribution.
- Nix flake build repaired** (#350). `bun.nix` (the Nix translation of `bun.lock` used by the flake build) had drifted since the dependency updates in v3.21.0: 254 packages were missing and 195 entries were stale, so `nix build` was broken and Nix installs weren't getting the security updates. The file is regenerated and now matches `bun.lock` exactly, entry for entry. Thanks @Cyberboss for catching it and for the fix.
- The Nix workflow now **fails when `bun.nix` is out of date** instead of silently regenerating it on the fly, so this class of drift can't land on `main` again. If you bump dependencies, run `nix run github:nix-community/bun2nix -- -o bun.nix` (requires Nix) and commit the result.

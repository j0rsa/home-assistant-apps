# Changelog

## 3.25

- Update upstream from `3.24` to `3.25` ([compare](https://github.com/home-assistant/docker-base/compare/v3.24...v3.25))
## 1.20.29

- Update upstream from `1.20.28` to `1.20.29` ([compare](https://github.com/9001/copyparty/compare/v1.20.28...v1.20.29))
- alpine 3.25 ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.29))
- #1721 vc-exit now returns 112
- #1718 markdown-editor crash
- docker: alpine 3.25
- audioplayer: assume ogx is opus (thx firefox)
- I've very little time for copyparty at the moment, definitely until 2027-03, maybe longer. Fixing vulnerabilities and severe bugs in a timely manner is still target, but right now not much else
- Никита, your email server is rejecting all replies as spam. You sent the report to the wrong project; copyparty is posix-correct and the fault (if any) must obviously be fixed in the other programs you mentioned, as it is exactly their job to handle this. Cannot be mitigated by programs like copyparty, as that would give incorrect output
## 1.20.28

- Update upstream from `1.20.27` to `1.20.28` ([compare](https://github.com/9001/copyparty/compare/v1.20.27...v1.20.28))
- SECURITY: dk 2nd season ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.28))
- GHSA-6442-xff5-p6c9 dirkeys (the `dk` volflag)
- workaround https://code.ffmpeg.org/FFmpeg/FFmpeg/issues/26292
- already obvious, but here's the confirmation: I'm not able to spend time on copyparty at the moment, definitely until 2027-03, maybe longer. Fixing vulnerabilities and severe bugs in a timely manner is still target, but right now not much else
- couldntve made a better dogwhistle if i tried
## 1.20.27

- Update upstream from `1.20.26` to `1.20.27` ([compare](https://github.com/9001/copyparty/compare/v1.20.26...v1.20.27))
- SECURITY: dk, sftp, csrf ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.27))
- ⚠️ ATTN: this release fixes security issues:
- GHSA-8gpx-8h68-6wgh -- [dirkeys](https://github.com/9001/copyparty/#dirkeys) allowed downloading from subfolders
- GHSA-677g-3f98-vr4p -- SFTP: users with read-access could truncate files
- GHSA-j7p7-25xm-9pv6 -- csrf; not a concern in default/reasonable deployments
- GHSA-q5w8-q9m6-8xw5 -- xss; ideally also of minimal concern
- None of these issues were exploitable by default; they all required certain features to be enabled or changed
- #1698 logout failing in hybrid idp deployments
- #1679 login failing in some reverseproxy setups
- docker: build pillow from source to get v13 since v13 fixes vulns but cannot be backported to current alpine stable because it also has breaking changes which doesnt affect copyparty
- can now [bind/listen](https://copyparty.eu/cli/#bind-help-page) on:
- subnets such as `-i 192.168.0.0/16`
- nic-names such as `-i eth0,wlan0`
- ipv6 linklocal such as `-i fe80::deca%wlan0`
- when binding to subnets or nic-name, beware that new IPs are NOT detected at runtime, so ensure all IPs are NIC-assigned before startup
- textfile editor can be used even when [nohtml](https://copyparty.eu/cli/#g-no-html) enabled
- [--bauth-q](https://copyparty.eu/cli/#g-bauth-q) to configure the basic-auth realm
- [--sftp-ipa](https://copyparty.eu/cli/#g-sftp-ipa) to restrict sftp to certain client IPs
- please do not rely on this for security; ssh has pubkey-auth for a reason
- [--scots](https://copyparty.eu/cli/#g-scots)
- already obvious, but here's the confirmation: I'm not able to spend time on copyparty at the moment, definitely until 2027-03, maybe longer. Fixing vulnerabilities and severe bugs in a timely manner is still target, but right now not much else
## 1.20.26

- Update upstream from `1.20.25` to `1.20.26` ([compare](https://github.com/9001/copyparty/compare/v1.20.25...v1.20.26))
- one 20 26 ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.26))
- [v1.20.25 (2026-10-06)](https://github.com/9001/copyparty/releases/tag/v1.20.25) improved shadowing on Windows/MacOS
- [v1.20.19 (2026-07-27)](https://github.com/9001/copyparty/releases/tag/v1.20.19) fixed an FTP-server vuln (upload outside defined volumes)
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) introduced csp nonces, possibly breaking some javascript-based plugins
- xvol/xdev now usually doesn't list symlinks that can't be followed
- generating jxl thumbnails of raw photos would fail in most environments
- fix some false-positive warnings regarding dangerous shadowing on casefolding filesystems
- GHSA-hg99-jqfp-rf76 another xvol/xdev joke, not a cause for concern in any realistic scenario
- also see the new warning in the [xvol readme section](https://github.com/9001/copyparty#filesystem-guards)
- btrfs: would only nocow same-fs histfolders
- openjpeg (jpeg2000 support in pillow) was removed from all docker images
- because openjpeg is unmaintained and there's some minor unfixed vulns
- no practical consequences since ffmpeg will handle thumbnailing of those
- for the first time in 4 years, the music folder on the demo-server has a new album! [Sunnexo - Netpunk](https://a.ocv.me/pub/demo/music/Sunnexo%20-%20Netpunk/#af-90014daf,sorthref)
- it is really good, you should [buy it](https://sunnexo.bandcamp.com/album/netpunk)
- and if you ever get the chance to see Sunnexo live DO IT
- faelnor made a [draw.io plugin](https://codeberg.org/anodal/copyparty-drawio) // [demo vid](https://a.ocv.me/pub/g/2026/10/cpp-drawio.mp4)
## 1.20.25

- Update upstream from `1.20.24` to `1.20.25` ([compare](https://github.com/9001/copyparty/compare/v1.20.24...v1.20.25))
## 1.20.24

- Update upstream from `1.20.23` to `1.20.24` ([compare](https://github.com/9001/copyparty/compare/v1.20.23...v1.20.24))
- redup ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.24))
- [v1.20.19 (2026-07-27)](https://github.com/9001/copyparty/releases/tag/v1.20.19) fixed an FTP-server vuln (upload outside defined volumes)
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) fixed a vuln when a volume has both filekeys and dirkeys enabled
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) introduced csp nonces, possibly breaking some javascript-based plugins
- new option [--redup](https://copyparty.eu/cli/#g-redup) (global or volflag) to convert local files between various dedup approaches
- turn full copies into reflinks/symlinks/hardlinks or convert between those
- run it with `--redup-dry` (dryrun) to check for unexpected consequences
- WARNING: maybe take a snapshot of your filesystem before enabling this; brand new code with little testing, read [--help-redup](https://copyparty.eu/cli/#redup-help-page) and use with care
- the feature is currently being stress-tested; results on tuesday
- #1643 textfile-viewer can detect filetype from shebang (thx @botahamec!)
- when dedup with [reflink](https://copyparty.eu/cli/#g-reflink) is enabled, then also dedup between volumes when possible (since reflink makes that safe)
- option [-i no](https://copyparty.eu/cli/#bind-help-page) to launch copyparty without the webserver, for indexing / testing / whatever
- if `--dedup` was enabled, then copying a file from one volume to another could dedup (create a symlink/hardlink/reflink) instead of a full copy
- mainly an issue for portable storage such as flashdrives, and the main reason why `--redup` was added
- the list of filenames given as input to xiu hooks did not have a trailing newline
- #1611 volflag `nosub` would still result in empty folders from up2k
- fix `PRTY_NO_IFADDR`
- iOS: further improved upload-speeds on buggy iOS versions
- looks like apple is working on fixing this bug; iOS v27 made https way more stable but http is still just as broken, so improved the workaround a bit more
- added [--help-dedup](https://copyparty.eu/cli/#dedup-help-page) and [--help-redup](https://copyparty.eu/cli/#redup-help-page)
- add a warning that the sourceforge project is not official and probably malware
- the [railgun roulette vip-mix](https://www.youtube.com/watch?v=mv9BmrzkiJc) has the same bpm as the [turn-signal on a honda jazz](https://a.ocv.me/pub/stuff/music/railgun-roulette-honda-remix.opus)
- on that note, [this fantasy-OPNA remake](https://www.youtube.com/watch?v=hv2hr8aPBMU) is too awesome to leave out
## 1.20.23

- Update upstream from `1.20.21` to `1.20.23` ([compare](https://github.com/9001/copyparty/compare/v1.20.21...v1.20.23))
- hello fedora ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.22))
- [v1.20.19 (2026-07-27)](https://github.com/9001/copyparty/releases/tag/v1.20.19) fixed an FTP-server vuln (upload outside defined volumes)
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) fixed a vuln when a volume has both filekeys and dirkeys enabled
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) introduced csp nonces, possibly breaking some javascript-based plugins
- iPhone: new bug in iOS breaks uploading; add workaround
- apple broke XHR/fetch in a recent iOS version by introducing some wtf race-conditions in response handling; under high network load, the browser simply forgets to tell js that there's a response, so we're basically flying blind
- this workaround makes iOS uploads 50x faster than before but still not perfect (impossible given the situation); will be stuttery until apple fixes iOS
- apple will probably fix it very soon given the severity of the bug, but at least one copyparty user is forever-stuck on iOS-18.x which will never be fixed by apple, so a workaround is justified
- #1617 new plugin to thumbnail office documents with collabora (thx @kamaeff!)
- new hook: [phonecam-sorter.py](https://github.com/9001/copyparty/blob/hovudstraum/bin/hooks/phonecam-sorter.py) to automate organizing of pics/vids synced from phone to nas
- dirkeys: allow non-recursive download-as-zip with just `dk`
- `--no-mime` / volflag `nomime` disables `?mime=` for specifying custom response mimetype
- btrfs-specific: nocow .hist to improve sqlite performance
- two low-severity vulns in different components, but surprisingly similar synopses:
- GHSA-mc69-pxc8-4xf4 dirkeys (volflag `dk`) did not prevent descending into subdirs if an attacker could guess the name of the subdir
- GHSA-3fhv-rhjw-7hrg sftp did not fully enforce volflags xvol/xdev; an attacker could read a file inside the symlink destination if they could guess the name inside
- not important enough to be listed in "recent important news", but will be detected by the (default-disabled) [version-checker](https://github.com/9001/copyparty/#version-checker)
- #1628 fix http206 range-request for last-n-bytes
- #1610 autogrid didn't count jxl images (thx @sylfn!)
- when running without `e2d`, a config-reload would block uploads
- really old chrome versions (before ver.62) was only able to upload over https
- #1632 connect-page: adjust rclone commands to support long passwords
- packaging: fix jank in source tarballs
- packaging: don't list licenses of unvendored modules
- #1631 systemd-examples: move config to `/etc/copyparty.conf`
- reduce binary-garbage in logs from scrapers/scanners
- sfx: prefer `~/.cache/` (set `PRTY_XD=/tmp` to override)
- sfx: mention https://copyparty.eu/sfx-wtf/ in the header
- reduce complaining in log about default/unsafe tls-certs when not relevant
- #887 copyparty has been packaged for Fedora 44! And EPEL-10 is on the way too... Thx @supakeen o/
- [verified at RevSpace NL](https://a.ocv.me/pub/g/2026/09/20260901_151949.jpg?cache)
- rcm once again ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.23))
- [v1.20.19 (2026-07-27)](https://github.com/9001/copyparty/releases/tag/v1.20.19) fixed an FTP-server vuln (upload outside defined volumes)
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) fixed a vuln when a volume has both filekeys and dirkeys enabled
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) introduced csp nonces, possibly breaking some javascript-based plugins
- the custom right-click-menu didn't like being enabled
- this release is a hotfix for that; see [v1.20.22](https://github.com/9001/copyparty/releases/tag/v1.20.22) for all the other new stuff
- #887 copyparty has been packaged for Fedora 44! And EPEL-10 is on the way too... Thx @supakeen o/
- [verified at RevSpace NL](https://a.ocv.me/pub/g/2026/09/20260901_151949.jpg?cache)
## 1.20.21

- Update upstream from `1.20.20` to `1.20.21` ([compare](https://github.com/9001/copyparty/compare/v1.20.20...v1.20.21))
- thumbex ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.21))
- [v1.20.19 (2026-07-27)](https://github.com/9001/copyparty/releases/tag/v1.20.19) fixed an FTP-server vuln (upload outside defined volumes)
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) fixed a vuln when a volume has both filekeys and dirkeys enabled
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) introduced csp nonces, possibly breaking some javascript-based plugins
- #1602 custom thumbnail extractors; [docs/example](https://github.com/9001/copyparty/tree/hovudstraum/bin/thumbs) (thx @kamaeff!)
- #1604 [u2c](https://github.com/9001/copyparty/tree/hovudstraum/bin#u2cpy): password can be provided in env-var `U2C_PW` (thx @shermanhlc!)
- wopi: option [--wopi-accs](https://copyparty.eu/cli/#g-wopi-accs) to limit who's able to use the feature
- also fixes wopi on servers where user does not have read/write-access to root volume
- also restricts the token to just that one file; good if the wopi-client is some cloud thing that shouldn't be trusted
- #1591 wopi: use persistent file-ID which is necessary for real-time collab (thx @kamaeff!)
- #1605 the lightbox can show svg images now
- up2k: client could waste a little bandwidth while recovering from a network glitch
- if `PRTY_CONFIG` is set to a config-file that is also autodetected, then explain the misconfiguration instead of crashing like before
- wopi: fix session-timeout hint to clients (thx @kamaeff!)
- js: fix chance of duplicate prologue on very first page visit
- js: fix panic on image dragdrop out of the browser window
- up2k: client now detects when server or reverseproxy is incorrectly configured with an impractically small request-body-size-limit, crashing the website with [an explanation](https://github.com/9001/copyparty/#u2sz) how to fix it
- also allows setting the chunksize all the way down to 1 megabyte when absolutely necessary (bad idea, slow)
- new option [--allow-svg-js](https://copyparty.eu/cli/#g-allow-svg-js) if you really want that
- shares: harden single-file shares some more
- just removing footguns (motivated by a bug-report that was a false-positive)
- copyparty.exe: upgrade to python 3.14.7 from 3.13.14
- larger and slightly faster (compensated for the size bloat by making the text-image-generator more shitty)
- the [thumbex example](https://github.com/9001/copyparty/blob/hovudstraum/bin/thumbs/randomcolor.py) is also a cool example how relevant the "pseudo" in PRNG can be; with `random.randrange` instead of `os.urandom`, [first run](https://a.ocv.me/pub/g/2026/08/Screenshot_2026-08-15_19-56-35.png?cache) followed by restarting copyparty and [another run](https://a.ocv.me/pub/g/2026/08/Screenshot_2026-08-15_19-56-38.png?cache)...heh
## 1.20.20-2

- Rebuild images after codenotary/`app_config` migration so CI publishes updated manifests

## 1.20.20-1

- Remove deprecated `codenotary` field from config and build metadata
- Replace legacy `addon_config` / `all_addon_configs` map types with `app_config` / `all_app_configs`
- Rename Copyparty URL paths to `/app-config` and `/app-configs` (container path `/app_configs`)

## 1.20.20

- Update upstream from `1.20.19` to `1.20.20` ([compare](https://github.com/9001/copyparty/compare/v1.20.19...v1.20.20))
- more wopi ([notes](https://github.com/9001/copyparty/releases/tag/v1.20.20))
- [v1.20.19 (2026-07-27)](https://github.com/9001/copyparty/releases/tag/v1.20.19) fixed an FTP-server vuln (upload outside defined volumes)
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) fixed a vuln when a volume has both filekeys and dirkeys enabled
- [v1.20.17 (2026-07-06)](https://github.com/9001/copyparty/releases/tag/v1.20.17) introduced csp nonces, possibly breaking some javascript-based plugins
- #1574 #1585 wopi: probably support onlyoffice as wopi-client (thx @kamaeff!)
- #1580 wopi: `--wopi-urls` to choose a different wopi-client url based on current domain (thx @kamaeff!)
- #634 #1033 #1390 correct size of volumes in directory listings (thx @vmattphillips!)
- #1577 thumbnails for krita `.kra` and openraster `.ora` images (thx @Wuerfel21!)
- hotkey F4 to reload/refresh the directory listing
- #1581 ctrl-a in search results
- show an explanation in the web-UI if javascript is broken due to misconfigured hosting-stack (the ["csp nonce"](https://github.com/9001/copyparty/#csp-nonce) stuff)
- improve upload performance when running behind a buggy or bufferbloating reverseproxy
- #1582 Nixos: fix version checker (thx @sylfn!)

## 1.20.19-1

- Add optional `readonly` account with read-only access to all volumes when `readonly_password` is set

## 1.20.18-1

- Expose `/backup` in Copyparty to match `backup:rw` in `config.yaml`
- Align README, docs, and startup logs with all mapped folders
- Remove `username` option; login is always `admin`

## 1.20.18

- Initial release of Copyparty file server
- Map and expose `/addon-config`, `/addon-configs`, `/homeassistant`, `/share`, `/media`, and `/ssl` (read-only)
- Options for admin account, anonymous access mode, indexing, and server name

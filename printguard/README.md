# PrintGuard

Local AI-powered 3D print failure detection for Home Assistant.

![Supports aarch64 Architecture][aarch64-shield]
![Supports amd64 Architecture][amd64-shield]

[PrintGuard](https://github.com/oliverbravery/PrintGuard) watches your printer's camera
and raises an alert when a print starts failing (spaghetti, detached parts, blobs). The
model runs locally on the CPU; nothing leaves your network.

This app runs the official, unmodified upstream PrintGuard image, pinned by version and
digest. It opens in the Home Assistant sidebar through Ingress, publishes its sensors and
a **Detection** switch through MQTT Discovery, and keeps its configuration in the app's
`/data` folder, which is included in backups.

- Works with any RTSP camera, including one already used by a Generic Camera
- Camera-only monitors: Home Assistant stays the only thing that controls the printer
- No published ports by default (PrintGuard has no login of its own)

See the **Documentation** tab (DOCS.md) for setup, recommended settings, example
automations for pausing a Bambu Lab printer, and security notes.

Upstream licences: PrintGuard `GPL-2.0-only`; Light/Standard model weights
`AGPL-3.0-only` with a self-hosting exception. Source:
<https://github.com/oliverbravery/PrintGuard>.

[aarch64-shield]: https://img.shields.io/badge/aarch64-yes-green.svg
[amd64-shield]: https://img.shields.io/badge/amd64-yes-green.svg

---

## ⭐ Support this app

All the apps in this repository are maintained by one person. I check every upstream
update for security and that it still works before it ships, so you get updates on time.
If this app is useful to you, a little support goes a long way:

- **Like this app?** [Give the repository a ⭐ on GitHub](https://github.com/j0rsa/home-assistant-apps). It takes a second and helps other Home Assistant users find it.
- **Like it a lot?** I would appreciate it if you could buy me a coffee. It would help keep the updates coming.

[![Buy Me A Coffee](https://buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/j0rsa)
[![Donate with PayPal](https://www.paypalobjects.com/en_US/DK/i/btn/btn_donateCC_LG.gif)](https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=H337RKJSC4YG4&source=url)

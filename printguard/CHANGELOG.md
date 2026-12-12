# Changelog

## 3.1.1

- Update upstream from `3.1.0` to `3.1.1` ([compare](https://github.com/oliverbravery/PrintGuard/compare/v3.1.0...v3.1.1))
- Upstream v3.1.1 ([notes](https://github.com/oliverbravery/PrintGuard/releases/tag/v3.1.1))
- The bundled MediaMTX is updated to 1.22.1, which fixes a crash with WebRTC cameras that send audio.
- Auto-detect waits for the first layer on Klipper, Bambu Lab and Ultimaker printers, and for a Creality's self-test to finish, so the empty bed isn't watched while they heat, home and level. The API, Home Assistant and plugins show those printers as `preparing`.
- Klipper toolchangers such as the Snapmaker U1 show and preheat the nozzle of the toolhead in use.
## 3.1.0

- Initial release, wrapping the official PrintGuard `3.1.0` CPU image ([notes](https://github.com/oliverbravery/PrintGuard/releases/tag/v3.1.0))
- Dashboard through Home Assistant Ingress; no published ports by default
- Options for `LOG_LEVEL`, `PRINTGUARD_ORIGINS`, `PRINTGUARD_PLUGINS` and `PRINTGUARD_CAMERAS`
- Persistent `/data` with cold backups; MQTT Discovery configured in the PrintGuard dashboard

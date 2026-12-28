# Changelog

## 3.2.0

- Update upstream from `3.1.1` to `3.2.0` ([compare](https://github.com/oliverbravery/PrintGuard/compare/v3.1.1...v3.2.0))
- Upstream v3.2.0 ([notes](https://github.com/oliverbravery/PrintGuard/releases/tag/v3.2.0))
- Second opinion lets you use a vision model to check for false alarms. If it dismisses an alert, your print carries on and you won't get a notification. You can still see the alert in History.
- You can ask Second opinion to suggest what went wrong without letting it dismiss alerts. You'll see the suspected cause in History, MQTT and notifications that waited for the check.
- Each monitor can wait 10 to 60 seconds for a check. If the model's unsure or the check fails or times out, PrintGuard goes ahead as usual. Fault warnings never wait.
- For supported prints started from the library, a plugin can compare the camera picture with the current layer. Choose a layer plugin and a verifier in Configure.
- You can include a labelled build plate photo in a review. Take one after removing the print, pick one from the recording or turn on automatic suggestions under Storage in Settings.
- Under Detection in Settings you can compare Standard, Light and Legacy with Obico 2023 and 2025 on the same prints. Switch between lines and bars or look at one defect type at a time.
- I made Standard the default on new installs. I replayed 268 prints and it caught 26 of 47 failures, up from 18 with the previous version. It flagged 7 of 221 good prints, down from 25.
- Standard can now alert when the latest frame and one of the previous two reach your threshold. It checks the whole view before acting.
- Upgrades keep your threshold and consecutive count. If you're on 3.x, you keep your model too. Upgrading from 2.x switches you to Standard.
- In What's new you can compare the new Standard with Standard 3.1 and Light, then switch models. On the next page you can apply my recommended threshold of 0.85 and Two out of three to all monitors. To change just one, open Tune.
- I rewrote the setup guide and plugin instructions. Review now lists the pictures and print details you'll share when you click Send.
- I limited the number of storage requests the training inbox can make over 32 days. If it reaches the limit, your hub keeps the frames and tries again after midnight UTC.
- If you change the detection model and runtime in quick succession, PrintGuard now runs the model shown in Settings.
- Editing a printer's connection resets its defect count. The dashboard warns you if changing a camera or printer switches off a monitor's verifier.
- A frame from a previous print can no longer stop the next one, even if the print changes while PrintGuard is capturing or checking the picture.
- Starting another print clears pending pauses and cancellations. PrintGuard recognises a reprint of the same file when the layer number goes backwards and progress drops or reads zero.
- Switching off detection or choosing Alert only stops retries. If the printer rejected a command, the notification tells you which one failed.
- If a printer refuses to cancel and the camera then drops out, PrintGuard still tries to pause the print if you've enabled that option.
- Once a printer accepts a pause or cancellation, other monitors watching the same print won't send the command again.
- PrintGuard skips a file upload if you remove the printer, change its connection, delete the file or assign it to another printer before the upload starts.
- Security
- I updated parse5 to 8.1.1 to fix a crash when the plugin linter reads malformed HTML.
- I updated Vite in the dashboard and feedback worker and patched semver in the feedback worker.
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

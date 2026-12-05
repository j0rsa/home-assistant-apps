# PrintGuard

[PrintGuard](https://github.com/oliverbravery/PrintGuard) watches your 3D printer camera
and flags failures (spaghetti, detached prints, blobs) with a local AI model. Everything
runs on your Home Assistant host; no cloud account is involved.

This app is a thin wrapper around the official, unmodified upstream CPU image
`ghcr.io/oliverbravery/printguard` (pinned by version and digest). The upstream image
already contains Python, the detection models, the web dashboard and MediaMTX. The app
only translates the options on the **Configuration** tab into PrintGuard's deployment
environment variables and then starts the upstream `printguard` command unchanged.

## How it fits together

```text
Existing RTSP camera ──► PrintGuard app ──► MQTT broker (MQTT Discovery)
                                                   │
                                                   ▼
                     Home Assistant automations ──► notify / pause the printer
```

PrintGuard never needs to talk to the printer. Create a camera-only monitor and let Home
Assistant stay the only thing that controls the printer.

## Installation

1. Add this repository to Home Assistant and install **PrintGuard**.
2. Leave the defaults on the **Configuration** tab (see below) unless you need them.
3. Start the app. The first start takes about a minute while PrintGuard benchmarks the
   inference runtimes; the app shows as starting until PrintGuard reports healthy.
4. Open **PrintGuard** in the sidebar (Ingress). Only administrators see the panel.

## Configuration

These are deployment-level settings only. Everything else is configured inside the
PrintGuard dashboard and saved by PrintGuard itself (see
[What is configured where](#what-is-configured-where)).

```yaml
log_level: INFO
allowed_origins: []
plugins_enabled: false
usb_camera_discovery: false
```

| Option | Upstream variable | Default | Description |
|---|---|---|---|
| `log_level` | `LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR` or `CRITICAL`. |
| `allowed_origins` | `PRINTGUARD_ORIGINS` | empty | Extra addresses you open Home Assistant or PrintGuard at, joined into a comma-separated list. Each entry must be a bare origin with its scheme, such as `https://ha.example.com` or `https://ha.example.com:8443` (no path). Invalid entries are skipped with a warning in the log. |
| `plugins_enabled` | `PRINTGUARD_PLUGINS` | `false` | `false` sets `PRINTGUARD_PLUGINS=off`, so PrintGuard starts with every plugin disabled. `true` leaves the variable unset (upstream default: plugins on). |
| `usb_camera_discovery` | `PRINTGUARD_CAMERAS` | `false` | `true` sets `auto`, `false` sets `off`. This app maps no devices, so leave it off for network cameras. |

Fixed by the app: `PORT=8000` and `DATA_DIR=/data`. The Supervisor's time zone is passed
through as `TZ`. The upstream image's internal variables (`MODEL_DIR`, `STATIC_DIR`,
`MEDIAMTX_BINARY`, `MEDIAMTX_CONFIG`) are left untouched.

### When do I need `allowed_origins`?

PrintGuard refuses requests for host names it doesn't recognise, which protects against
DNS rebinding. Behind Ingress it sees the address you typed into the browser for Home
Assistant.

| How you open Home Assistant | Entry needed |
|---|---|
| An IP address, such as `http://192.168.1.20:8123` | None |
| `http://homeassistant.local:8123` or another `.local`, `.lan`, `.home`, `.home.arpa` or `.internal` name, or a name without dots | None |
| A custom domain, such as `https://ha.example.com` | `https://ha.example.com` (include a non-default port, e.g. `https://ha.example.com:8443`) |
| Home Assistant Cloud (Nabu Casa) remote URL | `https://<your-id>.ui.nabu.casa` |

If an address is missing, the panel shows a `403` page such as *"PrintGuard refused a
request for ha.example.com …"* and the app log names the exact entry to add. Listing an
origin also allows it to embed the PrintGuard dashboard (Content-Security-Policy
`frame-ancestors`), which is what Ingress needs. PrintGuard's host, origin and
clickjacking checks always stay enabled.

## Access and security

**PrintGuard has no login.** Anyone who can reach its web interface can watch your
cameras and change every setting. This app therefore exposes nothing by default:

- The dashboard is reached through Home Assistant Ingress (the sidebar panel), which
  requires a Home Assistant login. The panel is limited to administrators.
- All published ports are **disabled** by default:

| Port | Purpose | Recommendation |
|---|---|---|
| `8000/tcp` | Direct dashboard, API, WebSocket and HLS video, **without authentication** | Leave disabled. Only enable on a fully trusted network. Never port-forward it. |
| `8554/tcp` | Cameras **pushing** RTSP into PrintGuard | Leave disabled unless a camera pushes to PrintGuard. Publishing is unauthenticated. |
| `1935/tcp` | Cameras **pushing** RTMP into PrintGuard | Same as 8554. |
| `9997`, `8888` | Internal MediaMTX API and HLS muxer | Never published; bound to `127.0.0.1` inside the container. |

Pulling an existing RTSP camera (the usual case) needs **no** published port.

With the ports disabled, PrintGuard is reachable only through Ingress and from the
Home Assistant internal container network, like every other Ingress app. It doesn't
run privileged, doesn't use host networking, and has no Docker socket, hardware
devices or extra folder mappings.

If you add API or MCP tokens in PrintGuard, only use them over HTTPS.

## First-time setup in PrintGuard

### 1. Add the camera

In PrintGuard open **Cameras → Add**, choose a stream URL and paste the same RTSP URL that
your Home Assistant Generic Camera uses (for example
`rtsp://user:password@192.168.1.50:554/stream1`). Credentials are stored by PrintGuard in
`/data/state.json` and are never shown in the dashboard or logs again.

On the camera, set **Detection FPS** to `2`. Crop, rotation and image adjustments are on
the same page.

### 2. Create a camera-only monitor

**Monitors → Add**, pick the camera and **leave the printer empty**. Recommended
starting values:

| PrintGuard setting | Where | Value |
|---|---|---|
| Model | Settings → Detection | `Light` |
| Inference runtime | Settings → Detection | `Auto` |
| Detection FPS | Camera | `2` |
| Threshold | Monitor | `0.75` |
| Frames in a row (consecutive) | Monitor | `3` |
| Alert cooldown | Monitor | `60 s` |
| Defect response | Monitor | **Alert only** |
| Training frames (feedback) | Settings → Storage | Off |

**Standard** is the more accurate model at about 2.5× the CPU cost. Switch to it if the
**Capacity** readout in PrintGuard shows enough headroom. A Raspberry Pi 5 handles either
model easily at 2 FPS on one camera.

These are PrintGuard application settings, not app options, so they are saved in
PrintGuard's own state and survive restarts and updates.

### 3. Connect MQTT (Home Assistant entities)

PrintGuard publishes each monitor to Home Assistant through MQTT Discovery. MQTT is
optional; PrintGuard runs fine without a broker.

1. Install and start the **Mosquitto broker** app and the MQTT integration, if you
   haven't already.
2. Create a Home Assistant user for PrintGuard (Settings → People → Users), used only
   for MQTT.
3. In PrintGuard open **Settings → Home Assistant**, switch on **Publish to an MQTT
   broker**, and enter:
   - Host: `core-mosquitto`, port: `1883` (leave empty for the default)
   - Username and password of the user above
   - Base topic `printguard` and discovery prefix `homeassistant` (defaults)
4. Click **Save broker settings**.

The app declares `mqtt:want` so the Supervisor knows MQTT is useful, but it doesn't
configure PrintGuard automatically. PrintGuard's settings API requires a `manage` API
token that only you can create, and the app won't create tokens or edit PrintGuard's
private state for you.

For a camera-only monitor named `P1S`, Home Assistant creates a device `P1S` with:

| Entity | Example entity ID | Notes |
|---|---|---|
| Defect | `binary_sensor.p1s_defect` | `on` while an alert is active |
| Defect score | `sensor.p1s_defect_score` | 0–100 % |
| State | `sensor.p1s_state` | `watching`, `idle`, `triggered`, `disabled` |
| Detection | `switch.p1s_detection` | Starts and stops detection |
| Snapshot | `camera.p1s_snapshot` | Frame from the latest alert |

Entity IDs depend on your monitor name; check them under Settings → Devices → MQTT. A
camera-only monitor has **no Auto-detect switch** (that one needs a linked printer), so
use **Detection** from your automations. Entities become unavailable when PrintGuard
stops or the broker is down; PrintGuard reconnects to the broker automatically.

## Automations: pause a Bambu Lab P1S

The examples assume the Bambu Lab integration with `sensor.p1s_print_status`
(`running`, `pause`, `finish`, `idle`, …) and `button.p1s_pause_printing`, and a mobile
app notifier. Adjust the entity IDs to your installation.

**1. Follow the print with the Detection switch.**

```yaml
alias: PrintGuard - follow P1S print state
mode: queued
triggers:
  - trigger: state
    entity_id: sensor.p1s_print_status
    to: ~ # any state change, ignoring attribute-only updates
actions:
  - if:
      - condition: state
        entity_id: sensor.p1s_print_status
        state: running
    then:
      - action: switch.turn_on
        target:
          entity_id: switch.p1s_detection
    else:
      - action: switch.turn_off
        target:
          entity_id: switch.p1s_detection
```

Detection is switched off when the print finishes, fails or pauses; turning it off also
clears an active alert.

**2. Notify on a defect, and optionally pause.** Create a toggle helper
`input_boolean.printguard_auto_pause` and leave it **off** until you trust the results
of your camera. The add-on itself never pauses, resumes or cancels a printer.

```yaml
alias: PrintGuard - P1S defect
mode: single
triggers:
  - trigger: state
    entity_id: binary_sensor.p1s_defect
    to: "on"
conditions:
  - condition: state
    entity_id: sensor.p1s_print_status
    state: running
  - condition: state
    entity_id: switch.p1s_detection
    state: "on"
actions:
  - action: notify.mobile_app_my_phone
    data:
      title: PrintGuard
      message: >-
        Possible print failure on the P1S
        ({{ states('sensor.p1s_defect_score') }} %).
      data:
        image: /api/camera_proxy/camera.p1s_snapshot
  - if:
      - condition: state
        entity_id: input_boolean.printguard_auto_pause
        state: "on"
    then:
      - action: button.press
        target:
          entity_id: button.p1s_pause_printing
      - wait_for_trigger:
          - trigger: state
            entity_id: sensor.p1s_print_status
            to: pause
        timeout: "00:01:00"
        continue_on_timeout: true
      - action: notify.mobile_app_my_phone
        data:
          title: PrintGuard
          message: >-
            {{ 'P1S paused.' if wait.trigger else
               'P1S did NOT pause within 60 s - check the printer now!' }}
```

## Camera loss and stale feeds

`/api/health` (used by the Supervisor watchdog) only says that PrintGuard's engine is
running. It stays healthy when a camera is offline. PrintGuard reconnects to the
camera on its own once the stream is back.

A lost camera is **not** published as its own MQTT entity. If a feed drops while an
alert is active, the monitor stays `triggered` with the last score until detection is
switched off. Monitor the camera separately, for example by alerting when your Generic
Camera entity becomes unavailable during a print. PrintGuard also shows the camera as
offline, with the reason, in its dashboard.

## Data, backups and permissions

PrintGuard keeps everything in the app's `/data` folder:

| Path | Contents |
|---|---|
| `/data/state.json` | Cameras, monitors, settings and **credentials** (camera URLs, MQTT password, printer access codes, API token hashes). Written by PrintGuard with owner-only permissions. |
| `/data/prints/` | Print library files, kept alert frames and recordings |
| `/data/options.json` | This app's options (managed by the Supervisor) |

- The app never creates, rewrites or resets `state.json`. Everything you change in the
  dashboard persists across restarts, updates and rebuilds.
- On start the app restricts `/data` to the owner (`0700`) and starts PrintGuard with
  a private umask. Secrets are not written to the log, even at `DEBUG` level.
- Backups are **cold**: the Supervisor stops PrintGuard briefly while backing up, so
  `state.json` and recordings are consistent. Restoring a backup restores the dashboard
  configuration as well.
- **Backup size:** with review enabled, PrintGuard records one frame every 5 seconds
  (about 100 MB per 8-hour print), keeps recordings for 7 days by default and caps them
  at 2 GB in total, plus up to 200 MB of kept print frames. Uploaded print files count too.
  To keep backups small, switch off training-frame review or shorten recording
  retention under **Settings → Storage**. With review off, only alert snapshots are kept.

## Updates

The app version follows the upstream PrintGuard release. PrintGuard's own update notice
in the dashboard can be ignored: the container doesn't update itself. Update the app from
Home Assistant instead.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `403` "PrintGuard refused a request for …" | Add the address shown to `allowed_origins`, restart the app. |
| Dashboard stuck on "connecting" | The WebSocket was refused. Check the log for a refused host/origin and add it to `allowed_origins`. |
| A plugin locks you out | Set `plugins_enabled: false` (the default) and restart. |
| Camera won't add | Test the RTSP URL in VLC from another machine; PrintGuard rejects streams that produce no frames. |
| Need more detail | Set `log_level: DEBUG` temporarily. |

## Licences

PrintGuard is licensed under `GPL-2.0-only`. The bundled Light and Standard detection
model weights are licensed under `AGPL-3.0-only` with an exception for self-hosted
PrintGuard (`/app/models/LICENSE.md`). The upstream licence files and
`THIRD_PARTY_NOTICES.md` are kept unchanged in the image under `/app`. Source code for
the exact upstream version is at
<https://github.com/oliverbravery/PrintGuard/tree/v3.1.0>. The icon is PrintGuard's own
dashboard icon. The wrapper files in this repository are MIT licensed.

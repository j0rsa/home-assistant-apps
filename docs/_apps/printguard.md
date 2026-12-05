---
name: printguard
title: PrintGuard - 3D Print Failure Detection
description: "Local AI-powered 3D print failure detection for Home Assistant. Watches an RTSP printer camera on the CPU and publishes MQTT Discovery entities for automations."
category: AI & Machine Learning
version: 3.1.0
architectures:
  - amd64
  - aarch64
ports: []
faq:
  - q: "Why do I get a 403 'PrintGuard refused a request' page?"
    a: "You open Home Assistant at a custom domain or Nabu Casa URL. Add it, with its scheme, to the allowed_origins option (for example https://ha.example.com) and restart the app. IP addresses and homeassistant.local need no entry."
  - q: "Why are no ports published?"
    a: "PrintGuard has no login. The dashboard is reached through the Home Assistant sidebar (Ingress), which requires a Home Assistant admin login. Pulling an RTSP camera needs no published port."
  - q: "Does PrintGuard pause my printer?"
    a: "Not by default. Create a camera-only monitor with 'Alert only' and let a Home Assistant automation decide whether to pause, after you explicitly enable it."
  - q: "Why doesn't the app set up MQTT automatically?"
    a: "PrintGuard's settings API needs a manage token that only you can create. Enter the broker (core-mosquitto) once under Settings → Home Assistant in the PrintGuard dashboard."
---

# PrintGuard

[PrintGuard](https://github.com/oliverbravery/PrintGuard) detects failing 3D prints (spaghetti, detached parts, blobs) from your printer camera with a local AI model. This app runs the official, unmodified upstream CPU image (pinned by version and digest) and adds Home Assistant Ingress, options and backups around it.

## Features

- CPU inference with the Light or Standard model, no accelerator or cloud needed
- Works with any RTSP camera, including one already used by a Generic Camera
- MQTT Discovery: Defect, Defect score, State, Detection switch and Snapshot entities
- Dashboard in the Home Assistant sidebar (Ingress) with live HLS video
- Persistent state in the app's `/data`, included in (cold) backups

## Installation

1. Add the J0rsa repository to Home Assistant
2. Install **PrintGuard** and start it (the first start benchmarks the CPU for about a minute)
3. Open **PrintGuard** from the sidebar
4. Add your camera's RTSP URL, then create a monitor **without** a printer

## Configuration

```yaml
log_level: INFO            # DEBUG | INFO | WARNING | ERROR | CRITICAL
allowed_origins: []        # e.g. ["https://ha.example.com"] for custom domains / Nabu Casa
plugins_enabled: false     # false starts PrintGuard with plugins disabled
usb_camera_discovery: false
```

Cameras, MQTT, models, thresholds, notifications and tokens are configured inside the PrintGuard dashboard and saved by PrintGuard itself.

## Recommended starting settings (in PrintGuard)

| Setting | Value |
|---------|-------|
| Model / runtime | Light / Auto (Standard if CPU allows) |
| Detection FPS | 2 |
| Threshold / frames in a row / cooldown | 0.75 / 3 / 60 s |
| Defect response | Alert only |
| Training frames | Off |

## Ports

All ports are disabled by default. `8000/tcp` serves the dashboard **without authentication**; `8554/tcp` and `1935/tcp` only accept cameras that push RTSP/RTMP streams and are unauthenticated. Pulling a camera needs none of them.

## Home Assistant automations

Turn the PrintGuard **Detection** switch on when the printer starts printing and off when it stops or pauses, notify on the **Defect** binary sensor, and only pause the printer from Home Assistant once you opt in. Complete examples for a Bambu Lab P1S are in the app's Documentation tab.

# VK TURN Proxy

Home Assistant app wrapper for [`cacggghp/vk-turn-proxy`](https://github.com/cacggghp/vk-turn-proxy).

## What this app is for

This app is for **tunneling traffic through TURN servers** used by VK calls.

In practical terms, it is meant for scenarios such as:
- tunneling **WireGuard** traffic
- tunneling **VLESS/Xray** traffic
- forwarding traffic through the upstream `vk-turn-proxy` server flow

This app wraps the **server-side** component and exposes UDP port `56000`.

## What it does

The app accepts incoming traffic on port `56000/udp` and forwards it to a configured backend target.

Typical backend examples:
- `127.0.0.1:51820` for local WireGuard
- `192.168.1.10:51820` for remote/local WireGuard on another host
- a TCP/VLESS-style backend when `vless_mode` is enabled

## Configuration

### `connect_addr`
Required backend address in the form:

`host:port`

Examples:
- `127.0.0.1:51820`
- `192.168.1.10:51820`

### `vless_mode`
If enabled, the proxy runs in VLESS-oriented TCP forwarding mode.
Leave disabled for the default UDP/WireGuard-style mode.

## Ports

- `56000/udp` — external proxy port

## Notes

- This app wraps the **server** binary, not the client tools
- You still need a compatible client side and a valid call-link workflow as described upstream
- The exact traffic behavior and anti-censorship properties come from the upstream project design

## Upstream project

- Repository: <https://github.com/cacggghp/vk-turn-proxy>
- Container image: <https://github.com/cacggghp/vk-turn-proxy/pkgs/container/vk-turn-proxy>

---

## ⭐ Support this app

All the apps in this repository are maintained by one person. I check every upstream
update for security and that it still works before it ships, so you get updates on time.
If this app is useful to you, a little support goes a long way:

- **Like this app?** [Give the repository a ⭐ on GitHub](https://github.com/j0rsa/home-assistant-apps). It takes a second and helps other Home Assistant users find it.
- **Like it a lot?** I would appreciate it if you could buy me a coffee. It would help keep the updates coming.

[![Buy Me A Coffee](https://buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/j0rsa)
[![Donate with PayPal](https://www.paypalobjects.com/en_US/DK/i/btn/btn_donateCC_LG.gif)](https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=H337RKJSC4YG4&source=url)

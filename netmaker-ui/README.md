# Netmaker Dashboard UI App

![Supports aarch64 Architecture][aarch64-shield]
![Supports amd64 Architecture][amd64-shield]

## About

Web dashboard for managing Netmaker mesh networks. This stateless React SPA communicates with the Netmaker Controller API over HTTPS to manage networks, nodes, users, and policies.

- **Network management** — create and configure mesh networks
- **Node management** — view, approve, and remove peers
- **User & ACL management** — control access to networks
- **HA sidebar integration** — accessible via ingress

## Configuration

### Optional Settings

| Option | Description | Default |
|--------|-------------|---------|
| `backend_url` | Full URL of the Netmaker Controller API (e.g., `https://api.netmaker.example.com`) | UI default |

If `backend_url` is left blank, the UI uses its built-in default endpoint.

### Example Configuration

```yaml
backend_url: "https://api.netmaker.example.com"
```

## Prerequisites

1. **Netmaker Controller** add-on installed and running
2. Controller API reachable from the browser (via Cloudflare Tunnel or reverse proxy)

## Ports

| Port | Protocol | Use |
|------|----------|-----|
| 80 (→ 8082) | TCP/HTTP | Dashboard UI |

## Access

- **Via HA sidebar** — appears automatically after install (ingress enabled)
- **Via Cloudflare Tunnel** — route `dashboard.netmaker.example.com:443` → HA `localhost:8082`
- **Direct** — `http://<ha-ip>:8082`

## Troubleshooting

| Issue | Check |
|-------|-------|
| Dashboard loads but API calls fail | Verify `backend_url` matches the Controller's public domain |
| Blank page | Check browser console for CORS or network errors |
| Login fails | Verify Controller is running and admin credentials are correct |

## Support

- [GitHub Issues](https://github.com/j0rsa/home-assistant-apps/issues)
- [Netmaker Documentation](https://docs.netmaker.io/)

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

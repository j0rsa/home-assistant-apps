# SNI Socket Proxy App

SNI Socket Proxy routes HTTP and HTTPS traffic through a SOCKS5 proxy based on hostname matching (SNI for HTTPS, Host header for HTTP). This app builds on Home Assistant base images with sniproxy and proxychains for use in Home Assistant.

## Highlights
- 🔀 Routes HTTP and HTTPS traffic through SOCKS5 proxy based on hostname
- 🔧 Configurable SOCKS5 proxy address and port
- 📡 Listens on ports 80 (HTTP) and 443 (HTTPS)
- 🛡️ Uses proxychains to route traffic through SOCKS5 proxy

## Access & Networking
- **Ports**: `80/tcp` (HTTP proxy port) and `443/tcp` (HTTPS/SSL proxy port)
- **Configuration**: Set SOCKS5 proxy address and port in app configuration

## Configuration

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `socks5_address` | String | `10.0.1.3` | SOCKS5 proxy server address (IP or hostname) |
| `socks5_port` | Integer | `1080` | SOCKS5 proxy server port (1-65535) |

## How It Works

1. The app listens on ports 80 (HTTP) and 443 (HTTPS) for incoming connections
2. For HTTPS: It extracts the SNI hostname from the TLS handshake
3. For HTTP: It extracts the hostname from the Host header
4. All traffic matching the hostname pattern is routed through the configured SOCKS5 proxy
5. The SOCKS5 proxy forwards the traffic to the destination server

## First-time Setup

1. Configure the SOCKS5 proxy address and port in the app configuration
2. Start the app
3. Configure your clients to use this app as an HTTP/HTTPS proxy (ports 80/443)
4. All HTTP and HTTPS traffic will be routed through the configured SOCKS5 proxy

## Use Cases

- Route specific HTTP and HTTPS traffic through a SOCKS5 proxy (e.g., VPN, Tor, or another proxy)
- Transparent proxying based on hostname
- Network traffic routing and filtering

## Troubleshooting

- **Connection issues**: Verify that the SOCKS5 proxy address and port are correct and accessible
- **Port conflicts**: Ensure ports 80 and 443 are not used by another service
- **Logs**: Check the app logs for detailed error messages
- **SOCKS5 proxy**: Ensure your SOCKS5 proxy server is running and accessible from the app container

## Notes

- This app requires ports 80 and 443 to be available
- The SOCKS5 proxy must be accessible from the app container's network
- All HTTP and HTTPS traffic matching the hostname pattern will be routed through the SOCKS5 proxy

---

## ⭐ Support this app

All the apps in this repository are maintained by one person. I check every upstream
update for security and that it still works before it ships, so you get updates on time.
If this app is useful to you, a little support goes a long way:

- **Like this app?** [Give the repository a ⭐ on GitHub](https://github.com/j0rsa/home-assistant-apps). It takes a second and helps other Home Assistant users find it.
- **Like it a lot?** I would appreciate it if you could buy me a coffee. It would help keep the updates coming.

[![Buy Me A Coffee](https://buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/j0rsa)
[![Donate with PayPal](https://www.paypalobjects.com/en_US/DK/i/btn/btn_donateCC_LG.gif)](https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=H337RKJSC4YG4&source=url)

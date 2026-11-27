---
topic: "SSL VPN MODES"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SSL VPN MODES

<!-- img-text:1 -->
SSL VPN Modes - Overview

| Mode | Description | Use Case |
|---|---|---|
| **Tunnel Mode** | Full IP layer tunnel using `FortiClient`. Requires installing a client. | Use for full network access like intranet, apps, DNS. |
| **Web Mode** | Browser-based access to internal services. No client needed. | Limited protocol access like HTTP, FTP, SSH. |
<!-- /img-text:1 -->
Tunnel Mode Details
Requires FortiClient with virtual adapter fortissl.
FortiGate assigns virtual IP from IP pool.
SSL/TLS encapsulation of traffic.
Supports any IP-based app (DNS, Outlook, SMB, etc.).
🌐 Web Mode Details
Access via web browser only.
No VPN client required.
Supports limited protocols:
FTP, HTTP/HTTPS, RDP, SMB/CIFS, SSH, Telnet, VNC, Ping

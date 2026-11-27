---
topic: "IPsec Connection Steps"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IPsec Connection Steps

🔐 IPsec Connection Steps — Cheat Sheet (FortiGate)
1️⃣ Interesting Traffic
What happens
Traffic matches the Phase 2 selectors (proxy-IDs / source–destination subnets).
This is called interesting traffic.
Key point
IPsec is traffic-driven by default.
No traffic → no tunnel (unless auto-negotiate is enabled).
2️⃣ Phase 1 Comes Up (IKE SA)
What happens
Peers authenticate each other.
A single bidirectional IKE SA is created.
Purpose
Protects control-plane traffic (IKE negotiation).
Establishes a secure channel for Phase 2.
Includes
Authentication (PSK / Cert)
Encryption, integrity, DH
NAT-T detection
DPD negotiation
3️⃣ XAuth (Optional)
What happens
Additional user authentication after Phase 1.
Used for
Dial-up VPNs
Remote access
User-based authentication
Not common in site-to-site IPsec.
4️⃣ IKE Mode Configuration (Optional)
What happens
FortiGate pushes IP configuration to the peer.
Examples
IP address
DNS servers
Split tunnel attributes
Typical use
Remote access VPNs
Rare in site-to-site tunnels
5️⃣ Phase 2 Comes Up (IPsec SAs)
What happens
Two unidirectional IPsec SAs are created:
One for inbound
One for outbound
Per Phase 2
ESP encryption & integrity
Replay protection
Lifetime / rekey timers
Important
Each Phase 2 = 2 SAs
Multiple Phase 2s → multiple SA pairs
6️⃣ Tunnel Established
What happens
Data traffic is encrypted and flows through the tunnel.
Data path
Plain traffic → ESP-encrypted → sent over Internet
Decrypted at the remote peer
At this stage
Counters increase (tx/rx packets)
NPU offload may engage (hardware-dependent)

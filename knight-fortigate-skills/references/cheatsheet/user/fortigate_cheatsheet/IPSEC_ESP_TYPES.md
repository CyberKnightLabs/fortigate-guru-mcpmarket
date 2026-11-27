---
topic: "IPSEC ESP TYPES"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IPSEC ESP TYPES

ESP – Tunnel Mode vs Transport Mode
This is based on the third slide you uploaded, which shows how ESP (Encapsulating Security Payload) encapsulates packets differently in tunnel vs transport mode.
🎯 What Is ESP?
ESP is part of IPsec and it provides encryption and integrity. It adds:
A header (ESP header)
Encrypted payload
An HMAC (ESP trailer + authentication)
📦 Tunnel Mode
📚 Description:
Entire IP packet (including original headers) is encrypted.
Then it is wrapped with a new IP header.
Commonly used between gateways (like two firewalls).
🔐 Structure:
[New IP Header] [ESP Header] [Original IP Header + Payload (Encrypted)] [ESP Trailer + Auth]
✅ Use Case:
Site-to-Site VPN
Client-to-Gateway VPN
Protects everything inside
🧰 Transport Mode
📚 Description:
Only the payload of the IP packet is encrypted, not the IP header.
The IP header remains visible.
Used end-to-end (e.g., host-to-host, legacy apps).
🔐 Structure:
[Original IP Header] [ESP Header] [Encrypted Payload] [ESP Trailer + Auth]
⚠️ Use Case:
Mostly for internal communication
Rare in FortiGate setups
📊 Comparison Table: Tunnel Mode vs Transport Mode
<!-- img-text:1 -->
| Feature | Tunnel Mode | Transport Mode |
|---|---|---|
| IP Header | Encrypted (original) + New Outer Header | Original header is NOT encrypted |
| Payload | Fully encrypted | Only data (payload) is encrypted |
| Use Case | Gateway-to-Gateway, Client-to-Gateway | Host-to-Host, App-level encryption |
| Visibility | Hides source/destination inside payload | IP info visible to network devices |
| FortiGate Usage | ✅ Default | ❌ Rarely used (for special cases) |
<!-- /img-text:1 -->

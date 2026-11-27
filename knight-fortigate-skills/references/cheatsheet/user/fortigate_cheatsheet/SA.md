---
topic: "SA"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SA

Security Associations (SA) – Phase 1 vs Phase 2
This part is based on your final uploaded slide about SAs and how FortiGate handles them.
🧠 What Is a Security Association (SA)?
A Security Association (SA) is a set of parameters (like keys, encryption, lifetimes) agreed between peers to secure traffic.
Each SA is unidirectional, so two SAs are needed per direction (inbound + outbound).
📑 Phase 1 SA (IKE SA)
Built during IKE Phase 1
Authenticates peers
Establishes secure control channel
All further negotiations (like Phase 2) use this SA
Encrypted over UDP 500 or 4500 (with NAT-T)
Contains:
Authentication method (pre-shared key or cert)
DH group
Encryption algorithm (e.g., AES)
Lifetime (default: 28800s = 8 hours)
📦 Phase 2 SA (IPsec SA)
Built during IKE Phase 2 (Quick Mode)
Defines how data traffic will be encrypted and transmitted
Unidirectional (so 2 SAs: inbound and outbound)
Contains:
Protocol: ESP (or rarely AH)
Encryption & hashing (AES-SHA256, etc.)
Traffic selectors (what subnets are allowed)
SPI (Security Parameter Index)
Lifetime (default: 3600s = 1 hour)
<!-- img-text:1 -->
Table Summary – Phase 1 vs Phase 2 SA

| Feature | Phase 1 SA (IKE SA) | Phase 2 SA (IPsec SA) |
|---|---|---|
| Purpose | Secure negotiation channel | Encrypt data packets |
| Direction | Bidirectional | Unidirectional (2 per tunnel) |
| Built Using | IKE Phase 1 | IKE Phase 2 (Quick Mode) |
| Used For | Managing tunnel negotiations | Transporting encrypted traffic |
| Lifetime | ~28800s (default) | ~3600s (default) |
| Traffic Selectors | ❌ Not applicable | ✅ Yes (e.g., 10.1.1.0/24 ↔ 192.168.1.0/24) |
<!-- /img-text:1 -->

---
topic: "IKEv1 vs IKEv2 - part1"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IKEv1 vs IKEv2 - part1

🔐 IKEv1 vs IKEv2 — Quick Context
IKEv1 and IKEv2 are NOT interoperable
You must configure both peers with the same IKE version
IKEv2 is the modern, actively maintained standard
📘 IKEv2 — Standards & RFCs
RFC 4306 – Original IKEv2
RFC 5996 – IKEv2 update
RFC 7296 – Current IKEv2 standard
Actively maintained by IPsecME (IETF)
⚙️ IKEv2 Connection Flow (Simplified)
Interesting traffic triggers negotiation
IKE_SA_INIT (Phase 1 equivalent)
Single bidirectional IKE SA
IKE_AUTH
Authentication (PSK, cert, EAP)
Traffic selectors negotiated
CHILD_SA created
Two IPsec SAs (TX / RX)
Traffic flows through tunnel
🚀 IKEv2 Key Advantages (Core)
Fewer messages → faster tunnel establishment
Reliable request–response protocol
Built-in fragmentation
Starts from the first message
MTU is configurable
More accurate rekey logic
Integrated DoS protection
Cleaner and simpler state machine than IKEv1
🔐 Authentication & Identity (IKEv2)
Supports standard EAP methods
Strong asymmetric authentication (certificates)
Dial-up tunnels match by ID
Replaces insecure IKEv1 aggressive mode PSK
Uses overlay network ID
🔄 Resilience & Stability
IKE SA Session Resumption (RFC 5723)
Faster recovery after interruptions
Quick crash detection (RFC 6290)
Mandatory for interoperability with other vendors
Better handling of peer restarts and link flaps
📦 Traffic Selector Improvements
Flexible traffic selectors
Not bound strictly to proxy-ID symmetry like IKEv1
Easier multi-subnet and dynamic use cases
🆚 IKEv1 vs IKEv2 — At a Glance
<!-- img-text:1 -->
| Feature | IKEv1 | IKEv2 |
|---|---|---|
| RFC structure | Multiple fragmented RFCs | Single consolidated RFC |
| Message count | High | Low |
| Fragmentation | Optional / late | Built-in, early |
| Rekey logic | Complex, error-prone | Clean and predictable |
| Auth methods | XAuth, Aggressive mode | EAP, strong ID-based |
| DoS protection | Limited | Built-in |
| Maintenance | Legacy | Actively maintained |
<!-- /img-text:1 -->

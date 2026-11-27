---
topic: "BGP STATES"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# BGP STATES

📘 BGP STATES – CHEAT SHEET
<!-- img-text:1 -->
| State | What It Means (Plain English) | What's Happening Technically | Common Issue / Example |
|---|---|---|---|
| Idle | BGP is not trying yet | Neighbor configured, timers reset | BGP not enabled, wrong neighbor IP |
| Connect | Trying to build TCP | Waiting for TCP 3-way handshake (port 179) | Firewall blocking TCP 179 |
| Active | TCP attempt failed, retrying | Actively trying TCP again | Peer down, routing issue |
| OpenSent | TCP up, BGP hello sent | OPEN message sent, waiting for peer OPEN | ASN mismatch |
| OpenConfirm | OPEN accepted | Waiting for KEEPALIVE | Authentication failure |
| Established | BGP session is up | Routes exchanged | Normal operation |
<!-- /img-text:1 -->
BGP Neighbor State Machine
🔄 State Progression (Must Memorize)
One-Line Memory Trick
Idle (rest) → Connect (call) → Active (retry) → OpenSent (hello) → OpenConfirm (handshake) → Established (talking routes)

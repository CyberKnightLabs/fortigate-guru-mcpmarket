---
topic: "IKE"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IKE

🔐 What Is IKE?
IKE (Internet Key Exchange) is the protocol used to:
Establish a secure tunnel
Exchange keys
Negotiate algorithms (encryption, hashing, DH, etc.)
Manage Security Associations (SAs) for IPsec
🔄 IKE Has 2 Phases:
✅ Phase 1 – IKE SA:
Establishes a secure communication channel
Authenticates peers (via pre-shared key or certificate)
Negotiates:
DH Group
Encryption & Integrity algorithms
Results in a bidirectional IKE SA
✅ Phase 2 – IPsec SA (Quick Mode):
Negotiates parameters for ESP encryption
Sets up:
Encryption/integrity for ESP
Traffic selectors (what subnets/data are allowed)
Results in unidirectional IPsec Sas
<!-- img-text:1 -->
Modes in IKEv1 (Not in IKEv2):

| Mode | Description |
|---|---|
| **Main Mode** | 6 exchanges; hides identities (more secure) |
| **Aggressive** | 3 exchanges; faster but **less secure** (exposes identity) |
| **Quick Mode** | Phase 2 negotiation (ESP parameters, selectors, lifetime, etc.) |

IKEv1 vs IKEv2 – Comparison Table

| Feature | IKEv1 | IKEv2 |
|---|---|---|
| Standard Age | Old | Modern, recommended |
| Exchange Modes | Main, Aggressive, Quick | Single streamlined exchange |
| NAT-T Support | Optional, Manual | Built-in, auto-detects |
| MOBIKE Support | ❌ No | ✅ Yes (mobility, multi-homing) |
| Certificate Handling | Limited | Improved |
| Reliability | Less robust | Built-in retransmissions |
| FortiGate Default | Supported but ✅ prefer[UNREADABLE]Ev2 (partly covered by a scroll arrow) | Preferred and default (if possible) |
<!-- /img-text:1 -->

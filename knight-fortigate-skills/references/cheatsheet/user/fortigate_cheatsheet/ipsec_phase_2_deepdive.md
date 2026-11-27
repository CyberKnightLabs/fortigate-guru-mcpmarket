---
topic: "ipsec phase 2 deepdive"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ipsec phase 2 deepdive

Phase 2 — What It Is and How It Works
🔹 Purpose
Phase 1 creates the secure IKE SA (Security Association).
Phase 2 creates the actual tunnel used to encrypt/decrypt the data — called IPsec SAs.
It negotiates two one-way ESP tunnels:
One for outbound traffic (encrypt)
One for inbound traffic (decrypt)
🔐 Security Scope
Phase 2 SAs are built inside the IKE SA, meaning all Phase 2 traffic is protected by Phase 1.
You can have multiple Phase 2s under one Phase 1, ideal for applying different encryption to different subnets.
🔹 Phase 2 Selectors
These define the encryption domain — what traffic should be encrypted.
✅ Key fields:
Local address → your FortiGate's subnet (e.g., 10.0.11.0/24)
Remote address → peer's subnet (e.g., 172.20.1.0/24)
Can use:
Single IP
Subnet
IP range
🔥 If traffic doesn’t match the selector → it’s dropped, even if the tunnel is up.
💡 Use Case Example:
HQ subnet: 10.0.11.0/24
Branch subnet: 172.20.1.0/24
Create a selector:
<!-- img-text:1 -->
🧪 Recap Example — Phase 2 (Branch-to-HQ)

| Field | Value |
|---|---|
| Local address | `10.0.11.0/24` |
| Remote address | `172.20.1.0/24` |
| Encryption | AES256 |
| Hash | SHA256 |
| DH Group | 14 |
| PFS | Enabled |
| Lifetime | 43200s |
| Replay Detection | Enabled |
| Auto-negotiate | Enabled |
| AutoKey Keep Alive | Enabled |
<!-- /img-text:1 -->

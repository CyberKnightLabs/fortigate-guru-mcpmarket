---
topic: "IKEv2 has two main phases"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IKEv2 has two main phases

IKEv2 has two main phases:
1. IKE_SA_INIT
This phase establishes the secure control channel (IKE SA).
During IKE_SA_INIT, the peers exchange:
Diffie–Hellman public values (this is where DH happens)
Nonces
Cryptographic algorithms (encryption, integrity, PRF)
Initial key material
👉 The DH exchange here is used to derive the shared secret that protects further IKEv2 messages.
2. IKE_AUTH
This phase is used for:
Peer authentication (PSK, certificates, EAP, etc.)
Creating the first CHILD_SA (IPsec tunnel)
❌ No Diffie–Hellman exchange occurs here (unless rekeying later).

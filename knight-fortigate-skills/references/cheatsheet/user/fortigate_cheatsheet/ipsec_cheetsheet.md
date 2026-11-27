---
topic: "ipsec cheetsheet"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ipsec cheetsheet

FortiGate IPsec VPN Cheat Sheet
## IPsec Overview
IPsec = IKE (negotiation) + ESP (encryption) [+ AH, not used]
Provides encryption, integrity, authentication, anti-replay
## NAT vs NAT-T
| Feature | NAT Only (No NAT-T) | NAT-T Enabled |
|---|---|---|
| ESP (Protocol 50) | ❌ Fails through NAT | ✅ Encapsulated in UDP 4500 |
| IKE Port | UDP 500 only | Starts UDP 500, then → 4500 |
| Compatibility | Poor with NAT | Good with NAT devices |
| FortiGate Default | Supports NAT-T | ✅ Enabled by default |
## ESP Tunnel vs Transport Mode
| Mode | Tunnel Mode | Transport Mode |
|---|---|---|
| What is encrypted | Entire original IP packet | Only payload |
| New IP Header | ✅ Yes (added outside) | ❌ No (keeps original header) |
| Visibility | 🔒 Source/Destination hidden | 🕵️ Visible to intermediate devices |
| Usage | Site-to-Site, Client-to-Gateway | Host-to-Host, internal encryption |
| FortiGate Usage | ✅ Default | ❌ Rare |
## IKE Phases
| Phase | Phase 1 – IKE SA | Phase 2 – IPsec SA |
|---|---|---|
| Purpose | Establish secure channel | Encrypt actual data traffic |
| Protocol | IKE over UDP 500 / 4500 | ESP (protocol 50 or UDP 4500 NAT-T) |
| Direction | Bidirectional | Unidirectional (requires 2 SAs) |
| Negotiates | DH, encryption, hash, auth | Traffic selectors, encryption, HMAC |
| Lifetime | 28800s (default) | 3600s (default) |
## IKEv1 vs IKEv2
| Feature | IKEv1 | IKEv2 |
|---|---|---|
| Modes | Main, Aggressive, Quick | Single exchange flow |
| NAT-T Support | Optional | ✅ Built-in |
| MOBIKE | ❌ No | ✅ Yes (mobility + multihoming) |
| Certificate Handling | Basic | Improved |
| FortiGate Preference | Supported | ✅ Preferred |

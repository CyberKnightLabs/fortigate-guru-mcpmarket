---
topic: "NAT vs NAT-T"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# NAT vs NAT-T

what Is NAT vs NAT Traversal (NAT-T) in IPsec?
🌐 What Is NAT?
NAT (Network Address Translation) modifies the source or destination IP address as traffic passes through a NAT device (like your router or firewall).
This can interfere with IPsec protocols because some of them embed IP addresses and checksums within the payload. When these addresses change due to NAT, integrity checks fail.
🛠️ Why Is NAT a Problem for IPsec?
ESP (Encapsulating Security Payload) is protocol 50, which is not a port-based protocol.
Many NAT devices don’t handle non-TCP/UDP protocols well, and they often drop or mishandle protocol 50.
🔄 What Is NAT Traversal (NAT-T)?
NAT-T is a technique that encapsulates ESP (protocol 50) into UDP port 4500 packets so that they can pass through NAT devices.
It ensures that even when NAT modifies packet headers, the IPsec tunnel remains intact.
<!-- img-text:1 -->
🧠 Summary Before Chart

| Concept | NAT (without NAT-T) | NAT Traversal (NAT-T) Enabled |
|---|---|---|
| Uses ESP (Proto 50)? | ✅ Yes (native) | 🚫 No (encapsulated in UDP 4500) |
| Requires special handling for NAT? | ❌ Yes (fails with NAT) | ✅ Works through NAT |
| UDP Port Used | 500 only | 500 + 4500 |
| Compatibility with NAT | ❌ Poor | ✅ Good |
<!-- /img-text:1 -->
🧠 Summary Before Chart

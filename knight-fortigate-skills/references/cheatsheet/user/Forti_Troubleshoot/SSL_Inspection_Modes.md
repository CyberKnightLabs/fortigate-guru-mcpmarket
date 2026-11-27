---
topic: "SSL Inspection Modes"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SSL Inspection Modes

🔐 SSL Inspection Modes — Comparison Cheat Sheet
🧾 SSL Certificate Inspection
(Shallow / Metadata-based inspection)
What FortiGate can see
✅ FQDN only, extracted from:
TLS SNI
Certificate CN
❌ No payload visibility
Traffic handling
🔒 Traffic remains fully encrypted end-to-end
FortiGate does NOT decrypt traffic
What security profiles work
✅ Web Filtering (category lookup)
✅ DNS-based controls
❌ IPS (payload-based)
❌ Antivirus (content-based)
❌ Application Control (limited)
Strengths
No certificates needed on clients
No browser warnings
Low CPU / latency impact
High compatibility (banking, SaaS, pinned certs)
Limitations
Cannot inspect URLs beyond hostname
Cannot inspect downloads or malware inside HTTPS
📌 Key idea
Decisions are made using SNI / CN only, not the actual content.
🔓 Full SSL Inspection
(Deep / Man-in-the-Middle inspection)
What FortiGate can see
✅ Full URL path
✅ HTTP headers
✅ File downloads
✅ Application signatures
✅ Malware payloads
Traffic handling
🔓 FortiGate decrypts and re-encrypts traffic
Acts as MITM (Man-in-the-Middle)
What security profiles work
✅ Web Filtering (full URL)
✅ IPS
✅ Antivirus
✅ Application Control
✅ DLP
Requirements
FortiGate CA certificate installed on clients
Client must trust FortiGate as CA
Trade-offs
Higher CPU and memory usage
Possible browser warnings if CA not trusted
Breaks apps with:
Certificate pinning
Mutual TLS
Some mobile apps
📌 Key idea
FortiGate terminates TLS, inspects content, then rebuilds TLS.
<!-- img-text:1 -->
Side-by-Side Summary

| Feature | Certificate Inspection | Full SSL Inspection |
|---|---|---|
| Decryption | ❌ No | ✅ Yes |
| Uses SNI / CN | ✅ Yes | ✅ Yes (plus payload) |
| URL path visibility | ❌ No | ✅ Yes |
| Malware scanning | ❌ No | ✅ Yes |
| IPS effectiveness | ❌ No | ✅ Yes |
| Client CA required | ❌ No | ✅ Yes |
| Performance impact | 🟢 Low | 🔴 Higher |
| Compatibility | 🟢 Very High | 🟡 Medium |
<!-- /img-text:1 -->

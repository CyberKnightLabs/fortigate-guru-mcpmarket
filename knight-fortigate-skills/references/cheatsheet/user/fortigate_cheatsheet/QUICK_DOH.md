---
topic: "QUICK _DOH"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# QUICK _DOH

. DNS over TLS (Port 853)
Default Port: 853
Purpose: Encrypted DNS — DNS queries over TLS instead of UDP/53.
Enabled: Yes
Meaning: FortiGate will inspect and decrypt secure DNS queries.
✅ Use case: Clients using DoT for privacy (e.g., Quad9, Cloudflare).
🔍 7. HTTP/3 (QUIC-based over UDP/443)
Options: Inspect / Bypass / Block
Purpose: Next-gen web protocol over QUIC, encrypted by default.
Inspect: FortiGate will attempt to inspect traffic, may require QUIC blocking if unsupported.
Bypass: Allow traffic without decryption.
Block: Drop all HTTP/3 traffic.
✅ Best practice: If full SSL inspection is required, choose Block to force fallback to HTTP/2 or 1.1, which FortiGate can decrypt.
🔍 8. DNS over QUIC
Options: Inspect / Bypass / Block
Purpose: DNS queries over QUIC (like DoH but over UDP/443).
Inspect: Attempt to inspect (often fails due to encryption).
Bypass: Allow without inspection.
Block: Drop all DNS-over-QUIC traffic.
✅ Best practice: Usually set to Block to prevent bypassing DNS filtering.

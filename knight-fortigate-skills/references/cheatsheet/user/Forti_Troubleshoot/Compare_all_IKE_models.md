---
topic: "Compare all IKE models"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Compare all IKE models

🔐 IKE Cheat Sheet
IKEv1 Main vs Aggressive vs IKEv2 (Simple & Practical)
🧱 Big Picture (One-Line Summary)
IKEv1 Main Mode → Secure but slow
IKEv1 Aggressive Mode → Fast but insecure (legacy)
IKEv2 → Fast and secure (modern standard)
1️⃣ IKEv1 – Main Mode
🛡️ “Security first, speed later”
How it works
6 messages for Phase 1
Identity (ID) is encrypted
Uses multiple round trips
Key characteristics
✔ Peer identity is protected
✔ Stronger against MITM attacks
❌ Slower tunnel establishment
❌ More CPU / latency
Authentication
PSK or Certificates
Often used with site-to-site VPNs
Typical use case
Legacy site-to-site VPNs where security > speed
Memory tip
Main Mode = More messages, More security
2️⃣ IKEv1 – Aggressive Mode
⚠️ “Fast but dangerous”
How it works
3 messages for Phase 1
Identity is sent in clear text
Everything happens quickly
Key characteristics
✔ Faster than Main Mode
❌ Peer ID exposed
❌ Vulnerable to PSK brute-force attacks
❌ Weak security design
Authentication
PSK (very common)
Dial-up users (old deployments)
Typical use case
Legacy remote access
Avoid in modern designs
Memory tip
Aggressive Mode = Aggressive speed, aggressive risk
🔥 Why Aggressive Mode Is Bad
Attacker can:
Capture ID
Offline brute-force PSK
That’s why:
❌ Considered security-weak
❌ Replaced by IKEv2
3️⃣ IKEv2 (Modern Standard)
✅ “Fast, secure, and clean”
How it works
Single exchange framework
4 messages total (for one Child SA)
Built-in reliability and fragmentation
Key advantages
✔ Identity protection by design
✔ Fewer messages → faster tunnels
✔ Reliable (ACK-based)
✔ Built-in NAT-T
✔ Traffic selector flexibility
✔ Strong DoS protection
Authentication
Certificates
EAP (remote access)
Asymmetric and modern
Typical use case
ALL new VPN designs
Site-to-site
Remote access
SD-WAN overlays
Memory tip
IKEv2 = What IKEv1 should have been
<!-- img-text:1 -->
Comparison Table (Exam-Friendly)

| Feature | IKEv1 Main | IKEv1 Aggressive | IKEv2 |
|---|---|---|---|
| Phase 1 messages | 6 | 3 | 4 (total) |
| Identity protection | ✅ Encrypted | ❌ Clear text | ✅ Encrypted |
| Speed | Slow | Fast | Fast |
| Security level | High | Low | Very High |
| NAT-T | Extension | Extension | Built-in |
| Reliability | No ACKs | No ACKs | ACK-based |
| Traffic selector flexibility | ❌ No | ❌ No | ✅ Yes |
| Dial-up safety | ⚠️ Limited | ❌ Weak | ✅ Strong |
| Recommended today | ❌ Legacy | ❌ Avoid | ✅ Yes |
<!-- /img-text:1 -->
🧠 One-Look Decision Rule
If you see Aggressive Mode → 🚨 Legacy / insecure
If you see Main Mode → 🕰️ Old but safer
If you see IKEv2 → ✅ Correct design

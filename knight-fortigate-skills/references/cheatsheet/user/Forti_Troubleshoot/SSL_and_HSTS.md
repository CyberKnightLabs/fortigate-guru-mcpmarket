---
topic: "SSL and HSTS"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SSL and HSTS

🔐 Full SSL Inspection & HSTS — Cheat Sheet
❓ Why Full SSL Inspection Can Break Sites
Some clients enforce strict certificate requirements that do not allow MITM.
1️⃣ Public Key Pinning (PKP)
Client expects a specific public key / CA
Example:
Chrome → Google services
During Full SSL Inspection:
❌ FortiGate presents FortiGate CA
❌ Certificate does not match pinned key
Result:
Connection fails immediately
2️⃣ HSTS (HTTP Strict Transport Security)
Browser enforces:
HTTPS only
Valid, trusted public CA
MITM behavior:
FortiGate re-signs certificate
Browser sees unexpected CA
Result:
❌ Browser blocks connection
❌ User cannot bypass warning
<!-- img-text:1 -->
What Actually Happens (Flow)

| Step | Without Inspection | With Full SSL Inspection |
|---|---|---|
| Server cert | Public CA | Public CA |
| FortiGate | Pass-through | Terminates TLS |
| Client cert | Public CA | **FortiGate CA** |
| Client reaction | OK | Reject (PKP/HSTS) |
<!-- /img-text:1 -->
📌 Root cause
The certificate issuer changes, even if the hostname is correct.
✅ Fortinet-Recommended Solutions
🟢 Option 1: Exempt Sites from Full SSL Inspection
Create SSL exemption for:
Google
Microsoft
Banking
Apple
Traffic still encrypted end-to-end
🟡 Option 2: Use SSL Certificate Inspection Instead
Uses:
SNI
Certificate CN
No MITM
No certificate replacement
Compatible with PKP / HSTS
<!-- img-text:2 -->
Decision Matrix

| Requirement | Recommended Mode |
|---|---|
| Banking / Google / SaaS | Certificate Inspection |
| Malware scanning | Full SSL Inspection |
| PKP / HSTS sites | Certificate Inspection |
| Managed corporate endpoints | Full SSL Inspection |
<!-- /img-text:2 -->

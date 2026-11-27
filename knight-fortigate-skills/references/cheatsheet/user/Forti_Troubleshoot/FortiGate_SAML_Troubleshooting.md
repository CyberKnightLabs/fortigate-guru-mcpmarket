---
topic: "FortiGate SAML Troubleshooting"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate SAML Troubleshooting

🔐 FortiGate SAML Troubleshooting — Real-Time Debug Cheat Sheet
🧠 What is samld?
samld is the FortiGate SAML daemon.
It handles:
SAML requests
SAML responses
Assertion validation
Attribute mapping
Role / group extraction
If SAML fails → samld must be debugged.
🛠 Core SAML Debug Command
👉 Enables full real-time SAML processing logs:
```
diagnose debug application samld -1
```
Use this only while reproducing the issue.
🔗 Services That Commonly Use SAML
When troubleshooting, always combine samld with the actual service daemon:
🔒 sslvpn → SSL VPN with SAML
🔐 iked → IPsec VPN with SAML
🌐 wad → Web-based authentication (portals, proxy)
☁ cw-acd → Cloud access / ZTNA related features
SAML alone is not enough — you must see who consumes it.
🧪 SSL VPN + SAML — Recommended Debug Sequence
Use this exact order (this is exam- and TAC-grade):
1️⃣ Enable timestamps
diagnose debug console timestamp enable
2️⃣ Enable SAML daemon debug
diagnose debug application samld -1
3️⃣ Enable SSL VPN daemon debug
diagnose debug application sslvpn -1
4️⃣ Start debugging
diagnose debug enable
➡ Now reproduce the login attempt in the browser.
🔍 What to Look for in samld Output
Focus on these keywords:
AuthnRequest sent → FortiGate → IdP
Response received → IdP → FortiGate
Signature verification → cert / metadata issues
Assertion valid / invalid
Attribute mapping (username, groups)
Role mapping result
If assertion is valid but access fails → problem is NOT SAML, it’s policy / group mapping.
🚨 Common Failure Patterns
❌ No response from IdP
→ Wrong IdP URL / firewall / DNS
❌ Signature validation failed
→ Wrong IdP certificate / metadata mismatch
❌ User authenticated but denied access
→ Group / attribute mapping issue
❌ Infinite redirect loop
→ SP URL / ACS / Entity ID mismatch
🧹 Stop Debugging (IMPORTANT)
Always stop debugs after testing:
```
diagnose debug disable
diagnose debug reset
```
Leaving debugs on = performance impact.

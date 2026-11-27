---
topic: "FortiGate as SAML SP and as SAML IdP"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate as SAML SP and as SAML IdP

★ What It Means: FortiGate as SAML SP and as SAML IdP
🔐 FortiGate as SAML SP (Service Provider)
✔ FortiGate does NOT authenticate users itself
✔ FortiGate trusts an external IdP
✔ FortiGate consumes SAML assertions
Typical use cases:
SSL VPN login via Azure AD / Okta / ADFS
FortiManager / FortiAnalyzer SSO
Admin login using enterprise IdP
Flow:
1️⃣ User connects to FortiGate
2️⃣ FortiGate redirects user to IdP
3️⃣ IdP authenticates user
4️⃣ IdP sends SAML assertion to FortiGate
5️⃣ FortiGate grants access
👉 This is the most common deployment
🆔 FortiGate as SAML IdP (Identity Provider)
✔ FortiGate authenticates users itself
✔ Uses local users, LDAP, or RADIUS
✔ FortiGate issues SAML assertions to other apps
Typical use cases:
Internal web apps behind FortiGate
Legacy apps that support SAML but not modern IdPs
Centralized auth for small environments
Flow:
1️⃣ User accesses an application
2️⃣ App redirects user to FortiGate
3️⃣ FortiGate authenticates user
4️⃣ FortiGate sends SAML assertion to the app
5️⃣ App grants access
👉 Less common, but fully supported
🔁 Key Difference (Easy to Remember)
✔ SP = consumes assertions
✔ IdP = issues assertions
⚖ Side-by-Side Summary
✔ FortiGate as SP
Trusts Azure AD / Okta / ADFS
Used for VPN & admin access
Enterprise SSO
✔ FortiGate as IdP
Uses local / LDAP / RADIUS users
Issues SAML to apps
Smaller or internal deployments
🎯 Exam One-Liners
<!-- img-text:1 -->
Final Comparison Table (All Vendors)

| Vendor | SAML SP | SAML IdP | Notes |
|---|---|---|---|
| FortiGate | Yes | Yes | Flexible firewall-as-IdP |
| Cisco FTD | Yes | No | SP only |
| Palo Alto | Yes | No | SP only |
| Check Point | Yes | No | SP only |
| Zscaler | Yes | No | Cloud SP only |
| F5 BIG-IP APM | Yes | Yes | Full IdP & SP |
<!-- /img-text:1 -->
✔ As a SAML SP, FortiGate relies on an external IdP for authentication.
✔ As a SAML IdP, FortiGate authenticates users and issues SAML assertions to service providers.

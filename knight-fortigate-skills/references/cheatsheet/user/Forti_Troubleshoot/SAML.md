---
topic: "SAML"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SAML

★ SAML (Security Assertion Markup Language) — Cheat Sheet
🔐 What is SAML?
SAML is an open standard used to exchange authentication information between an Identity Provider (IdP) and a Service Provider (SP).
Goal: Single Sign-On (SSO)
👤 IdP — Identity Provider
✔ Authenticates the user
✔ Stores credentials
✔ Issues the SAML assertion
Examples: Azure AD, Okta, ADFS, Ping
🖥 SP — Service Provider
✔ The application being accessed
✔ Trusts the IdP
✔ Consumes the SAML assertion
Examples: FortiGate SSL VPN, FortiManager, SaaS apps
📜 Assertion
✔ Digitally signed XML document
✔ Proves user identity
✔ Sent from IdP → SP
Contains:
User identity
Authentication status
Optional group/role attributes
🔄 SAML Protocol
✔ Defines how SAML messages are exchanged
✔ Controls request/response flow
✔ Ensures trust and security
Examples:
Authentication Request
Authentication Response
🔗 Bindings
✔ Define how SAML messages are transported
✔ Use standard web protocols
Common bindings:
HTTP Redirect
HTTP POST (most common)
HTTP Artifact
⚙ How SAML Works (Quick Flow)
1️⃣ User requests access to SP
2️⃣ SP redirects user to IdP
3️⃣ IdP authenticates user
4️⃣ IdP sends SAML Assertion
5️⃣ SP grants access
🎯 Key Exam One-Liners
✔ IdP authenticates users; SP provides services
✔ Assertion is the proof of authentication
✔ Bindings define message transport
✔ SAML enables SSO without sharing passwords

---
topic: "Server Certificate SNI Check"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Server Certificate SNI Check

🔐 What is the Server Certificate SNI Check?
When a client initiates an HTTPS connection, it includes an SNI (Server Name Indication) in the TLS Client Hello packet. This SNI reveals which hostname the client wants to connect to — even before encryption begins.
The server responds with a certificate that includes:
CN (Common Name)
and/or SAN (Subject Alternative Name)
👉 FortiGate uses this SNI info to compare against the server’s certificate — this protects against:
Spoofed sites
Shared certificates for multiple domains
<!-- img-text:1 -->
Menu Options & Meanings

| Option | Behavior | When to Use | Example |
|---|---|---|---|
| Enable | If SNI ≠ CN/SAN: allow connection, but do filtering using CN/SAN in certificate | Default/balanced mode | SNI: `example.com`, cert CN: `cdn.example.net` → allow |
| Strict | If SNI ≠ CN/SAN: **block connection** immediately | High-security environments (e.g., finance, healthcare) | Prevents connection to spoofed or misleading domains |
| Disable | Do **not** compare SNI and CN/SAN | For troubleshooting or legacy apps that behave strangely | No validation — reduces inspection quality |
<!-- /img-text:1 -->
Phishing attempts using mismatched hostnames

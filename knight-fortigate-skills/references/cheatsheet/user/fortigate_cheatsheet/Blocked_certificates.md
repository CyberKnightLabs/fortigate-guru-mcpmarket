---
topic: "Blocked certificates"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Blocked certificates

What is “Blocked certificates” in SSL Inspection?
Botnet C&C (Command and Control) refers to a known list of malicious SSL/TLS servers used by malware for:
Receiving commands
Exfiltrating data
Establishing persistence
The FortiGuard Botnet database includes fingerprints of SSL certificates used by known C&C servers, often identified via:
SNI (Server Name Indication)
Certificate CN/SAN
JA3 fingerprinting
Destination IP/domain
🔐 Why It Appears in the SSL Profile
When Full SSL Inspection is enabled, FortiGate can:
Decrypt SSL traffic
Compare the server certificate or connection fingerprint against the FortiGuard Botnet C&C list
If a match is found, it can block the session
The message "Version 0.00000" suggests:
The botnet signature DB is either not updated or not included in your current license
You may need a valid FortiGuard Security Service license (UTP/ENT) for live updates

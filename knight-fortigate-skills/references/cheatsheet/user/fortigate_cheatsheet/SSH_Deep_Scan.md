---
topic: "SSH Deep Scan"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SSH Deep Scan

SSH Deep Scan - What It Does
When enabled, FortiGate performs deep inspection on SSH traffic by:
Intercepting and decrypting the SSH session (like MITM).
Allowing FortiGate to apply security profiles (like antivirus, DLP, application control) inside the SSH tunnel.
Rebuilding the SSH session using its own keys and certificates.
🛡️ When to Enable:
You're concerned about malicious activity or file transfers via SCP or SFTP over SSH.
You want to block tunneling applications using SSH.
⚠️ Clients will get a certificate warning unless FortiGate’s SSH certificate is trusted by them.
🔐 When Disabled:
FortiGate only monitors SSH handshake and allows/block based on IP, port, or policy.
No visibility into SSH payload (no deep inspection of SFTP, SCP, shell commands).
Less resource-intensive and no need to deal with cert warnings

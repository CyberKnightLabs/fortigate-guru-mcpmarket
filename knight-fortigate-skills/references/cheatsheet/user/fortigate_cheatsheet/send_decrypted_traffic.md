---
topic: "send decrypted traffic"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# send decrypted traffic

What is
Decrypt Mirror
in FortiGate?
When SSL/SSH Inspection (aka full inspection) is enabled, FortiGate decrypts and inspects HTTPS traffic between client and server.
✅ Decrypt Mirror lets FortiGate make a copy of this decrypted traffic and send it to another system (like a security probe or DLP device) for passive analysis.
<!-- img-text:1 -->
Diagram: "Client PC" connects to "FortiGate" on "port1"; FortiGate connects to "HTTPS Server" on "port2"; FortiGate "port3, 4, 5" connect to a "Mirrored Network" (group of computers).
<!-- /img-text:1 -->
<!-- img-text:2 -->
GUI screenshot: dialog "Edit Decrypted Traffic Mirror"
- Name: SSL-mirror
- Destination MAC: ff:ff:ff:ff:ff:ff (low resolution)
- Decrypted Traffic Type: SSL (selected) / SSH
- Decrypted Traffic Source: Client (selected) / Server / Both
- Interface: port3
- Buttons: OK, Cancel
<!-- /img-text:2 -->

---
topic: "how to see a nat in cli"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# how to see a nat in cli

Use this command to list sessions matching the external IP (10.91.10.91) or internal server IP (192.168.90.10):
```
diagnose sys session list | grep  10.91.10.91
```
this is the output:
hook=pre dir=org act=dnat 10.31.11.10:59511->10.91.10.91:7443(192.168.90.10:3389)
how you interprete the output:
hook=pre: This is the incoming packet before any NAT is applied.
dir=org: Original direction (from source to destination).
act=dnat: Destination NAT is applied.
10.31.11.10:59511 → external client IP and source port.
10.91.10.91:7443 → your VIP public IP and port.
(192.168.90.10:3389) → mapped to your internal server and RDP port.
✔️ This confirms DNAT (VIP) is working: external RDP requests are correctly redirected.
hook=post dir=reply act=snat 192.168.90.10:3389->10.31.11.10:59511(10.91.10.91:7443)
hook=post: Response packet on its way back to the client.
dir=reply: Return traffic direction.
act=snat: Source NAT is applied.
192.168.90.10:3389 → internal server's actual source IP and port.
10.31.11.10:59511 → external client's destination IP and port.
(10.91.10.91:7443) → FortiGate replaces the source IP with VIP address so return traffic matches connection.
✔️ This confirms SNAT is also correctly applied so the reply looks like it came from 10.91.10.91:7443.

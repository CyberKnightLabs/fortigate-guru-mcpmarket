---
topic: "nat cli"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# nat cli

Understanding "NAT Table" in FortiGate
👉 FortiGate does not maintain a separate NAT table like a traditional Linux firewall (iptables).
Instead:
NAT mappings are stored inside the session table (session list)
Every active session includes NAT information:
Original Source IP/Port
Translated Source IP/Port
Original Destination IP/Port
Translated Destination IP/Port
✅ So to view NAT, you inspect active sessions in detail.
📚 1. CLI Commands to View NAT in FortiGate
✅ Basic session list:
<!-- img-text:1 -->
| Field | Meaning |
|---|---|
| `proto` | Protocol (6 = TCP, 17 = UDP, etc.) |
| `duration` | How long session has been active |
| `expire` | When session will timeout |
| `flag` | Session flags (SNAT, DNAT, etc.) |
| `src` | Original source IP:port |
| `dst` | Original destination IP:port |
| `natt` | NAT information |
| `->` (arrow) | Shows NAT translations |
<!-- /img-text:1 -->
```
diagnose sys session list
```
<!-- img-text:2 -->
If you want to troubleshoot a NAT issue for client `192.168.10.10`, you would do:
```
diagnose sys session filter src 192.168.10.10
diagnose sys session list
```
Output:
```
id=10001 proto=6 (TCP) duration=15 expire=3599
src=192.168.10.10:55000
dst=8.8.8.8:53
natt src=203.0.113.5:55000
flag=SNAT
policyid=10
```
<!-- /img-text:2 -->

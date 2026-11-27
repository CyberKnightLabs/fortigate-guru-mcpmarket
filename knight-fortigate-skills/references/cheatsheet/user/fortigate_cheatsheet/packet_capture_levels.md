---
topic: "packet capture levels!"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# packet capture levels!

✅ Level 1
```
diagnose sniffer packet any 'port 541' 1
```
Shows only a brief summary:
10.71.10.76.14862 -> 10.71.10.80.541: syn
No payload data, just:
source/destination IP and ports
packet type (e.g. SYN, ACK)
packet length
✅ Level 2
```
diagnose sniffer packet any 'port 541' 2
```
Adds a bit more detail:
Ethernet header info
some protocol fields
…but still no packet payload.
✅ Level 3
```
diagnose sniffer packet any 'port 541' 3
```
includes:
packet headers (IP, TCP, etc.)
detailed protocol fields
still does NOT show payload
Useful for deep protocol analysis without dumping sensitive data.
✅ Level 4
```
diagnose sniffer packet any 'port 541' 4
```
The maximum level. Shows:
Everything from Level 3
Full packet payload (the actual data being sent)
So you see:
PSH+ACK len=234
0000 17 03 03 00 e5 bb c5 ...
<!-- img-text:1 -->
Quick summary:

| Level | What You See |
|---|---|
| 1 | Basic summary (IPs, ports, flags) |
| 2 | More headers, still no payload |
| 3 | Detailed protocol info, no payload |
| 4 | **Full packet payload** (entire contents) |
<!-- /img-text:1 -->

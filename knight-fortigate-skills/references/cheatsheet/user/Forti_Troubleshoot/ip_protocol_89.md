---
topic: "ip protocol 89"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ip protocol 89

Lesson — What Is IP Protocol 89
1. Short answer (exam-ready)
IP protocol 89 is OSPF (Open Shortest Path First).
It identifies OSPF packets at Layer 3, just like:
TCP = protocol 6
UDP = protocol 17
OSPF uses IP protocol 89.
2. Why OSPF needs its own IP protocol number
OSPF is not:
TCP
UDP
Instead, OSPF runs directly on top of IP.
Reasons:
Faster processing
Reliable neighbor discovery
Efficient multicast handling
No need for ports
That is why you will never see TCP/UDP ports for OSPF.
3. Where IP protocol 89 is used
IP protocol 89 is used for all OSPF packet types:
Hello
Database Description (DBD)
Link State Request (LSR)
Link State Update (LSU)
Link State Acknowledgment (LSAck)
If OSPF adjacency fails, protocol 89 must be allowed.
4. Multicast addresses used with protocol 89
OSPF packets (protocol 89) are commonly sent to:
<!-- img-text:1 -->
| Address | Purpose |
|---|---|
| 224.0.0.5 | All OSPF routers |
| 224.0.0.6 | All DR/BDR routers |
<!-- /img-text:1 -->

---
topic: "diagnose ospf authetication"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# diagnose ospf authetication

Why these answers are correct (based on Fortinet behavior)
Key evidence from the debug
```
OSPF: RECV[Hello] ...
OSPF: AuType 0
...
OSPF: RECV[Hello] ... Authentication type
```
Interpretation using Fortinet documentation
AuType 0 means Null authentication (no authentication)
The second debug line explicitly indicates an authentication type issue
This means:
One side is sending authenticated OSPF hellos
The other side is sending unauthenticated hellos
According to Fortinet OSPF requirements:
OSPF neighbors must have identical authentication settings (type + key).
Any mismatch prevents adjacency formation.
This is documented in Fortinet NSE study guides and OSPF troubleshooting sections

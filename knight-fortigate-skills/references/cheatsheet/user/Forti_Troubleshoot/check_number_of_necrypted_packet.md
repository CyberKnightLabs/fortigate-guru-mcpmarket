---
topic: "check number of necrypted packet."
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# check number of necrypted packet.

<!-- img-text:1 -->
```
# diagnose vpn ipsec status
All ipsec crypto devices in use:
NPU Host Offloading:
    Encryption (encrypted/decrypted)
        null            : 896         896
        des             : 0           0
        3des            : 14          14
        aes             : 0           0
        aes-gcm         : 3           3
        aria            : 0           0
        seed            : 0           0
---omitted---
SOFTWARE:
    Encryption (encrypted/decrypted)
        null            : 0           0
        des             : 0           0
        3des            : 0           0
        aes             : 0           0
        aes-gcm         : 0           0
---omitted---
```
Callout (pointing to the highlighted NPU counters): "Number of packets encrypted/decrypted by software and hardware. `npX` = Network processor acceleration. `Software` = No hardware acceleration"
<!-- /img-text:1 -->

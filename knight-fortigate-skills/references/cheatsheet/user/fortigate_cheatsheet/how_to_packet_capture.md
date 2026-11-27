---
topic: "how to packet capture"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# how to packet capture

```
diagnose debug reset
diagnose debug enable
diagnose debug console timestamp enable
diagnose debug application cmdb 255
diagnose sniffer packet any 'port 541' 4
```

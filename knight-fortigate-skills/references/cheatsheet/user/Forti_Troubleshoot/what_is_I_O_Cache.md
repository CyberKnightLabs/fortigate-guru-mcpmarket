---
topic: "what is I:O Cache"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# what is I:O Cache

🎯 What is System I/O Cache?
System I/O cache is kernel memory used to accelerate disk and flash I/O operations by caching frequently accessed data in RAM.
It reduces slow disk access by serving reads/writes from memory whenever possible.
⚡ Why System I/O Cache Exists
System I/O cache improves performance for features that are disk-intensive:
📝 Logging (local disk / flash)
🌍 WAN Optimization
🌐 Explicit Proxy
📂 Other services relying on filesystem access
Without I/O cache, every read/write would hit disk → much slower.

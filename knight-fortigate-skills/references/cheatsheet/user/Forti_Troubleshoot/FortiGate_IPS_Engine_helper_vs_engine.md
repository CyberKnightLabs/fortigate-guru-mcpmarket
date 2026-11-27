---
topic: "FortiGate IPS Engine helper vs engine"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate IPS Engine helper vs engine

🔐 FortiGate IPS Engine — Cheat Sheet
🧠 Core IPS Processes
FortiGate IPS relies on two main daemons:
1️⃣ ipsengine
Performs deep packet inspection
Matches traffic against IPS signatures
Identifies application / protocol behavior
CPU-intensive when traffic volume or “Any” protocol mapping is used
2️⃣ ipshelper
Executes shared actions (block, reset, quarantine)
Shares results across security engines (IPS, AV, App Control)
Reduces duplicated processing and overall system load
Think of it as:
ipsengine = detection
ipshelper = action coordinator

---
topic: "FortiGate Auxiliary Session"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate Auxiliary Session

🧠 FortiGate Auxiliary Session — Easy Explanation & Cheat Sheet
🔹 The Core Problem It Solves
ECMP / asymmetric routing causes packets of the same session to arrive on different interfaces.
Without help:
FortiGate would see those packets as new or invalid
Traffic would be sent to CPU
NPU offloading breaks
Performance drops
🔹 What Is an Auxiliary Session?
An auxiliary session is a backup session entry created when traffic for the same flow uses multiple paths/interfaces.
Instead of breaking the session:
FortiGate creates extra session mappings
All paths remain valid
Sessions can still be offloaded to NPU
🔹 One-Sentence Definition (Exam Gold)
Auxiliary session allows FortiGate to handle ECMP and asymmetric traffic while keeping NPU offloading enabled.
🔹 Simple Analogy
Think of a main session as the primary lane
Auxiliary sessions are side lanes that still belong to the same highway
All lanes:
Go to the same destination
Share the same security decision
Stay fast (NPU-accelerated)
🔹 What Happens Step-by-Step (Your Diagram Explained)
Packet Flow Example
1️⃣ Packet 1 (port1 → port3)
➡️ Creates the Main Session
2️⃣ Packet 2 (port4 → port1)
➡️ Different path → Auxiliary Session 1
3️⃣ Packet 3 (port1 → port4)
➡️ Matches Auxiliary Session 1
4️⃣ Packet 4 (port2 → port3)
➡️ New path → Auxiliary Session 2
5️⃣ Packet 6 (port4 → port2)
➡️ New path → Auxiliary Session 3
8️⃣ Packet 8 (port3 → port1)
➡️ Back to original → Main Session
👉 Result: One flow, multiple paths, zero drops
<!-- img-text:1 -->
| Session Type | Purpose |
|---|---|
| Main session | Original forward path |
| Auxiliary sessions | Alternative return/forward paths |
<!-- /img-text:1 -->
🔹 How Many Sessions Exist?
|  |
|---|
🔹 Why It Matters (Very Important)
Without Auxiliary Session ❌
Asymmetric traffic
Session mismatch
CPU spikes
NPU offload disabled
Poor performance
With Auxiliary Session ✅
ECMP works
Asymmetric routing works
NPU offloading preserved
High throughput
🔹 When Should You Enable It?
Enable auxiliary-session when you have:
ECMP routing
SD-WAN
Multiple upstream routers
Asymmetric return paths
High-performance firewalls (NP6 / NP7)
🔹 CLI Configuration
<!-- img-text:2 -->
Diagram: Client -- Router -- FortiGate -- Router -- Server. The client-side router connects to FortiGate "port1" and "port2"; the server-side router connects to FortiGate "port3" and "port4". Below, a packet sequence (arrows left = client side, right = server side) with the session each packet uses:

| Packet | Session |
|---|---|
| Packet 1 from port1 to port3 | Main Session |
| Packet 2 from port4 to port1 | Auxiliary Session 1 |
| Packet 3 from port1 to port4 | Auxiliary Session 1 |
| Packet 4 from port2 to port3 | Auxiliary Session 2 |
| Packet 5 from port3 to port2 | Auxiliary Session 2 |
| Packet 6 from port4 to port2 | Auxiliary Session 3 |
| Packet 7 from port2 to port4 | Auxiliary Session 3 |
| Packet 8 from port3 to port1 | Main Session |
<!-- /img-text:2 -->
```
config system settings set auxiliary-session enable end
```

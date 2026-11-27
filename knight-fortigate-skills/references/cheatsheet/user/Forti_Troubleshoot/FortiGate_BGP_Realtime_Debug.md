---
topic: "FortiGate BGP Realtime Debug"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate BGP Realtime Debug

📘 FortiGate BGP REAL-TIME DEBUG — CHEAT SHEET
⚠️ First: When to Use Debug
Use real-time BGP debug only when:
Event logs + get router info bgp … are not sufficient
You need to see live FSM transitions, OPEN errors, or capability negotiation
❗ Debug is CPU-intensive. Always disable it after use.
✅ Enable BGP Real-Time Debug (Step by Step)
1️⃣ Enable BGP debug categories
```
diagnose ip router bgp all enable
```
✔ Turns on all BGP debug modules (FSM, messages, updates)
2️⃣ Set verbosity level
```
diagnose ip router bgp level info
```
✔ info = readable, safe default
(Do NOT start with debug unless asked by TAC)
3️⃣ Start debug output
```
diagnose debug enable
```
✔ Output appears live in CLI
🧯 Disable BGP Debug (MANDATORY)
Always stop debug in reverse order:
1️⃣ Disable BGP debug modules
```
diagnose ip router bgp all disable
```
2️⃣ Reset debug level
```
diagnose ip router bgp level none
```
3️⃣ Stop debug engine
```
diagnose debug disable
```

---
topic: "FortiGate RADIUS sniff"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate RADIUS sniff

★ FortiGate RADIUS Debug — Sniffer Tool Cheat Sheet
🕵️ Purpose
Capture RADIUS authentication and accounting traffic between FortiGate and the RADIUS server.
▶ Sniff RADIUS Authentication Traffic
🔐 UDP port 1812
```
diagnose sniffer packet any "port 1812" 3
```
✔ Captures:
Access-Request
Access-Accept
Access-Reject
▶ Sniff RADIUS Accounting Traffic
📊 UDP port 1813
```
diagnose sniffer packet any "port 1813" 3
```
✔ Captures:
Accounting-Start
Accounting-Stop
Interim-Update
▶ What the Command Means
🧠 any
→ All interfaces
🧠 "port 1812" / "port 1813"
→ RADIUS traffic filter
🧠 3
→ Readable verbosity level
▶ When to Use RADIUS Sniffer
✔ diagnose test authserver radius fails
✔ No response from RADIUS server
✔ Suspected network / firewall issue
✔ Need to confirm packets reach the server
▶ What You Will See
📤 FortiGate → RADIUS
→ Access-Request
📥 RADIUS → FortiGate
→ Access-Accept / Reject
❌ No response → network or shared secret issue
▶ Important Limitations
⚠ RADIUS payload is encrypted
⚠ Sniffer shows packet flow, not credentials
⚠ Use fnbamd debug for logic errors
▶ Stop the Sniffer
🛑 Press Ctrl + C
▶ Best Practice Debug Order
1️⃣ diagnose test authserver radius
2️⃣ diagnose debug application fnbamd -1
3️⃣ diagnose sniffer packet any "port 1812" 3

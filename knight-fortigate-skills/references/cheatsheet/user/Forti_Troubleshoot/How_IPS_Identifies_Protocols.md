---
topic: "How IPS Identifies Protocols"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# How IPS Identifies Protocols

🔍 How IPS Identifies Protocols (Very Important for Troubleshooting)
IPS does NOT rely only on port numbers.
It uses:
Payload inspection
Session behavior
Protocol heuristics
This is why IPS can detect:
HTTP on port 8080
FTP over non-standard ports
Malware tunneled inside allowed ports
⚙️ Protocol Options (Policy-Level Control)
📍 Path:
Policy & Objects → Protocol Options
Key Concepts:
🔹 Specify
You explicitly define the port
Example: HTTP = 80
✅ Lower CPU usage
❌ Misses protocols on non-standard ports
🔹 Any (Important)
IPS inspects ALL destination ports
Determines protocol by traffic behavior
✅ Best detection accuracy
❌ Higher CPU usage
⚠️ Using Any for multiple protocols (HTTP, SMTP, FTP, etc.) significantly increases IPS CPU load.
<!-- img-text:1 -->
How Policy Inspection Mode Affects IPS

| Inspection Mode | IPS Behavior |
|---|---|
| Flow-based | Fast, signature-based, limited protocol decoding |
| Proxy-based | Full protocol awareness, deeper inspection |

> IPS protocol detection is **stronger and more accurate in proxy mode**.
<!-- /img-text:1 -->
🧪 Troubleshooting Tips (IPS-Specific)
High CPU on ipsengine → check Protocol Options = Any
False positives → verify protocol mapping
Missed detections → traffic may be:
Encrypted without deep SSL inspection
Using non-standard ports without “Any”
🧠 Mental Model (Exam + Real World)
Port ≠ Protocol
IPS decides what the traffic really is
“Any” = smarter detection, higher cost
ipsengine detects → ipshelper enforces

---
topic: "Antivirus — Order of Operations"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Antivirus — Order of Operations

🛡️ FortiGate Antivirus — Order of Operations (Cheat Sheet)
➡️ Processing Flow (in order)
Virus Scan → Grayware Scan → Machine-Learning Detection
1️⃣ Virus Scan (Signature-based)
What it does
Matches files against known malware signatures
Uses FortiGuard AV definition databases
Key points
Fastest and lowest CPU cost
High confidence detection
Stops processing immediately if malware is found
Best for
Known viruses, trojans, worms
2️⃣ Grayware Scan (PUA / PUP)
What it does
Detects potentially unwanted applications
Examples: adware, spyware, toolbars, miners
Key points
Not always strictly “malicious”
Action depends on AV profile (block / monitor)
Best for
Reducing risk and user exposure
Enterprise hygiene controls
3️⃣ Machine-Learning Detection (AI-based)
What it does
Behavioral and structural analysis
Detects unknown / zero-day malware
Key points
Highest CPU and memory cost
Used only if previous scans did not match
Can detect polymorphic and evasive threats
Best for
Zero-day threats
Advanced malware not yet in signature DB
🧠 Important Operational Rules
🔁 Sequential processing
→ Each stage runs only if the previous stage did not block
⛔ First match wins
→ If malware is detected at any stage, the file is blocked immediately
⚖️ Performance vs Security balance
→ Signatures first (fast), ML

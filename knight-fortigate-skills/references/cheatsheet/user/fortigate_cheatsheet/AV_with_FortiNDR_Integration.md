---
topic: "AV with FortiNDR Integration"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# AV with FortiNDR Integration

🧠 FortiNDR Integration — Instructor Notes
NDR = Network Detection & Response, Fortinet's AI-driven backend analyzer.
🔹 When a file or traffic is suspicious:
FortiGate sends it to FortiNDR
FortiNDR:
Performs advanced sandboxing
Leverages machine learning and behavioral analysis
Provides detailed forensic reporting
🔹 Teaching Example:
If a user receives an email attachment that evades initial AV scan, FortiGate (proxy-based AV profile) sends it to FortiNDR. There, the file is executed in a sandbox, behaviors are analyzed, and if malicious, automated response actions are triggered (e.g., block IP, alert admin, add to blocklist).
💡 Admin Guide Reference:
FortiOS 7.6.2 Admin Guide, Section 38.6 FortiNDR Inspection, details how to enable NDR and integrate it with proxy AV profiles.

---
topic: "what is Automation Stitches?"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# what is Automation Stitches?

🤖 Automation Stitches — Cheat Sheet (Security Fabric)
🧩 What Is an Automation Stitch?
🪡 Automation Stitch = an IF → THEN logic engine inside the Security Fabric
It allows FortiGate to:
Detect a security event
Automatically react
Do it faster than any human
🎯 Goal: Reduce response time to security events
🏗️ Where Automation Stitches Live
📍 Configured ONLY on the Fabric Root FortiGate
Important:
You cannot create or edit stitches on downstream FortiGates
Root FortiGate monitors events across the entire Security Fabric
➡️ Central brain, distributed enforcement
🌐 What Can Be Monitored?
👀 Events from the entire Security Fabric, including:
Downstream FortiGates
Fabric-connected devices
System, security, and authentication events
💡 Even though configured on the root, visibility is fabric-wide
🧠 Core Building Blocks
⚡ Trigger
🧨 An event that starts the automation
Examples:
Failed admin login
IPS signature hit
Malware detection
VPN tunnel down
Fabric device offline
👉 Think: “WHEN something happens…”
🛠️ Action
🔧 The automatic response executed after the trigger
Examples:
Send email
Send webhook
Quarantine endpoint
Add IP to block list
Run CLI script
👉 Think: “…DO this immediately”

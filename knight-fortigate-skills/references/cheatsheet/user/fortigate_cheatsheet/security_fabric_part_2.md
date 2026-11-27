---
topic: "security fabric part 2"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# security fabric part 2

1. Do we need a specific interface dedicated for Security Fabric?
No, you don’t need a dedicated interface — but you must enable "Security Fabric Connection" on whichever interfaces connect FortiGates together or to FortiAnalyzer, FortiManager, etc.
✅ Interface Requirements:
Any interface used for Fabric communication (like between root and downstream FortiGates) must have:
Administrative Access → ✔️ Security Fabric Connection
Usually also enable PING, HTTPS, FGFM (FortiGate Management Protocol)
It does not need to be a separate physical port. You can use:
LAN interface
VLAN subinterface
Direct point-to-point link
Even overlay IPsec (though not ideal for real-time sync)
🧠 Best practice: Use a dedicated zone or VLAN if you want traffic separation, but it’s not mandatory.
🔹 2. How automatic is the protection from FortiAnalyzer, FortiDeceptor, FortiNAC, and FortiGate?
The level of automation depends on what you configure, but many built-in actions are already supported out-of-the-box when devices are connected through the Fabric.
✅ Built-in / Predefined Automation (Out-of-the-box):
FortiAnalyzer + FortiGate
Can push IOC events to FortiGate
FortiGate can auto-quarantine IPs, block hashes, or trigger automation stitches based on those events
FortiDeceptor
When an attacker touches a honeypot decoy:
It alerts FortiAnalyzer or FortiGate
FortiGate can auto-tag the attacker IP
FortiClient EMS or FortiNAC can quarantine the endpoint
You don’t need to script this manually — it’s available via default event triggers
FortiNAC
Monitors network activity and dynamically assigns VLANs, ACLs, or blocks ports
Can receive device risk tags from FortiAnalyzer/FortiEDR/FortiGate
Based on pre-configured policies (e.g., "If device risk = high → move to quarantine VLAN")
FortiClient EMS
Can auto-quarantine the host if it receives risk tags
Integrated with FortiAnalyzer, Fabric, or FortiGate ZTNA tags
🛠️ Can You Customize More?
Absolutely — you can build custom automation stitches.

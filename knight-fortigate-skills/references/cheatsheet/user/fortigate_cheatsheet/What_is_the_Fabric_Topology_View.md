---
topic: "What is the Fabric Topology View"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What is the Fabric Topology View

What is the Fabric Topology View?
It’s a visual, interactive map of your entire Fortinet Security Fabric (all your interconnected FortiGates, FortiAnalyzers, FortiSwitches, etc.).
Shows both physical and logical relationships (who’s connected to whom, via what path, with real-time status).
Lets you right-click any device to drill down for configuration, traffic, or security recommendations.
🛠️ Where to Find It
Go to:
Fabric View > Physical Topology
or
Fabric View > Logical Topology
Shortcut:
In Device Manager, right-click a device or fabric group, choose Fabric Topology for a focused view.
🗺️ What Does It Show You?
Overall Structure
See all your devices, how they’re connected (fabric root, downstream, upstream, FortiAnalyzer, etc.).
Map includes physical (real connections) and logical (fabric membership/policy) links.
Device Traffic
Visualize real-time or historical traffic:
Metrics like Bytes Sent/Received per link.
Quickly identify bottlenecks or unusual activity.
Security Posture (Shortcuts)
Click a device in the map to see:
Security recommendations (direct link to Security Fabric Rating for that device!)
Critical risks and status (e.g., warnings, config drift, out-of-date firmware).
Color-coded/numbered indicators make it easy to spot problems fast.
Topology Drilldown
Click any connection or node for details.
Example: From Local-FortiGate ➔ ISFW ➔ FortiAnalyzer, see the traffic, config, and risk status on each link/device.
🔎 Why is this Important?
Troubleshooting:
Visually identify which device or link is having issues, or where a security misconfiguration is hiding.
Security Hardening:
Find at a glance which segments are missing security controls or are out of compliance.
Network Documentation:
Use the map as living documentation for audits or onboarding new team members.
Proactive Ops:
Use shortcuts to jump directly to hardening tasks or see if updates are needed anywhere in the fabric.
<!-- img-text:1 -->
📝 Cheat Sheet Table

| Feature | What You See | Why It's Useful |
|---|---|---|
| Physical Topology | Actual device/interface layout | Troubleshoot, visualize real network |
| Logical Topology | Policy/fabric membership structure | Audit, segment, see security coverage |
| Device Traffic Metrics | Bytes, flows, errors per link/device | Pinpoint bottlenecks/attacks/anomalies |
| Security Shortcuts | One-click to recommendations/risks | Fastest path to harden & fix problems |
| Drilldown/Right-click | Device config & status | Make changes or deep-dive instantly |
<!-- /img-text:1 -->

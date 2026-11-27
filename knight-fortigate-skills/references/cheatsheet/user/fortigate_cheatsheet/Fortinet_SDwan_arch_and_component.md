---
topic: "Fortinet SDwan arch and component"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Fortinet SDwan arch and component

Fortinet SD-WAN Components and Architecture
Fortinet SD-WAN consists of several key building blocks that work together to enable dynamic and intelligent routing. Here's a breakdown of each:
✅ 1. SD-WAN Zones
These are logical groupings of WAN interfaces. You define a zone like virtual-wan-link, and add physical interfaces (e.g., wan1, wan2) into it. This zone is then referenced in policies.
🔹 Think of this like bundling multiple internet connections into a single logical pipe.
✅ 2. SD-WAN Members
Each member is a physical interface (like wan1, wan2) or a VPN tunnel that participates in the SD-WAN.
Each member has:
An interface
A gateway IP
A priority and cost
A health check associated with it (optional)
✅ 3. Performance SLA / Health Checks
FortiGate actively measures:
Latency
Jitter
Packet loss
You define SLA targets (e.g., "latency must be < 100ms") and FortiGate checks if the interface meets the criteria. If not, it chooses a better path.
✅ 4. SD-WAN Rules (Policy-Based or Performance-Based)
These rules define how traffic is routed across members:
Match traffic by application, source/destination, or port
Route it based on:
Best link (lowest latency/jitter/loss)
Specific interface
Manual priority
✅ 5. Centralized Management (Optional)
FortiManager: for managing SD-WAN across multiple FortiGates
FortiAnalyzer: for visualizing performance and traffic analytics
FortiMonitor: for deeper network and application insights
<!-- img-text:1 -->
```
[ LAN ]
   |
[FortiGate]
   |   \
[WAN1] [WAN2]     → These are SD-WAN Members
   \   /
 [Virtual-WAN-Link]  → Logical SD-WAN Zone
     |
 [SD-WAN Rules]      → Define how traffic is routed
```
<!-- /img-text:1 -->
🔸 Visual Summary (Text-Based):

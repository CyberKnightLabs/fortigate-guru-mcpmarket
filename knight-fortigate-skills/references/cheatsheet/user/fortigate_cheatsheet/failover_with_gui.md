---
topic: "failover with gui"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# failover with gui

✅ 1. Device Failover (Heartbeat monitoring)
GUI Path:
System > HA
```
Set Mode: Active-Passive or Active-Active
Set Group name, Group ID, Session Sync
```
Under Heartbeat interfaces, choose interfaces and priorities
⏱ Note: Heartbeat interval and threshold is CLI-only.
✅ 2. Link Failover
GUI Path:
System > HA > Monitored Interfaces
Click Edit on the HA cluster
In Monitored Interfaces, select the ports (e.g., port1, port2)
This enables interface-based failover if a link goes down.
✅ 3. Remote Link Failover (Ping server monitoring)
GUI Path:
Network > Performance SLA (or Network > SD-WAN in newer versions)
Create a Link Health Monitor:
Source Interface: WAN1
Destination: 8.8.8.8, 4.2.2.2
Configure thresholds and intervals
⚠️ HA Penalty & Flip Timeout:
These are not configurable via GUI — use CLI.
✅ 4. Memory-Based Failover
Not available via GUI — must be configured in CLI.
✅ 5. SSD Failover
Not available via GUI — must be configured in CLI.
✅ Enable Session Synchronization
GUI Path:
System > HA > Session Pickup
Enable Session Pickup checkbox

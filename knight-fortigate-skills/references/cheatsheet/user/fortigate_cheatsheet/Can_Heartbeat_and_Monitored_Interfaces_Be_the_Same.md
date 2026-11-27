---
topic: "Can Heartbeat and Monitored Interfaces Be the Same"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Can Heartbeat and Monitored Interfaces Be the Same

Can Heartbeat and Monitored Interfaces Be the Same?
No — Not recommended and not supported.
Fortinet Best Practice:
Never use a heartbeat interface as a monitored interface.
Why?
Heartbeat interfaces carry sensitive sync traffic (e.g., configuration, session tables).
If monitored and the link flaps briefly, it can trigger unwanted failovers even though HA sync is fine.
Fortinet specifically warns against monitoring heartbeat interfaces to avoid false positives in failover detection.
🔌 Can You Use the OOB (Out-of-Band) Management Port?
For Heartbeat? ❌ No
The mgmt interface (OOB) is not supported for heartbeat traffic.
Heartbeat must use physical data ports only.
For Monitored Interface? ✅ Technically yes, but not advised
While it might technically allow it, monitoring the OOB port has no value, since it doesn’t carry data traffic.
Monitoring should be limited to data plane interfaces critical for traffic (e.g., WAN, internal).
<!-- img-text:1 -->
✅ Best Practice Summary

| Purpose | Interface Type | Recommendation |
|---|---|---|
| Heartbeat | Data port (physical) | Yes, use two |
| Monitored Interface | Data traffic ports | Yes, critical paths |
| Heartbeat as Monitor | ❌ Not supported | **Avoid completely** |
| OOB port for Heartbeat | ❌ Not allowed | **Blocked** |
| OOB port for Monitor | 🚫 Not useful | **No benefit** |
<!-- /img-text:1 -->

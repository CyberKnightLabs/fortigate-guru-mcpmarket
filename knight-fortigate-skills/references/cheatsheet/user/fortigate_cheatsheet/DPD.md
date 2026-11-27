---
topic: "DPD"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# DPD

Dead Peer Detection (DPD)
✅ What is it?
A mechanism to detect whether the remote peer is dead (unresponsive), and trigger tunnel re-negotiation or failover.
🔧 Modes:
On Demand: Sends probes only if no inbound traffic is seen (common for mobile clients)
On Idle: Sends probes regularly if no traffic is seen (more aggressive)
Disabled: Doesn’t send probes, only replies
⚙️ Additional settings:
DPD retry count: How many times to retry before declaring the peer dead (default: 3)
DPD retry interval: How long to wait between retries in seconds (default: 20s)
💡 Example:
You have two VPN paths and want to failover quickly if one goes down:
```
Set DPD to On Idle
```
Retry count = 2, interval = 10 → Failover in 20 seconds max

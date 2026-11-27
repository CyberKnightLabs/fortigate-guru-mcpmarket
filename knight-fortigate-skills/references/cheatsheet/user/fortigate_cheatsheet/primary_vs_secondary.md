---
topic: "primary vs secondary"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# primary vs secondary

<!-- img-text:1 -->
🔄 5. Primary vs Secondary Roles

| Role | Primary | Secondary |
|---|---|---|
| Discovery | Broadcasts Hello packets | Same |
| Sync | Sends full config + dynamic info | Receives + mirrors Primary |
| Monitoring | N/A | Monitors Primary's health, elects new Primary if fails |
| Active-Active | Distributes sessions | Processes them |
<!-- /img-text:1 -->
Heartbeat Interface
Uses 169.254.0.x self-assigned IPs:
0.1 = highest serial
0.2, 0.3 follow
Used to:
Identify units
Exchange sync and failover status
🧠 Don’t monitor heartbeat interfaces!
Monitored Interfaces
Used for link monitoring/failover.
Should be:
Critical to user traffic
Physical, redundant, or LAG
🧠 Best practice: Configure after cluster is up to avoid false failovers.

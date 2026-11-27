---
topic: "IPS Engine and CPU"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IPS Engine and CPU

🔍 IPS Engine – High CPU Usage (Cheat Sheet)
🧠 IPS Components (Context)
ipsengine
Performs packet inspection & signature matching
Main consumer of CPU during IPS activity
ipshelper
Handles shared actions/results (logging, correlation)
Reduces duplicated processing across engines
⚙️ diagnose test application ipsmonitor
Used to control and validate IPS engine behavior.
Key Options You Must Understand
2️⃣ Toggle IPS engine enable/disable
Effect:
IPS engines are stopped
Traffic does NOT go to IPS
Use case:
Confirm whether IPS is the cause of high CPU
Emergency isolation
5️⃣ Toggle bypass status
Effect:
Traffic still goes to IPS
IPS does NOT inspect traffic
Use case:
Differentiate between:
IPS inspection overhead
IPS framework/process issues
Important:
Sessions continue flowing (fail-open behavior)
99️⃣ Restart all IPS engines and monitor
Effect:
Restarts all ipsengine instances
Clears stuck parsing loops
Use case:
Continuous high CPU on one or more engines
Suspected infinite parsing loop
📈 IPS & CPU Usage – What’s Normal vs Not
✅ Normal Behavior
Short CPU spikes (even up to ~99%)
Common after:
Policy changes
IPS database updates
Profile modifications
Seen in:
```
diagnose sys top
```
❌ Abnormal Behavior
Continuous high CPU
Often caused by:
Infinite loop in packet parsing
Malformed traffic
Specific signature edge case
May affect:
Only one ipsengine, not all
➡️ Action:
Restart IPS engines (option 99)
Capture traffic
Escalate to Fortinet TAC if persistent
🗂️ IPS Database Selection (Important Performance Note)
<!-- img-text:1 -->
| Database | Description |
|---|---|
| Regular | Default, smaller footprint |
| Extended | Larger coverage, better detection, higher CPU/memory usage |
<!-- /img-text:1 -->
Regular vs Extended IPS Database
Requirements (from Fortinet docs)
FortiGate VMs with ≥ 8 vCPUs
Recommended for:
High-throughput environments
Heavy IPS inspection
Configuration
```
config ips global
    set database extended
    set ips-reserve-cpu enable
end
```
🧪 Quick Troubleshooting Flow
CPU spike after config change? → Normal
CPU stuck high?
Toggle bypass → CPU drops? → inspection-related
Disable IPS → CPU drops? → IPS root cause
Restart IPS engines
If persistent → TAC + packet capture

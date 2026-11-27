---
topic: "FortiGuard pull vs persistent"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGuard pull vs persistent

🔐 FortiGuard Antivirus & IPS
Pull Method vs Persistent Connection Method
🧲 1) Pull Method (Traditional Update Model)
🔁 How it Works
FortiGate periodically polls FortiGuard servers to check for updates.
📡 Flow
FortiGate sends DNS A-record lookup for
update.fortiguard.net
DNS replies with FortiGuard server IP
FortiGate checks on a schedule if new AV / IPS updates exist
If updates are available → FortiGate downloads databases
⏱ Update Trigger
Timer-based
Controlled by scheduled intervals
🌐 Connectivity Pattern
Short-lived connections
No always-on session
DNS + HTTPS/UDP per update check
✅ Advantages
Simple and predictable
Works well in restricted networks
Easier to troubleshoot (clear request/response)
⚠️ Limitations
Update latency depends on polling interval
Not “real-time”
Less efficient at large scale
🧠 Typical Use Cases
Small / medium deployments
Firewalls behind strict outbound policies
Environments without persistent outbound connections
🔗 2) Persistent Connection Method (Modern / Push-Assisted)
🔁 How it Works
FortiGate establishes a persistent secure connection to FortiGuard.
FortiGuard notifies the FortiGate immediately when updates are available.
📡 Flow
FortiGate establishes a persistent secure connection to FortiGuard
Connection stays open
FortiGuard pushes a notification when a new AV / IPS update exists
FortiGate opens a separate secure connection to download updates
⏱ Update Trigger
Event-driven
Near real-time
🌐 Connectivity Pattern
Long-lived persistent control channel
Separate data channel for downloads
HTTPS-based
✅ Advantages
Faster update awareness
Near real-time protection
More efficient for large deployments
⚠️ Limitations
Requires persistent outbound connectivity
More sensitive to proxy / SSL inspection issues
Slightly more complex to troubleshoot
🧠 Typical Use Cases
Enterprise & large-scale environments
High-security networks
IPS / AV signatures requiring fast reaction time
🆚 Side-by-Side Comparison (Exam Gold)
<!-- img-text:1 -->
| Aspect | Pull Method | Persistent Connection |
|---|---|---|
| Update trigger | Scheduled polling | FortiGuard notification |
| Connection type | Short-lived | Persistent |
| Latency | Depends on interval | Near real-time |
| Scalability | Moderate | High |
| Network friendliness | Very high | Medium |
| Operational complexity | Low | Medium |
| Preferred for | Small / restricted | Enterprise / high-security |
<!-- /img-text:1 -->

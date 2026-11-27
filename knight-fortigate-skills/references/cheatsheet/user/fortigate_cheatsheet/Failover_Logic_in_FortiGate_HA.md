---
topic: "Failover Logic in FortiGate HA"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Failover Logic in FortiGate HA

🔁 Failover Logic in FortiGate HA
FortiGate High Availability (HA) systems protect against failures through various failover mechanisms, each with specific logic:
<!-- img-text:1 -->
🔸 Failover Types and Triggers

| Type | Trigger |
|---|---|
| Device Failover | No hello packets received from the primary (heartbeat missed) |
| Link Failover | One or more monitored interfaces go down |
| Remote Link Failover | Monitored remote interfaces fail (e.g., ping to public DNS fails) |
| Memory-based | Memory usage exceeds a threshold for a defined period |
| SSD Failover | FortiOS detects Ext-fs (extended filesystem) errors on the SSD |
<!-- /img-text:1 -->
🔸 Failover Types and Triggers
Remote Link Failover Logic (Penalty-Based)
This is the most dynamic and logical mechanism. Here’s how it works:
🔹 1. Penalty System
Each remote link monitor (defined by config system link-monitor) is assigned a penalty value (set ha-priority <value>)
When the link fails (e.g., DNS unreachable), the assigned penalty is added to the accumulated penalty score for that unit
🔹 2. Threshold Comparison
The HA system checks if accumulated_penalty >= failover_threshold
If true, failover is triggered, and a new primary is elected
🔹 3. Control Parameters
These are configured under config system ha:
<!-- img-text:2 -->
| Command | Purpose |
|---|---|
| `set pingserver-monitor-interface` | Which interface to monitor |
| `set pingserver-failover-threshold` | Penalty total to trigger failover (e.g., 5) |
| `set pingserver-secondary-force-reset` | Force sync reset to secondary after threshold is hit |
| `set pingserver-flip-timeout` | Cooldown before another remote failover can occur (e.g., 30 min = 1800 sec) |
<!-- /img-text:2 -->
🔄 Failover Recovery & Re-election
After a remote failover:
If primary comes back online, it may not immediately resume as primary unless:
It regains a lower device priority, or
Forceful reset is configured (preemptive behavior disabled)
🧠 Example Walkthrough
You monitor port1 with two ping servers (4.2.2.1, 4.2.2.2)
Port1 fails; each unreachable IP adds penalty 10 (as configured via set ha-priority)
If failover threshold is 5, the cumulative 20 triggers failover immediately
The system logs the event and fails over to a secondary FortiGate
A flip timeout ensures stability before another failover is allowed (e.g., 30 min)
💡 Best Practices
Use stable, always-up servers (like 8.8.8.8 or 4.2.2.2) for remote monitors
```
Set a realistic failover threshold based on number of monitored links
```
Use flip-timeout to avoid failover flapping
Combine with session sync to ensure seamless failover for users

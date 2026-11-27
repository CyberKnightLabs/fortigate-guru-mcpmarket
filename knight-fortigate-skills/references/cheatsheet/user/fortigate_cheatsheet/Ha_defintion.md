---
topic: "Ha defintion"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Ha defintion

🔹 1. Fortinet HA Overview
HA in FortiGate is used to ensure service continuity in case of device or link failure. When HA is enabled, two or more FortiGates work together as a cluster.
🔹 2. FortiGate HA Modes
<!-- img-text:1 -->
| Mode | Description |
|---|---|
| Active-Passive (A-P) | One unit is primary, others are standby. Only primary forwards traffic. |
| Active-Active (A-A) | All units process traffic in load-balanced fashion (requires session sync and specific license/features). |
| Standalone | Not part of an HA cluster. Used in normal independent mode. |

👉 *In most cases, Active-Passive is used for simplicity and stability.*
<!-- /img-text:1 -->
There are 3 modes of HA:
3. Requirements for HA Cluster
Before building HA, you must meet the following requirements:
✅ Same model (e.g., all are 60E)
✅ Same firmware version
✅ Same license tier (otherwise lowest one is used)
✅ Same hard drive layout
✅ Same VDOM mode (e.g., single vs. multi-VDOM)
4. Setup Requirements
Same:
```
group-name
group-id
password
```
Heartbeat interfaces
Minimum 2 heartbeat links (best practice).
Use static IPs initially (not DHCP/PPPoE)
- 5. Example CLI Setup (Active-Passive)
```
config system ha
    set mode a-p
    set group-name "Training"
    set group-id 10
    set password <your_password>
    set hbdev "port3" 10 "port4" 20
end
```
This sets:
Mode: Active-passive
Group name and ID: Identifies the cluster
Password: For cluster sync/auth
Heartbeat ports: port3 (priority 10), port4 (priority 20)
6. Election Logic (How Primary is Chosen)
There are two scenarios:
➤ Override Disabled (Default & Recommended):
Election based on the following in order:
Number of monitored ports up
HA uptime
Device priority
Serial number
➤ Override Enabled:
Election based on:
Monitored ports
Priority
HA uptime
Serial number
✅ You can manually control election by using:
```
config system ha
    set override enable
end
```

---
topic: "forti telemetry"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# forti telemetry

1️⃣ FortiTelemetry (Control + Telemetry Channel)
What it is
FortiTelemetry is a stateful, encrypted control channel used to exchange security posture, telemetry, and enforcement signals between fabric members.
Key Properties
Protocol: TCP
Port: 8013
Connection direction:
Always initiated by the downstream FortiGate
Root FortiGate never initiates the session
Enablement:
Must be manually enabled
Nature:
Persistent TCP session
What flows over FortiTelemetry
Security posture and device status
Threat intelligence sharing
Fabric synchronization data
Enforcement actions (e.g., quarantine, tagging, ZTNA posture decisions)
Device authentication to the fabric
Critical Exam Insight
If TCP 8013 is blocked, the Security Fabric exists only visually, not functionally.
This channel is mandatory for real fabric operations.
2️⃣ Neighbor Discovery (Discovery + Awareness)
What it is
Neighbor Discovery is a stateless discovery and awareness mechanism that allows FortiGate devices to find each other and understand fabric topology.
Key Properties
Protocol: UDP
Port: 8014
Traffic type: Broadcast / multicast
Interval: Every 60 seconds
Enablement: Automatically active on fabric-capable interfaces
What it does
Discovers nearby FortiGate devices
Identifies upstream vs downstream relationships
Determines security logging behavior
Populates the Security Fabric topology view
Important Limitation
Neighbor Discovery does not carry enforcement or telemetry data.

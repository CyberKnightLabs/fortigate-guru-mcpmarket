---
topic: "data sync over ha"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# data sync over ha

In a FortiGate High Availability (HA) cluster, the following are synchronized between the primary and secondary members:
DHCP leases
IPsec SAs
Session table
Routing table (static routes, not dynamic neighbor relationships like OSPF/BGP)
Configuration and UTM states

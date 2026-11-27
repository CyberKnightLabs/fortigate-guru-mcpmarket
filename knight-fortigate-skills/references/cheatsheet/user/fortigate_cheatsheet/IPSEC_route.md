---
topic: "IPSEC route"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IPSEC route

<!-- img-text:1 -->
🔷 What Are the Two Types of VPNs?

| Type | Description |
|---|---|
| Route-Based | Uses a **virtual tunnel interface (VTI)**; traffic matched via **routing** |
| Policy-Based | Matches traffic using **firewall policies** only; legacy and not scalable |
<!-- /img-text:1 -->
Route-Based IPsec VPNs on FortiGate (Deep Dive)
Fortinet recommends Route-Based — easier to integrate with dynamic routing, SD-WAN, and supports multiple subnets.
🧩 Benefits of Route-Based VPNs
Simpler config: Phase 1 = interface; Phase 2 = selector; Routing decides flow.
Supports advanced features:
L2TP-over-IPsec
GRE-over-IPsec
Dynamic routing (OSPF/BGP)
📍 Routing for IPsec VPNs
🔸 Static IP or DDNS Peers
You manually define a route to the remote subnet through the VPN interface
<!-- img-text:2 -->
| Policy | Direction | Incoming | Outgoing |
|---|---|---|---|
| Remote_out | LAN → VPN | `port3` | `ToRemote` |
| Remote_in | VPN → LAN | `ToRemote` | `port3` |
<!-- /img-text:2 -->
Route example:
edundant VPNs (High Availability Design)
FortiGate allows you to configure multiple VPN paths and failover between them.
<!-- img-text:3 -->
| Type | Description |
|---|---|
| Partially Redundant | Only one side has two ISPs |
| Fully Redundant | Both sides have two ISPs |
<!-- /img-text:3 -->
🔸 Types of Redundancy
Redundant VPN Configuration Steps
Create 2 Phase 1s (one per path)
Add Phase 2 for each Phase 1
Static routes:
One per path
Use different distance values (lower = primary)
Policies for each VPN tunnel
💡 Dynamic routing (OSPF, BGP) can replace static routes.
🔄 Real-World Design Summary
| Primary VPN | Distance = 5 |
|---|---|
| Backup VPN | Distance = 10 |

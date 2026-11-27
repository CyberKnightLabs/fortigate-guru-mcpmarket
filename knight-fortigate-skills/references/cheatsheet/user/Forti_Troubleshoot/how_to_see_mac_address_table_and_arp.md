---
topic: "how to see mac address (table) and arp"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# how to see mac address (table) and arp

FortiGate Cheat-Sheet
MAC Address (Layer 2) vs ARP (Layer 3)
🧱 Layer 2 — MAC Address Learning
(Switching / Bridging behavior)
What it is
Maps MAC → physical port
Used for frame forwarding
Exists only on switch / bridge interfaces
Where it applies on FortiGate
✅ FortiSwitch ports
✅ Hardware switch
✅ Software switch
✅ Transparent mode
❌ NOT on WAN (routed interfaces)
MAC Address Table (FDB)
```
Show all learned MACs
diagnose switch mac-address list
```
Filter by interface
```
diagnose switch mac-address list | grep port3
```
Filter by VLAN
```
diagnose switch mac-address list | grep vlan
```
Find a specific MAC
```
diagnose switch mac-address list | grep aa:bb:cc
```
FortiSwitch (managed by FortiGate)
```
diagnose switch-controller mac-table list
```
Filter:
```
diagnose switch-controller mac-table list | grep port1
```
Key Characteristics
| Attribute | Layer 2 MAC |
|---|---|
| Learns | MAC → Port |
| Table | Forwarding Database (FDB) |
| Trigger | Ethernet frames |
| Aging | Yes |
| WAN ports | ❌ Never |
🌐 Layer 3 — ARP Table
(Routing behavior)
What it is
Maps IP → MAC
Used to send packets to next hop
Exists only on routed interfaces
Where it applies on FortiGate
✅ WAN ports (port1)
✅ LAN routed interfaces
✅ VLAN L3 interfaces
❌ Switch-only ports
ARP Table Commands
```
Show full ARP table
diagnose ip arp list
```
Filter by interface (WAN / port1)
```
diagnose ip arp list | grep ifname=port1
```
Find a specific IP
```
diagnose ip arp list | grep 10.67.222.252
```
Find a specific MAC
```
diagnose ip arp list | grep ec:74:ba
```
Force ARP relearn
```
diagnose ip arp clear
```
Generate traffic:
```
execute ping-options interface port1
execute ping 8.8.8.8
```
Key Characteristics
| Attribute | Layer 3 ARP |
|---|---|
| Learns | IP → MAC |
| Table | ARP cache |
| Trigger | IP traffic |
| Aging | Yes |
| WAN ports | ✅ Always |
🧠 Side-by-Side Comparison
| Feature | Layer 2 (MAC) | Layer 3 (ARP) |
|---|---|---|
| OSI Layer | L2 | L3 |
| Purpose | Frame switching | Packet routing |
| Mapping | MAC → Port | IP → MAC |
| Table | MAC table (FDB) | ARP table |
| WAN port1 | ❌ | ✅ |
| Command | diagnose switch mac-address list | diagnose ip arp list |
🚨 Common Mistakes (Real-World)
❌ Expecting MAC table entries on WAN
❌ Using diagnose switch for routing issues
❌ Thinking VLAN sub-interfaces are L2
❌ Assuming multiple MACs on WAN is normal
✅ Rule of thumb
Switch = MAC table
Route = ARP table

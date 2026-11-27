---
topic: "IPSEC quick mode selector"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IPSEC quick mode selector

What is "Quick Mode Selector" in IPsec? --> crypto map in cisco!
In IPsec Phase 2 (also called Quick Mode), the selector defines what traffic is allowed through the VPN tunnel.
It does this using:
Local Subnet (source of traffic from this FortiGate)
Remote Subnet (destination on the other side)
These selectors form a "traffic match policy" — if a packet matches the local and remote subnets, it will be encrypted and sent over the tunnel.
📌 Why must Quick Mode Selectors be mirrored?
Because each side sees the tunnel from its own perspective, and traffic flow must match both directions. So:
What’s "local" on Site A is "remote" on Site B
What’s "remote" on Site A is "local" on Site B
🧠 Real-world analogy
Imagine a tunnel between:
Site A with LAN: 192.168.1.0/24
Site B with LAN: 192.168.2.0/24
Now let’s build the VPN:
On Site A:
Local = 192.168.1.0/24 (its own LAN)
Remote = 192.168.2.0/24 (Site B's LAN)
On Site B:
Local = 192.168.2.0/24 (its own LAN)
Remote = 192.168.1.0/24 (Site A's LAN)
This way, both ends agree on:
What IP ranges the tunnel should carry
How to encrypt/decrypt them

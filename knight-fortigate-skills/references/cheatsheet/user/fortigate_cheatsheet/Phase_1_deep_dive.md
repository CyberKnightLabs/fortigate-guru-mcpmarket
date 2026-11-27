---
topic: "Phase 1 deep dive"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Phase 1 deep dive

Phase 1 — Network Section (Explanation + Deep Dive)
This is the core of any IPsec VPN Phase 1 configuration. Let’s go menu by menu and explain what each setting does with examples and practical use cases:
🔹 1. IP Version
Options: IPv4, IPv6
Choose which protocol stack to use for the tunnel endpoints.
Example: If you're using a public IPv6 address on your WAN, choose IPv6. Most common is IPv4.
🔹 2. Remote Gateway
Options:
Static IP address → You know the remote peer's IP.
Dialup user → You don’t know the remote IP (e.g. FortiClient, remote site, dynamic IP).
Dynamic DNS → You use a FQDN (like vpn.example.com) instead of an IP.
Key Concept:
If you choose Dialup user, this device is acting as a VPN server. It listens for inbound requests.
If you choose Static IP, this device will initiate or respond to a known peer.
Example Use Cases:
Branch FortiGate with Static Public IP ↔ HQ FortiGate with Static IP: Use Static IP address
FortiClient connecting from hotel Wi-Fi to office FortiGate: Use Dialup user on the HQ side
🔹 3. IP Address
```
Set the remote peer's IP (only available with Static IP address option).
```
Example: If the remote FortiGate’s public IP is 10.200.3.1, you enter it here.
🔹 4. Interface
The local interface used to establish the VPN (typically your WAN port).
Example: Use port1 if that’s your internet-facing interface.
🔹 5. Local Gateway (Optional)
Use this when your interface has multiple IPs or you're using NAT.
This tells FortiGate which IP to use as the local identifier.
Leave it disabled unless needed.
🔹 6. Mode Config
This is like DHCP over IPsec — used to assign IPs and routes to remote VPN clients.
Appears only when Remote Gateway = Dialup user
Used by FortiClient or FortiGate in dial-up client mode
Options:
IPv4 / IPv6 / Dual stack – Choose what IP version to assign
Assign client IP: Define IP address pool (e.g., 10.200.200.1-10.200.200.10)
Subnet mask, DNS, split tunneling, etc.
Example: Let’s say a remote FortiClient connects, and you want to give it 10.200.200.1 and force DNS to 8.8.8.8. Use mode config to deliver that.

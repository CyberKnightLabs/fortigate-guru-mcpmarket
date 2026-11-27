---
topic: "ESP and IP protcol 50"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ESP and IP protcol 50

Lesson — What Is IP Protocol 50
1. Short answer (exam-ready)
IP protocol 50 is ESP (Encapsulating Security Payload).
ESP is the data-plane protocol used by IPsec VPNs to encrypt and protect traffic.
2. Where ESP fits in IPsec
IPsec has two main protocols:
| Protocol | IP Number | Purpose |
|---|---|---|
| ESP | 50 | Encrypts and authenticates data |
| AH | 51 | Authentication only (rarely used) |
👉 Most FortiGate IPsec VPNs use ESP (protocol 50).
3. Why ESP does not use TCP or UDP
ESP runs directly on top of IP, not TCP/UDP.
Reasons:
No ports required
Better performance
Stronger security binding to IP headers
Efficient hardware offloading (NPU)
That’s why you must allow IP protocol 50, not ports.
4. What ESP actually protects
ESP provides:
🔐 Confidentiality (encryption, e.g., AES)
🧾 Integrity (hash/HMAC)
🛡️ Anti-replay protection
ESP is responsible for carrying the encrypted user traffic inside the VPN.
5. ESP vs IKE (important distinction)
| Component | IP Protocol | Role |
|---|---|---|
| IKE | UDP 500 / 4500 | Control plane (key exchange) |
| ESP | IP 50 | Data plane (encrypted traffic) |
👉 Tunnel can be up (IKE OK) but no traffic flows if ESP (50) is blocked.
6. ESP and NAT (NAT-T)
ESP cannot traverse NAT by itself.
Solution:
NAT-T (NAT Traversal)
How it works:
ESP is encapsulated inside UDP 4500
Still uses ESP internally, but wrapped for NAT compatibility
7. Practical firewall implications (VERY IMPORTANT)
To allow IPsec traffic without NAT:
✅ Allow IP protocol 50 (ESP)
To allow IPsec traffic with NAT:
✅ Allow UDP 500 (IKE)
✅ Allow UDP 4500 (NAT-T)
❌ Opening random TCP/UDP ports does nothing for ESP.
8. Common troubleshooting example
Symptom
VPN shows UP
No traffic passes
Cause
IP protocol 50 blocked
Fix
Allow ESP (protocol 50)
Or ensure NAT-T (UDP 4500) is permitted
9. Common exam traps
❌ “ESP uses TCP port 50”
❌ “ESP uses UDP 50”
❌ “Opening UDP 500 is enough for data traffic”
All are incorrect.
Cheat Sheet — IP Protocol 50 (ESP)
Definition
Protocol 50 = ESP (Encapsulating Security Payload)
Key facts
Used by IPsec data traffic
Runs directly over IP
No ports
Provides encryption + integrity
Supports anti-replay
Must-allow checklist
Non-NAT VPN → IP protocol 50
NAT VPN → UDP 500 + UDP 4500
Exam one-liner
If IPsec tunnel is up but traffic does not pass, check whether IP protocol 50 (ESP) is allowed.
If you want, next I can:
Compare ESP (50) vs AH (51)
Explain ESP in transport vs tunnel mode
```
Show FortiGate firewall policies for ESP
```
Tie ESP to NPU offloading and performance
Just tell me.
what else runs on top of IP?
Below is a clear teaching lesson, followed by a cheat-sheet style list, explaining what protocols run directly on top of IP (Layer 3) — the same concept behind OSPF (89) and ESP (50).
Lesson — What Runs Directly on Top of IP?
1. Core concept (foundation)
When we say “runs on top of IP”, we mean:
The protocol is identified by an IP protocol number, not by TCP or UDP ports.
These protocols sit directly above IP (Layer 3) and below TCP/UDP (Layer 4).
2. Why some protocols run directly on IP
Protocols do this when they need:
High performance
Tight integration with IP headers
Multicast efficiency
Hardware offload (ASIC/NPU)
No need for ports
<!-- img-text:1 -->
Routing & Control Protocols

| IP Protocol | Name | Purpose |
|---|---|---|
| 89 | OSPF | Link-state routing |
| 88 | EIGRP | Cisco routing protocol |
| 46 | RSVP | Resource reservation |
| 103 | PIM | Multicast routing |
| 124 | IS-IS over IP | Some IS-IS deployments |

Security / VPN Protocols

| IP Protocol | Name | Purpose |
|---|---|---|
| 50 | ESP | IPsec encrypted traffic |
| 51 | AH | IPsec authentication only |
| 112 | VRRP | Router redundancy |
| 47 | GRE | Tunneling / encapsulation |
<!-- /img-text:1 -->
Routing protocols and VPN data planes are the most common examples.
<!-- img-text:2 -->
Tunneling & Encapsulation

| IP Protocol | Name | Purpose |
|---|---|---|
| 47 | GRE | Generic routing encapsulation |
| 4 | IP-in-IP | Simple IP tunneling |
| 41 | IPv6-in-IPv4 | IPv6 transport |
<!-- /img-text:2 -->

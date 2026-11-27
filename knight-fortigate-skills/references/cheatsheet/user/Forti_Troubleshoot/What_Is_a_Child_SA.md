---
topic: "What Is a Child SA"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What Is a Child SA

What Is a Child SA (IKEv2)
1. Big picture (one sentence)
A Child SA is the IPsec Security Association that actually carries user data through the VPN tunnel.
If you remember only one thing, remember this:
IKE SA = control plane
Child SA = data plane
2. IKE SA vs Child SA (critical distinction)
IKE SA (parent)
Created during:
```
IKE_SA_INIT
IKE_AUTH
```
Purpose:
Secure control channel
Authentication
Key management
Carries:
IKE messages only
Does not carry user traffic
Child SA
Created during:
```
CREATE_CHILD_SA
```
Purpose:
Encrypt and decrypt real user traffic
Carries:
ESP packets
Application data (HTTP, SSH, VoIP, etc.)
Defined by:
Traffic selectors (subnets)
ESP algorithms
Lifetimes
👉 No Child SA = no data traffic, even if the tunnel looks “up”.
3. Why it is called “Child” SA
The Child SA is logically dependent on the IKE SA
It inherits:
Keys
Authentication trust
If the IKE SA dies, all Child SAs are deleted
Think of it as:
Parent (IKE SA) → Child (IPsec SA)
4. What is negotiated inside a Child SA
During CREATE_CHILD_SA, the peers negotiate:
Traffic selectors
Local subnet(s)
Remote subnet(s)
ESP parameters
Encryption algorithm (AES, etc.)
Integrity
Lifetimes
Rekey parameters
This is why selector mismatches break tunnels after they come up.
5. Example (real-world)
Scenario
IKEv2 tunnel comes up successfully
Users complain: “VPN is up, but traffic does not pass”
What happened
IKE SA established correctly
Child SA failed because:
Local selector: 10.0.0.0/24
Remote selector: 10.0.1.0/24
Peer expects: 10.0.0.0/16
Result:
Child SA negotiation fails
Tunnel appears up, but no traffic flows
6. Multiple Child SAs (important)
In IKEv2:
One IKE SA can have multiple Child SAs
Used for:
Multiple subnets
SD-WAN VPNs
Traffic separation
Each Child SA:
Has its own selectors
Has its own lifetime
Can be rekeyed independently
7. Rekeying and Child SAs
Child SAs are periodically rekeyed
Rekey uses CREATE_CHILD_SA
If rekey fails:
Child SA is deleted
Tunnel may go down after being up
This explains many “VPN drops after X minutes” issues.

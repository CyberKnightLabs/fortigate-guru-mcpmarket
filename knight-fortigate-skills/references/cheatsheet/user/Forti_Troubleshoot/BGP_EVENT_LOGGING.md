---
topic: "BGP EVENT LOGGING"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# BGP EVENT LOGGING

📘 BGP EVENT LOGGING — CHEAT SHEET (FortiGate)
What BGP Event Logging Captures
<!-- img-text:1 -->
| Event Type | What It Means | Typical Use |
|---|---|---|
| Neighbor Up/Down | BGP FSM state changes | Detect flaps |
| RIB updates | Routes added/removed/changed | Validate policy impact |
| BGP message exchange | OPEN / KEEPALIVE / UPDATE / NOTIFICATION | Debug session setup |
| Connection errors | TCP / capability / ASN issues | Root-cause failures |
<!-- /img-text:1 -->
BGP event logging records control-plane routing events (not traffic flow):
Default Behavior (Important)
Enabled by default
Logs neighbor state changes automatically
Disable (not recommended unless noisy):
```
config router bgp
    set log-neighbour-change disable
end
```
here to See Logs (GUI)
Log & Report → System Events → Router Events
This filter shows only routing-related logs (BGP, OSPF, etc.).
How to Read Common BGP Log Messages
1️⃣ Neighbor State Change
```
BGP: %BGP-5-ADJCHANGE: VRF 0 neighbor 100.66.0.254 Up
```
Meaning
Severity 5 (Warning) is normal
Session moved to Established
Use it for
Confirm session recovery
Timestamp correlation with outages
2️⃣ OPEN Capability Errors
```
Outgoing [DECODE] Open Cap: unrecognized capability code
```
Meaning
Peer advertised a capability you don’t support
Usually harmless unless followed by NOTIFICATION
Action
Ignore if session still establishes
Investigate if session resets
3️⃣ ASN Mismatch (Very Common)
```
Open: Bad Remote-AS(100), expected 200
```
Meaning
Configured remote-as does not match peer ASN
Fix
Correct set remote-as on one side
4️⃣ BGP NOTIFICATION Sent
```
%BGP-3-NOTIFICATION: sending to 100.66.0.254 2/2 (OPEN Message Error)
```
Meaning
BGP actively terminated the session
Error 2/2 = OPEN message error
Likely Causes
ASN mismatch
Authentication mismatch
Capability incompatibility

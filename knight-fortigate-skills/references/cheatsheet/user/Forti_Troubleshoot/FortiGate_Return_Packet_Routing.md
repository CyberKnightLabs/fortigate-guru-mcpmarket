---
topic: "FortiGate Return Packet Routing"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate Return Packet Routing

🔁 FortiGate Return Packet Routing — Cheat Sheet
🎯 Big Picture (One Sentence)
FortiGate decides the return path once, stores it in the session, and then blindly follows it.
This is why asymmetric routing, SD-WAN, PBR, and RPF are tightly connected.
🧠 Key Principle (VERY IMPORTANT)
Forward packet → full route lookup
Return packet → NO route lookup
Return traffic uses session cache only
🔍 Understanding the Session Output (Your Screenshot)
Key Line:
```
dev=6->9/9->6  gwy=10.3.0.1/0.0.0.0
```
Breakdown:
🔹 dev=6->9
6 = source interface (ingress)
9 = destination interface (egress)
Confirmed using:
```
diagnose netlink interface list
```
Example:
```
if=port2 index=6
if=port3 index=9
```
➡ Traffic went port2 → port3
🔹 gwy=10.3.0.1
Gateway used to reach the destination
Learned from:
Static route
Policy route
SD-WAN rule
🔹 gwy=0.0.0.0 (Return Side)
Gateway to source not resolved yet
Normal behavior
Filled in when return traffic is seen
⚠️ Not an error
🔄 Return Packet Flow (Step-by-Step)
1️⃣ Client → Server packet arrives
2️⃣ FortiGate does full route lookup
3️⃣ Routing + gateway stored in session
4️⃣ Session created
5️⃣ Server replies
6️⃣ FortiGate uses session info
7️⃣ NO routing table lookup
8️⃣ Packet forwarded
❌ Why Return Traffic Fails (Common Reasons)
1️⃣ Asymmetric Routing
Forward: WAN1
Return wants WAN2
Session forces WAN1 → drop or RPF fail
2️⃣ RPF (Reverse Path Forwarding)
Strict RPF enabled:
```
reverse path check fail, drop
```
Fix:
```
config system settings
 set strict-src-check disable
end
```
3️⃣ SD-WAN Without Feasible RPF
Forward path chosen by SD-WAN
Return path mismatches
Session + RPF conflict
4️⃣ Policy Route Mismatch
PBR applied on forward only
Return packet still bound to original path
🧪 Debug Commands (Must Know)
🔎 See Session Routing Info
```
diagnose sys session list
```
Filter:
```
diagnose sys session filter src <ip>
diagnose sys session list
```
🔎 Map Interface Index
```
diagnose netlink interface list
```
🔎 Routing Table (Forward Path Only)
```
get router info routing-table all
```

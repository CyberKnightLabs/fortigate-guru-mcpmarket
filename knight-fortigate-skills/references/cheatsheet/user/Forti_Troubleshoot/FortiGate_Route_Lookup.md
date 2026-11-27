---
topic: "FortiGate Route Lookup"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate Route Lookup

🧭 FortiGate Route Lookup – Cheat Sheet
<!-- img-text:1 -->
Diagram titled "Route Lookup Process" (flowchart):
- "Start of route lookup" -> "Regular policy routes". Match -> "Action?" diamond: "Forward traffic" -> "Forward packet"; "Stop policy routing" -> skips to "Route cache".
- "Regular policy routes" No match -> "ISDB routes". Match -> "Forward packet".
- "ISDB routes" No match -> "SD-WAN rules". Match -> "Forward packet".
- The three boxes above are grouped in a dashed box, labelled by the command `diagnose firewall proute list`.
- "SD-WAN rules" No match -> "Route cache" (labelled "If applicable", `(diagnose ip rtcache list)`). Match -> "Forward packet".
- "Route cache" No match -> "FIB". Match -> "Forward packet". No match -> "Drop packet".
- "Connected / Static / Dynamic" -> "Routing table" (`get router info routing-table all`) -> "FIB" (`get router info kernel`).
<!-- /img-text:1 -->
🧠 Golden Rule (Very Important)
Routing decision happens BEFORE firewall policy inspection.
If FortiGate cannot find a route → packet is dropped, even if a policy exists.
🔁 High-Level Flow (Memory Hook)
Policy Route → ISDB → SD-WAN → Route Cache → Routing Table (FIB) → Forward or Drop
1️⃣ Start of Route Lookup
Packet arrives on an interface → FortiGate starts route lookup.
2️⃣ Policy Routes (PBR) – First Priority
What it is
Manually forced routing based on:
source IP
destination IP
service
interface
user/device (in advanced cases)
Outcome
✅ Match → selected egress interface
❌ No match → continue lookup
```
Debug
diagnose firewall proute list
```
📌 Key point
If PBR matches, normal routing is overridden.
3️⃣ ISDB Routes (If Used)
What it is
Routes based on Internet Service Database
Example:
“Route all Microsoft traffic via WAN1”
Outcome
✅ Match → route selected
❌ No match → continue
📌 Used mainly in SD-WAN / SaaS steering designs
4️⃣ SD-WAN Rules
What it is
Application-aware routing
Uses SLA (latency, jitter, loss)
Outcome
✅ Match → best WAN member selected
❌ No match → continue
📌 SD-WAN rules are evaluated before classic routing table.
5️⃣ Route Cache (If Applicable)
What it is
Fast-path cached routing decisions
Improves performance
Outcome
✅ Match → forward packet immediately
❌ No match → go to routing table
```
Debug
diagnose ip rtcache list
```
📌 Cache is built from previous routing decisions.
6️⃣ Routing Table → FIB (Final Decision)
Source of routes
Connected
Static
Dynamic (OSPF, BGP, RIP)
Process
Routing table is built
Best routes are installed into FIB (Forwarding Information Base)
Outcome
✅ Match → forward packet
❌ No match → DROP
```
Debug
get router info routing-table all
get router info kernel
```
📌 FIB = what the kernel actually uses to forward traffic
7️⃣ No Route Found → Packet Dropped ❌
If nothing matches, FortiGate drops the packet silently.
🚨 Firewall policies are NOT checked if routing fails.
🧩 Visual Mental Model
```
Packet arrives
   ↓
Policy Route?
   ↓ no
ISDB Route?
   ↓ no
SD-WAN Rule?
   ↓ no
Route Cache?
   ↓ no
Routing Table (FIB)?
   ↓ no
```
DROP ❌
🧪 Troubleshooting Order (Real Life & Exam)
When traffic doesn’t pass:
Check routing
```
  get router info routing-table all
```
  Check PBR
```
  diagnose firewall proute list
```
  Check SD-WAN rules
  Check route cache
```
  diagnose ip rtcache list
```
  Then check firewall policy
  Then check NAT

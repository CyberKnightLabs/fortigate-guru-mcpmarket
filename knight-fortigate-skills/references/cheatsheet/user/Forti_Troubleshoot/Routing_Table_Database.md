---
topic: "Routing Table Database"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Routing Table Database

Routing Table Database — How to Read It (FortiGate)
This output comes from:
```
get router info routing-table database
```
Think of this command as showing everything FortiGate knows about routes, not just what it is currently forwarding.
1️⃣ Route Flags — Decode Them First (Critical)
From the header in your slide:
```
>  = selected route (best path)
*  = installed in FIB (used for forwarding)
p  = stale info
```
The most important combinations:
| Flag | Meaning |
|---|---|
| *> | Active forwarding route (winner, in kernel/FIB) |
| > | Best route but not installed in FIB |
| * | Installed in FIB but not the best candidate |
| No flag | Known route, not used |
📌 Exam rule:
Only *> routes actually forward traffic.
2️⃣ Route Source Codes (Left Column)
From your output:
| Code | Meaning |
|---|---|
| C | Connected |
| S | Static |
| O | OSPF |
| B | BGP |
| K | Kernel |
These tell you where the route came from, not whether it is used.
3️⃣ Active vs Standby vs Inactive (Your Highlighted Examples)
✅ Active route (Forwarding)
```
S *> 0.0.0.0/0 [10/0] via 10.200.1.254, port1
```
Why this one wins:
Lowest administrative distance
Marked *>
Installed in FIB
Traffic actually uses this path
🟡 Standby route (Backup)
```
S  0.0.0.0/0 [20/0] via 10.200.2.254, port2
```
What this means:
Valid route
Higher distance
Not selected
Ready to take over if the active route disappears
❌ Inactive route
```
S 8.8.8.8/32 via 172.16.100.254, port8 inactive
```
This tells you:
Route exists in RIB
Not installed in FIB
Often caused by:
Recursive lookup failure
Interface down
```
Next hop unreachable
```
4️⃣ Dynamic Routing Example (Very Important)
You highlighted this:
```
B *> 10.0.4.0/24 [200/10] via 10.0.1.200 (recursive is directly connected, port3)
B  10.0.4.0/24 [200/10] via 10.0.1.200 ...
```
What’s happening:
Same prefix learned twice via BGP
One is selected and installed
The other is kept as standby
📌 FortiGate keeps multiple candidates in the database but only one winner in FIB.
<!-- img-text:1 -->
5️⃣ Routing Table Database vs FIB (Key Concept)

| Component | Purpose |
|---|---|
| Routing Table Database (RIB) | All known routes |
| FIB (Kernel) | Only routes actually used |
| Session Table | Routes cached per session |
<!-- /img-text:1 -->
6️⃣ Why This Matters for Asymmetry & Sessions
From your earlier slides:
If a route disappears from FIB
Sessions are marked dirty
FortiGate re-evaluates routing
Auxiliary sessions may be created (if allowed)
👉 This routing table output is the source of truth for all that behavior.
🧠 One-Page Cheat Sheet
How to read a route line fast
```
S *> 0.0.0.0/0 [10/0] via 10.200.1.254, port1
│ │   │           │
│ │   │           └─ outgoing interface
│ │   └─ AD / metric
│ └─ installed in FIB
└─ selected best route
```
Exam & Troubleshooting Rules
Only *> routes forward traffic
Lower administrative distance wins
Database ≠ forwarding
Inactive ≠ deleted
Sessions depend on FIB, not RIB
Common NSE-style Traps
❌ “I see the route, why no traffic?”
✔ Check for *>
❌ “Route exists but session breaks”
✔ Route removed from FIB → session dirty
❌ “Why do I see multiple same prefixes?”
✔ One active, others standby

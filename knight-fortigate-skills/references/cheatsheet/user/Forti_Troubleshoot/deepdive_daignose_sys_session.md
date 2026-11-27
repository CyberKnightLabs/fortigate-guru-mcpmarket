---
topic: "deepdive daignose sys session"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# deepdive daignose sys session

COMPLETE LESSON — origin->sink and pre → post in FortiGate Sessions
This lesson explains how FortiGate internally processes packets, and how you can read that processing path directly from the session table.
1️⃣ Where this information comes from
The fields:
```
origin->sink
pre -> post
dev=x->y
hook=pre / hook=post
```
come from the FortiOS kernel session engine.
They describe:
Packet direction
Processing stage
Ingress and egress interfaces
Where NAT and inspection occur
This is not logging, and not policy matching — this is kernel forwarding logic.
2️⃣ First principle: FortiGate is session-based
Before understanding origin->sink, you must understand this rule:
FortiGate makes forwarding decisions once, when the session is created, then enforces them using the session table.
So the session table records:
How the first packet was processed
And reuses that logic for all subsequent packets
3️⃣ What does origin->sink mean?
Definition (Fortinet logic)
origin → sink describes the logical flow of packets through FortiGate, from where they originate to where they are delivered.
This is directional, not physical.
Two logical directions always exist
| Term | Meaning |
|---|---|
| org (origin) | Original direction (client → server) |
| reply | Reverse direction (server → client) |
These are logical roles, not interfaces.
Example from your session
```
origin->sink: org pre->post, reply pre->post dev=7->6/6->7
```
This line describes both directions of the same session.
4️⃣ Understanding dev=7->6 / 6->7
What this means
```
dev=7->6
```
Packet entered FortiGate on interface 7
Packet exited FortiGate on interface 6
```
6->7
```
Reply traffic entered on 6
Exited on 7
Logical conclusion
✔ FortiGate is forwarding traffic
✔ This is not local-only traffic
✔ There are two interfaces involved
✔ Traffic is bidirectional
5️⃣ What does pre → post mean?
This is the most important part.
FortiGate packet processing pipeline (simplified)
```
Ingress
  ↓
PRE stage
  ↓
Policy lookup
  ↓
POST stage
  ↓
Egress
```
PRE stage (pre)
Occurs before:
Firewall policy decision
SNAT decision
Routing decision
Used for:
DNAT
VIP translation
Session lookup
POST stage (post)
Occurs after:
Policy match
Route selection
SNAT decision
Used for:
SNAT
Egress interface enforcement
Final packet rewrite
6️⃣ Reading org pre->post
```
org pre->post
```
Means:
Original packet arrived
FortiGate processed it at PRE
Policy & routing applied
Packet continued to POST
Packet was forwarded
✔ Packet was allowed
✔ Packet was NATed or inspected
✔ Packet was not dropped
7️⃣ Reading reply pre->post
```
reply pre->post
```
Means:
Return packet arrived
FortiGate matched it to the existing session
Reverse NAT applied (DNAT)
Packet forwarded successfully
✔ Session is fully bidirectional
✔ Return traffic is valid
✔ Session table is working correctly
8️⃣ How NAT confirms the interpretation
Outbound NAT
```
hook=post dir=org act=snat
192.167.1.100:49545 → 203.0.113.1:443
```
Interpretation:
SNAT happens at POST
Applied in original direction
Source IP was rewritten
Inbound NAT (reverse)
```
hook=pre dir=reply act=dnat
203.0.113.1:443 → 172.20.121.96:49545
```
Interpretation:
DNAT happens at PRE
Applied in reply direction
Destination rewritten back to internal host
9️⃣ Logical reasoning chain (THIS IS HOW WE GOT THE CONCLUSION)
Let’s walk the exact reasoning:
Step 1
```
dev=7->6 / 6->7
```
➡ Two interfa
➡ Two interfaces involved
➡ Traffic is forwarded
Step 2
```
org pre->post
reply pre->post
```
➡ Traffic passes both PRE and POST
➡ Not dropped
➡ Policy matched
Step 3
```
hook=post dir=org act=snat
hook=pre dir=reply act=dnat
```
➡ SNAT + DNAT applied
➡ Stateful NAT session
Step 4
```
npu_state=00000000
offload=0/0
```
➡ Not offloaded
➡ CPU processing
➡ Security inspection possible
Final conclusion
✔ Session is stateful
✔ Session is bidirectional
✔ FortiGate is forwarding traffic
✔ NAT is applied correctly
✔ Processing is CPU-based
✔ FortiGate is actively involved
🔑 Final mental model (IMPORTANT)
Think of it this way:
origin->sink tells you WHERE the packet went
pre->post tells you HOW it was processed
If you can read those two lines, you can:
```
Debug NAT
Debug routing
Debug asymmetric traffic
```
Answer NSE exam questions confidently
ONE-LINE EXAM RULE (GOLD)
If you see org pre->post, reply pre->post, the session is allowed, bidirectional, and successfully forwarded.

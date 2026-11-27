---
topic: "What is BGP and RIB"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What is BGP and RIB

What is BGP and RIB
📘 BGP RIBs – CHEAT SHEET
🔹 What is a RIB?
RIB (Routing Information Base) is a logical database where routing information is stored and processed before it reaches the forwarding table.
BGP uses three main RIBs.
<!-- img-text:1 -->
Diagram: BGP route processing flow. Top row, left to right: "BGP RX" → "RIB-in" → "In filter" → "Local RIB" → "BGP info" → "Out filter" → "RIB-out" → "BGP TX". "Local RIB" has an arrow down to "Routing table". "Routing table" receives arrows from "Connected and static routes" (left), "IS-IS" (right), "RIP" and "OSPF" (below). "Routing table" has an arrow up to "Redistribute", which has an arrow up to "BGP info".
<!-- /img-text:1 -->
1️⃣ RIB-in (Adj-RIB-In)
What it is
Routes received from BGP peers
Stored per neighbor
Routes are unprocessed (raw BGP updates)
Key points
Contains everything the neighbor sends
Policies are applied after this stage
If a route is denied by an inbound policy, it never reaches Local RIB
Typical controls here
Inbound route-maps / prefix-lists
AS-PATH filters
Community matching
Mental model
“What my neighbors told me”
2️⃣ Local RIB (BGP Table)
What it is
Routes accepted after inbound policy
BGP runs the best-path selection algorithm here
Only the best path per prefix survives
Key points
This is the main BGP decision point
Best path may (or may not) be installed into the routing table
Multiple candidates → one winner
Best-path selection considers
Weight (vendor-specific)
Local Preference
AS-PATH length
Origin
MED
eBGP vs iBGP
IGP metric to next hop
Mental model
“Which path do I prefer?”
3️⃣ Routing Table (RIB / FIB Candidate)
What it is
Global routing table shared by all routing protocols
Receives best routes from:
BGP
OSPF
IS-IS
RIP
Static
Connected
Key points
Only one protocol wins per prefix
Decision based on Administrative Distance (AD)
If BGP wins → route is eligible for forwarding
Mental model
“Which protocol wins overall?”
4️⃣ Redistribution (Optional but Critical)
What it is
Injects routes from routing table into BGP
OR from BGP into IGP
Key points
Happens after routes exist in routing table
Dangerous if uncontrolled (loops!)
Requires filtering and metrics
Mental model
“Borrowing routes from other protocols”
5️⃣ BGP Info (Pre-Advertisement Stage)
What it is
BGP routes selected for advertisement
Includes:
Best BGP routes
Redistributed routes
Key points
Not all local BGP routes are advertised
Subject to outbound policy next
6️⃣ RIB-out (Adj-RIB-Out)
What it is
Routes sent to BGP peers
Built per neighbor
Key points
Outbound route-maps apply here
Communities, AS-PATH prepending happen here
Final control before transmission
Mental model
“What I choose to tell each neighbor”

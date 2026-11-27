---
topic: "snat and routing"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# snat and routing

What must happen to force immediate failover
To force an existing SNATed session to move to another interface, two conditions must be met:
1️⃣ Allow SNAT sessions to re-evaluate their route
2️⃣ Make the alternate route more preferred than the current one
Both are required.
Step 1 — Enable SNAT route change
Configure set snat-route-change enable
✔ Correct
What this does:
Allows existing SNAT sessions to re-check the routing table
Without this, SNAT sessions are pinned to their original interface
This setting exists specifically for ISP failover testing
📘 Fortinet behavior:
SNAT sessions do not change routes unless snat-route-change is enabled.
Step 2 — Make the other ISP the preferred route
Change the priority of the port2 static route to 5
✔ Correct
Why:
Lower priority = higher preference
Changing port2 priority makes it preferred over port1
Once routing preference changes, and SNAT route change is enabled, the session can move

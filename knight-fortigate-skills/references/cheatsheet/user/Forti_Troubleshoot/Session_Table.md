---
topic: "Session Table"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Session Table

Session Table Filters and Clearing Sessions (Multi-VDOM)
1) What the session table means
• FortiGate is stateful. Once a session is created, decisions such as policy match, UTM/IPS/AV, inspection, and helpers are locked to that session.
• If you change a policy or security profile, that change usually applies only to new sessions. Existing sessions continue with the old behavior until cleared.
2) Critical in Multi-VDOM: run commands in the correct VDOM
Sessions are per VDOM. If you run session commands in the wrong VDOM, you will not see or clear the sessions you expect.
To enter the correct VDOM:
config vdom
edit <VDOM_NAME>
Example:
config vdom
edit DMZ_TP
3) Standard workflow (FortiOS 7.6)
Step A — Clear any previous filter (always do this first)
diagnose sys session filter clear
Step B — Set filter(s) (you can stack multiple filters; it becomes AND logic)
• Filter by source IP: diagnose sys session filter src 10.10.13.11
• Filter by destination IP: diagnose sys session filter dst 8.8.8.8
• Filter by protocol number (TCP=6, UDP=17, ICMP=1): diagnose sys session filter proto 6
• Filter by source port: diagnose sys session filter sport 52344
• Filter by destination port: diagnose sys session filter dport 443
• Filter by NAT’d source IP: diagnose sys session filter nsrc <NAT_IP>
• Filter by NAT’d source port: diagnose sys session filter nport <NAT_PORT>
• Filter by policy ID: diagnose sys session filter policy 12
Step C — Check the currently configured filter (very important before clearing)
diagnose sys session filter
Step D — List sessions matching the filter
diagnose sys session list
Step E — Clear sessions matching the filter (targeted clear)
diagnose sys session clear
Important note:
• diagnose sys session clear clears only the sessions that match your filter.
• If your filter is empty, you risk clearing more than intended (depends on platform/build behavior), so always verify the filter first.
4) Clearing all sessions (high impact)
This drops all traffic through that VDOM. Use only when you fully accept the outage.
Command: diagnose sys session clear-all
5) Transparent VDOM notes (FortiOS 7.6)
Transparent VDOMs are very sensitive to session persistence because traffic is forwarded at Layer-2 with interface-based policies. If you change any of the following, you typically must clear sessions to see the effect:
• Enabling or changing IPS/AV/App Control/Web Filter
• Changing SSL inspection behavior
• Adjusting firewall policy that the flow hits
• Fixing wrong srcintf/dstintf direction
• Changing session helper behavior
Best practice for production: clear only the sessions for the impacted host(s) using src/dst filter, not clear-all.
6) What to look for in “diagnose sys session list”
When you list a session, the most useful fields are typically:
• policy_id → confirms which policy matched
• proto → TCP/UDP/ICMP
• state → indicates if it is established (e.g., SEEN_REPLY / ESTABLISHED)
• vd / VDOM context → confirms you’re in the right VDOM
• offload / NPU → indicates hardware offload behavior (platform dependent)

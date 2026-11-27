---
topic: "Session-Based Forwarding"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Session-Based Forwarding

Cheat Sheet — Session-Based Forwarding (FortiOS)
Definition
FortiGate forwards traffic per session, not per packet
Key rules
Route lookup happens once
Decision is stored in the session
Existing sessions ignore routing changes
Sessions drop only if their route disappears
Exam memory rule (one line)
FortiGate routes the first packet, then trusts the session table.
Operational takeaway
If traffic is not following a new route:
Clear sessions
Or wait for sessions to expire
This is normal, not a bug.

---
topic: "OSPF Neighbor State Progression"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# OSPF Neighbor State Progression

🔁 OSPF Neighbor State Progression
```
Down → Init → 2-Way → ExStart → Exchange → Loading → Full
```
🧠 State-by-State Breakdown
<!-- img-text:1 -->
| State | What It Means | What's Happening on the Wire | Common Problems Here |
|---|---|---|---|
| Down | Initial state | No Hello seen yet | Interface down, OSPF disabled |
| Init | Hello received (one-way) | Neighbor seen, but you're not in its Hello | MTU mismatch, Hello params |
| 2-Way | Bidirectional Hello | Routers see each other | Normal on DR-other routers |
| ExStart | Master/Slave election | Decide who sends DBD first | MTU mismatch (very common) |
| Exchange | DB summaries exchanged | DBD packets flowing | Auth mismatch, options mismatch |
| Loading | Missing LSAs requested | LSR → LSU → LSAck | Packet loss, MTU, filtering |
| Full | Databases synchronized | Only Hellos continue | ✅ Healthy adjacency |
<!-- /img-text:1 -->
📦 OSPF Packet Flow (Matches the Diagram)
Hello → Neighbor discovery
DBD (Database Description) → LSDB summaries
LSR (Link State Request) → Ask for missing LSAs
LSU (Link State Update) → Send full LSAs
LSAck (Link State Acknowledgment) → Confirm receipt
Hello (periodic) → Keepalive in Full state
🎯 Key Concepts to Remember
🔹 2-Way ≠ Full
Broadcast / NBMA networks:
DR ↔ BDR ↔ routers go Full
Router ↔ router stays 2-Way
Point-to-Point:
Always goes to Full

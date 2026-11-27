---
topic: "sesson protcol state"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# sesson protcol state

Lesson — Identifying Bidirectional Traffic with proto_state
What this lesson is really testing
This lesson checks whether you can interpret proto_state correctly in the FortiGate session table and determine when traffic is flowing in both directions.
Core concept (Fortinet definition)
proto_state indicates the protocol-specific state of a session.
A session is considered bidirectional when traffic has been seen in both directions.
The meaning of proto_state depends on the protocol (TCP, UDP, ICMP).
Golden rule
<!-- img-text:1 -->
TCP

| proto_state | Meaning | Bidirectional? |
|---|---|---|
| 01 | Established | Yes |
| 05 | Closing / teardown | No guarantee |

UDP

| proto_state | Meaning | Bidirectional? |
|---|---|---|
| 00 | One direction only | No |
| 01 | Both directions seen | Yes |

ICMP

| proto_state | Meaning | Bidirectional? |
|---|---|---|
| 00 | Request only | No |
| 01 | Request + reply | Yes *(not asked here)* |
<!-- /img-text:1 -->
Bidirectional traffic = traffic seen in both directions

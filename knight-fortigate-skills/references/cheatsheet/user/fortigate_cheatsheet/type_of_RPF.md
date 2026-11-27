---
topic: "type of RPF"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# type of RPF

  Strict RPF (“reverse-path-filtering strict”):
A packet is accepted only if the routing table’s best path to the packet’s source IP uses the same interface on which the packet was received.
Protects against IP spoofing and asymmetric-route attacks.
  Loose RPF:
Packet is accepted if there is some route (any outgoing interface) back to the source address.

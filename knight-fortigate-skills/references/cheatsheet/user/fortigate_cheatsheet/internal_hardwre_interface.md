---
topic: "internal hardwre interface"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# internal hardwre interface

🧠 Concept: What is a Hardware Switch?
In FortiGate:
A hardware switch is a virtual interface that logically combines multiple physical ports into a single broadcast domain (Layer 2 switch).
Ports like internal1 to internal7 become members of this hardware switch (e.g., internal).
Think of it like:
A power strip — even though it has 7 sockets (internal1–internal7), they are all connected to one master switch (internal). You don’t control each socket separately unless you unplug it.
🧩 How FortiManager Sees It
In FortiManager:
You can’t map individual members like internal7 in a normalized interface if it’s still part of the switch.
You must map the switch group (e.g., internal), because only the logical switch interface is exposed, not its members.

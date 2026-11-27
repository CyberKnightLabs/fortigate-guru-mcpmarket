---
topic: "What FortiGate Is Actually Doing"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What FortiGate Is Actually Doing

What FortiGate Is Actually Doing (Key Point)
FortiGate is still stateful
FortiGate is still strict
FortiGate is still validating the session
But it separates:
Security state
Forwarding path
Cisco FTD binds both together
FortiGate decouples them safely
The Core Difference (This Is the Missing Piece)
Cisco FTD Model
```
SESSION = 5-tuple + ingress interface + egress interface
```
FortiGate Model
```
SESSION = security state
AUXILIARY SESSION = allowed forwarding variations for the same session
```
So FortiGate does NOT say:
“Anything goes, accept return traffic anywhere”
Instead it says:
“This traffic still belongs to THIS session, but it arrived via a different valid path”

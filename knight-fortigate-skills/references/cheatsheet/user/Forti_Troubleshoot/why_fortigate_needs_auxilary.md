---
topic: "why fortigate needs auxilary"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# why fortigate needs auxilary

Proof From Your Project Slides (Let’s Anchor This)
From your Auxiliary Session slide:
“Two sessions are created in case of a route change:
the main session and an auxiliary session”
This sentence is critical.
What it DOES NOT say:
It does NOT say “new connection”
It does NOT say “policy bypass”
It does NOT say “skip validation”
What it DOES mean:
Same session
Same policy
Same security checks
Multiple validated interface mappings
Why FortiGate Needs This (Technically)
Look at another slide you shared:
Asymmetric Traffic Impact
“When packets of an existing session arrive on different interfaces, they don’t match any existing session on the NP”
Important words:
existing session
don’t match NP session
This is an NPU limitation, not a security choice.
Without auxiliary sessions:
NPU cannot match return packets
Packets go to CPU
Performance collapses
Auxiliary sessions solve NPU lookup, not security logic.
Security Validation Still Happens (Critical)
Here is the proof point you asked for:
From RPF Slide:
“Checks the source IP address”
“Is carried out on the first packet when the session is created”
RPF + policy + session validation still apply.
If traffic is:
Spoofed
From an invalid source
Not matching routing table
You will still see:
```
reverse path check fail, drop
```
Auxiliary session does NOT disable RPF.
Why Cisco FTD Doesn’t Need Auxiliary Sessions
Cisco FTD:
Uses CPU-centric session handling
Less reliance on hardware offload
Enforces strict interface symmetry
FortiGate:
Uses NPU session tables
Needs hardware-friendly session expansion
Supports ECMP / SD-WAN natively
Different hardware philosophy.

---
topic: "diagnose ipsec and npu"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# diagnose ipsec and npu

Teaching Lesson — diagnose vpn tunnel list and NPU Offloading
This question tests how to read IPsec NPU offload status from the tunnel debug output.
It is not about tunnel up/down, DPD, or phase1/phase2 negotiation.
1. Key concept: IPsec offloading on FortiGate
FortiGate can offload IPsec processing to hardware (NP6 / NP7) to reduce CPU load.
There are three possible states for each IPsec SA:
No offload → CPU only
Partial offload → only one direction offloaded
Full offload → both directions offloaded
Ingress (decrypt) and egress (encrypt) are handled independently.
2. Where to look in the output (exam-critical)
The decisive lines are always at the bottom of the tunnel output:
```
npu_flag=02
npu_rgwy=203.0.113.2
npu_lgwy=203.0.113.3
npu_selid=643
dec_npuid=1
enc_npuid=0
```
3. Meaning of dec_npuid and enc_npuid
| Field | Meaning |
|---|---|
| dec_npuid | NPU handling inbound (decrypt) traffic |
| enc_npuid | NPU handling outbound (encrypt) traffic |
Rules:
Value > 0 → offloaded to NPU
Value 0 → not offloaded (CPU)
4. Interpret this specific output
From the exhibit:
```
dec_npuid=1
enc_npuid=0
```
This tells us:
✅ Inbound (decrypt) SA is offloaded to NPU
❌ Outbound (encrypt) SA is NOT offloaded
This is partial IPsec offload
So traffic status is:
Incoming ESP packets → NPU
Outgoing ESP packets → CPU
5. Why this happens (real-world reasons)
Common Fortinet-documented causes:
Asymmetric routing
Different selectors per direction
Replay, fragmentation, or MTU constraints
Hardware limitations
Tunnel created before offload eligibility

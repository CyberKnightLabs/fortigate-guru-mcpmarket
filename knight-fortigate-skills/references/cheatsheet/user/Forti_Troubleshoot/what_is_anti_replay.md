---
topic: "what is anti replay"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# what is anti replay

🛡️ Anti-Replay (IPsec) — FortiGate Lesson
🔍 What “Anti-Replay” Means (Fortinet definition)
Anti-Replay is an IPsec security mechanism that protects VPN tunnels from replay attacks by detecting and discarding duplicate ESP packets.
FortiGate checks the ESP sequence number of every IPsec packet and drops packets that arrive outside the replay window.
This behavior is enabled by default in FortiOS.
📘 Where Anti-Replay Operates
Protocol: IPsec ESP
Layer: Kernel / VPN dataplane
Direction: Inbound traffic
Scope: Per Security Association (SA)
🧠 Why Anti-Replay Exists
Without Anti-Replay:
An attacker could capture encrypted packets
Replay them later
Consume resources or disrupt sessions
With Anti-Replay:
Each ESP packet is accepted once
Old or duplicated packets are rejected
⚙️ How Anti-Replay Works (Step-by-Step)
```
[1] Sender encrypts packet
[2] ESP sequence number is added
[3] Packet sent through tunnel
[4] FortiGate receives packet
[5] Sequence number is checked
[6] Packet is:
    - ACCEPTED (new & valid)
    - DROPPED (duplicate or too old)
```
🔢 Replay Window (Fortinet default behavior)
FortiGate maintains a sliding replay window.
Typical characteristics:
Window size (example): 2048 packets
Allows out-of-order packets
Blocks old or repeated packets
You often see this in diagnostics:
```
replaywin=2048
replaywin_lastseq=00003e00
```
📌 Key Rule (EXAM-CRITICAL)
Anti-Replay allows out-of-order packets but blocks duplicate or stale packets.
🧪 Practical Example
Scenario
VPN tunnel between HQ and Branch
Packet #5000 is received
Attacker replays packet #4500
FortiGate decision:
```
#4500 is outside replay window
```
❌ Packet dropped
Tunnel remains secure
⚠️ When Anti-Replay Can Cause Issues
Anti-Replay is good — but in some networks it can cause problems:
Problematic scenarios
Highly asymmetric routing
Packet reordering by ISP
Load-balanced tunnels
Some SD-WAN + IPsec designs
Symptoms:
VPN up, but traffic drops
Intermittent packet loss
One-way communication
🔧 Anti-Replay Configuration (FortiGate)
Default (recommended)
```
set replay enable
```
Disable (NOT recommended unless required)
```
set replay disable
```
Disabling anti-replay reduces security and should only be done for troubleshooting or specific designs.
<!-- img-text:1 -->
| Feature | Purpose |
|---|---|
| Anti-Replay | Blocks duplicated ESP packets |
| DPD | Detects dead peers |
| NAT-T | Traverses NAT |
| PFS | Key regeneration |
| Rekey | Renews SAs |
<!-- /img-text:1 -->
🧩 Anti-Replay vs Other VPN Features

---
topic: "Debug Flow"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Debug Flow

🧠 Debug Flow — Short & Powerful Cheat Sheet
What Debug Flow REALLY does
```
Debug Flow shows kernel decisions:
• routing
• policy match
• NAT
• drops (exact reason)
```
If the sniffer shows where the packet went,
debug flow shows WHY it was allowed or dropped.
🚀 Minimal Safe Debug Flow Setup (Always Use This)
1️⃣ Enable useful output (do this once)
```
diagnose debug flow show function-name enable
→ shows internal kernel functions
diagnose debug flow show iprope enable
→ shows firewall policy matching
```
2️⃣ Set a filter (MANDATORY – never skip)
Filter by source IP (most common):
diagnose debug flow filter addr 10.1.10.1
Or destination:
diagnose debug flow filter addr 8.8.8.8
Or both (best):
diagnose debug flow filter saddr 10.1.10.1
diagnose debug flow filter daddr 8.8.8.8
3️⃣ Start debug (limit packet count!)
```
diagnose debug enable
diagnose debug flow trace start 10
```
➡ 10 packets is usually enough
➡ Never use unlimited in production
4️⃣ Stop & clean up (VERY IMPORTANT)
```
diagnose debug flow trace stop
diagnose debug disable
diagnose debug reset
```
<!-- img-text:1 -->
Example session (CLI screenshot, transcribed):
```
FortiGate A # diagnose debug flow filter addr 10.0.11.50
FortiGate A # diagnose debug flow filter port 443
FortiGate A # diagnose debug flow show function-name enable
show function name
FortiGate A # diagnose debug flow trace start 10
FortiGate A # diagnose debug enable
```
<!-- /img-text:1 -->
🚫 Common Debug Flow DROP Messages (What They REALLY Mean)
❌ “Denied by forward policy check (policy 0)”
Meaning:
• No firewall policy allows the traffic
OR
• Policy exists but disclaimer/auth not accepted
Fix:
✔ Check policy order
✔ Check source/destination/interface
✔ Check auth / captive portal
❌ “Denied by quota check”
Meaning:
• Traffic shaping dropped the packet
Fix:
✔ Check traffic shaper
✔ Check per-IP / shared shaper limits
❌ “No matching IPsec selector, drop”
Meaning:
• Traffic does not match Phase-2 selectors
Fix:
✔ Check source/destination subnet in Phase-2
✔ Check NAT-T / proxy-ID mismatch
❌ “reverse path check fail, drop”
Meaning:
• FortiGate received packet on an interface
• Return path lookup points to a different interface
Classic causes:
• Asymmetric routing
• Wrong default route
• Missing policy route
Fix:
✔ Check routing table
✔ Check policy routes
✔ Check multiple WAN paths
❌ “iprope_in_check() check failed, drop”
Meaning:
Traffic is destined to the FortiGate itself (local traffic), but:
Possible reasons:
• Service not enabled on interface
• Wrong management port (SSH/HTTPS changed)
• Source IP not in trusted hosts
• Local-in policy denies it
Fix:
✔ Check interface admin access
✔ Check trusted hosts
✔ Check local-in policy
<!-- img-text:2 -->
GUI screenshot (FortiGate-70G), transcribed:
- GUI path: Network > Diagnostics > tab "Debug flow" (next to "Packet capture").
- Notice shown on the page: "NPU hardware acceleration must be disabled on the respective firewall policy to see all packets. To do so, set "auto-asic-offload" to "disable" in the CLI."
- Fields: Number of packets (example 100); Filters toggle; Filter type Basic | Advanced; IP type IPv4 | IPv6; IP address; Port; Protocol (Any).
- Button: "Start debug flow".
<!-- /img-text:2 -->

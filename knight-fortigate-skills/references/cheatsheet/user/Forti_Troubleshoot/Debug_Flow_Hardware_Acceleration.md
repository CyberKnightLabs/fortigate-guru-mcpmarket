---
topic: "Debug Flow & Hardware Acceleration"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Debug Flow & Hardware Acceleration

🚦 FortiGate Debug Flow & Hardware Acceleration
🔍 Debug Flow — What It Is
```
Debug Flow shows kernel-level forwarding decisions:
```
Routing lookup
Firewall policy match
NAT / IPsec / local-in decisions
Where and why a packet is dropped
Use it when:
Traffic is dropped but policies look correct
Packet sniffer shows traffic but sessions don’t establish
IPsec / routing / local-in issues
▶️ Enable Debug Flow (Recommended Order)
1️⃣ Show internal function names (VERY useful)
diagnose debug flow show function-name enable
2️⃣ Show firewall policy match decisions
diagnose debug flow show iprope enable
3️⃣ Apply a filter (ALWAYS filter!)
Example: filter by source IP
diagnose debug flow filter addr 10.1.10.10
Example: filter by destination IP
diagnose debug flow filter addr 8.8.8.8
Example: filter by port
diagnose debug flow filter port 443
4️⃣ Enable debug output
diagnose debug enable
5️⃣ Start the trace (packet count)
diagnose debug flow trace start 100
6️⃣ Stop and clean up
diagnose debug flow trace stop
diagnose debug disable
diagnose debug reset
🚫 Common Debug Flow Blocking Messages (What They REALLY Mean)
❌ Denied by forward policy check (policy 0)
Meaning:
No firewall policy allows the traffic
OR
Policy exists but disclaimer is enabled and not accepted
Fix:
Verify policy order and interfaces
Check disclaimer settings
❌ Denied by quota check
Meaning:
Traffic shaping or bandwidth limit dropped the packet
Fix:
Check traffic shaper and per-IP limits
❌ No matching IPsec selector, drop
Meaning:
Source or destination IP is NOT included in Phase-2 selectors
Fix:
Update IPsec Phase-2 local/remote subnets
❌ Reverse path check fail, drop
Meaning:
Asymmetric routing
Source IP not reachable via incoming interface
Fix:
Check routing table
Disable RPF temporarily (for testing only)
❌ iprope_in_check() check failed, drop
Meaning:
Traffic is destined to FortiGate itself (management traffic) but:
Service not enabled on interface
Wrong TCP port
Source IP not in trusted hosts
Local-in policy denies traffic
Fix:
Check interface admin access
Check local-in policies
🚀 Hardware Acceleration (NPU) — Why Debug Sometimes Shows Nothing
⚠️ Important Behavior
Packet sniffer and debug flow DO NOT see offloaded traffic
NPU (NP6 / NP7) bypasses CPU after session establishment
If you see:
Session exists
But no debug/sniffer output
👉 Traffic is hardware-offloaded
🧪 Disable Hardware Acceleration — Per Firewall Policy (Best Practice)
Use this only for troubleshooting.
Disable NPU offload for ONE policy:
config firewall policy
edit <POLICY_ID>
set auto-asic-offload disable
end
Re-enable after troubleshooting:
config firewall policy
edit <POLICY_ID>
set auto-asic-offload enable
end
✅ This is the ONLY supported way for NP7.
🌍 Disable Hardware Acceleration — Global (NOT recommended in production)
🔎 Find NPU IDs
```
diagnose npu np6 port-list
```
Example output shows:
np6_1 → ports assigned to that NPU
🚫 Disable NP6 fastpath (diagnose mode)
```
diagnose npu np6 fastpath disable <ID>
```
🚫 Disable NP6 fastpath (config mode)
```
config system npu
set fastpath disable
end
```
⚠️ After this:
CPU processes ALL packets
Sniffer + debug flow will work
High CPU usage expected
🧠 Troubleshooting Workflow (Golden Path)
1️⃣ Sniffer shows traffic?
→ Yes → Continue
→ No → Routing / interface issue
2️⃣ Session exists but traffic fails?
→ Check session flags (npu, dirty, block)
3️⃣ Debug flow shows nothing?
→ Disable offload on policy
4️⃣ Debug flow shows drop reason
→ Fix policy / route / IPsec / local-in
🧩 Real Example
Problem:
Ping to 8.8.8.8 fails, session exists, sniffer shows nothing
Fix:
Disable auto-asic-offload on policy
Run debug flow
See: reverse path check fail
Fix routing asymmetry
Re-enable offload

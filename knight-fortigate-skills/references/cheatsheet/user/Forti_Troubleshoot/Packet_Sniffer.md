---
topic: "Packet Sniffer"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Packet Sniffer

🔍 Packet Sniffer — Short, Practical Cheat Sheet (with CLI)
Basic command format
```
diagnose sniffer packet <interface> '<filter>' <level> <count> <timestamp> <frame-size>
```
You almost never need all parameters.
🧭 Capture on all interfaces (most common)
```
diagnose sniffer packet any 'host 8.8.8.8 and icmp' 4 4
```
What this gives you:
• Full path (LAN → WAN → WAN → LAN)
• Human-readable output
• Stops after 4 packets
Perfect for ping testing.
🎯 Filter examples (copy & adapt)
Ping troubleshooting
diagnose sniffer packet any 'icmp' 4 10
Single host TCP
diagnose sniffer packet any 'host 10.1.10.1 and tcp' 4 20
HTTPS only
diagnose sniffer packet any 'tcp port 443' 4 20
DNS
diagnose sniffer packet any 'udp port 53' 4 20
📊 Level selection (don’t overthink it)
Routing / NAT path (fastest)
diagnose sniffer packet any 'host 8.8.8.8' 1 10
Human-readable ports (most used)
diagnose sniffer packet any 'host 8.8.8.8' 4 10
Deep inspection (slow, last resort)
diagnose sniffer packet any 'host 8.8.8.8' 6 10
Rule:
➡ Start with level 4, drop to 1 if firewall is busy.
🔢 Count (protect your CPU)
Ping test
4 packets
TCP handshake
10 packets
Application issue
20–50 packets
Example:
diagnose sniffer packet any 'tcp port 22' 4 10
⏱ Timestamp (log correlation)
Local time (default)
diagnose sniffer packet any 'icmp' 4 4
UTC time (recommended with logs / TAC)
diagnose sniffer packet any 'icmp' 4 4 a
⚠️ “Packets dropped by kernel” — what to do
If you see:
• “X packets dropped by kernel”
Fix it immediately:
• Narrow filter
• Lower level
• Reduce count
Example fix:
Instead of
diagnose sniffer packet any 'icmp' 6 0
Use
diagnose sniffer packet any 'host 8.8.8.8 and icmp' 4 10
🧠 Fast Diagnosis Examples (Real Life)
❌ Routing or policy issue
Command:
diagnose sniffer packet any 'host 8.8.8.8' 4 10
Result:
• LAN in seen
• WAN out missing
Conclusion:
➡ Routing or policy problem
❌ SNAT missing
Command:
diagnose sniffer packet any 'host 8.8.8.8' 4 10
Result:
• LAN in src = 10.1.10.1
• WAN out src = 10.1.10.1
Conclusion:
➡ SNAT not applied
❌ Return traffic missing
Command:
diagnose sniffer packet any 'host 8.8.8.8' 4 10
Result:
• WAN out seen
• WAN in missing
Conclusion:
➡ Upstream or asymmetric routing issue
🧾 Golden Rule (Remember This)
Sniffer shows WHERE FortiGate sent the packet.
If you know that, you know the problem.
<!-- img-text:1 -->
GUI screenshot (FortiGate-70G):
Network > Diagnostics > Packet capture tab (URL: 10.71.10.82/network/diagnostics?vdom=dmz&type=packet-capture). Callout 1 points to "Diagnostics" in the Network menu; callout 2 points to the "Packet capture" tab (next to "Debug flow").
Button: "+ New packet capture". Existing capture card "DMZ_71_dmz": Completed, 2025/12/16; Interface: DMZ_INTERNET (text cut off); Max packets: 4; Ports: 22; Protocols: TCP; Deletion date: 2025/12/17.
<!-- /img-text:1 -->
If you want, next I can give:
• 🔀 Sniffer vs Flow Debug (short & clear)
• 🧱 Transparent VDOM sniffer examples
• 🔥 SNAT + route change failure walkthrough
IN GUI:

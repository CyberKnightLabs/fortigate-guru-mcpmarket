---
topic: "Life of a Packet -ingress"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Life of a Packet -ingress

🚪 Life of a Packet — Ingress (Cheat Sheet)
Follow this exact order. If a packet fails any step, it is dropped immediately.
📥 1. Ingress
Packet arrives on an interface.
📊 2. Rate / In-Bandwidth Check
Packet rate > interface inbandwidth?
• Yes → DROP
• No → continue
Purpose: basic protection against bursts and floods.
🧨 3. DoS Policy Check
DoS policy matched and violated?
• Fail → DROP
• Pass → continue
Purpose: SYN flood, UDP flood, ICMP flood, etc.
🔁 4. RPF Check (Reverse Path Forwarding)
Source IP reachable via the same interface?
• Fail → DROP
• Pass → continue
Purpose: anti-spoofing.
🧾 5. IP Header Integrity
Malformed / invalid IP header?
• Fail → DROP
• Pass → continue
Purpose: sanity check (length, checksum, flags).
🎯 6. Traffic Terminating on FortiGate?
Is the destination the FortiGate itself?
Yes → Local-In processing
• Inbound VPN
• Web proxy
• DNS
• Admin access
No → continue
🚦 7. Routing + Firewall Policy
Packet is forwarded to:
• Routing lookup
• Firewall policy matching
• Session creation
🧠 One-Line Memory Hook (NSE7 Gold)
Ingress = Rate → DoS → RPF → IP sanity → Local-In or Policy
<!-- img-text:1 -->
Diagram titled "Life of a Packet—Ingress" (flowchart):
- "Ingress" -> "Packet rate > inbandwidth": yes -> "Packet dropped"; no -> "DoS".
- "DoS": failed -> "Packet dropped"; pass -> "RPF check".
- "RPF check": failed -> "Packet dropped"; "pass or not first packet" -> "IP header integrity".
- "IP header integrity": failed -> "Packet dropped"; pass -> "Traffic terminating at the FortiGate?".
- "Traffic terminating at the FortiGate?": yes -> "Inbound VPN / Web proxy / DNS / Admin access"; no -> "To routing and firewall policy".
<!-- /img-text:1 -->

---
topic: "What Is SDWAN?"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What Is SDWAN?

What Is SD-WAN? (Fortinet’s Perspective)
SD-WAN, or Software-Defined Wide Area Network, is Fortinet’s solution to intelligently steer WAN traffic across multiple connectivity paths (like MPLS, broadband, LTE) based on application-awareness and performance metrics.
From the document:
“SD-WAN allows WAN path control based on application type and performance SLAs, improving WAN efficiency and user experience.”
— FortiOS 7.6.3 Admin Guide
🔸 Key Concepts:
1. Software-defined traffic steering
As shown in your slide:
Application-aware routing (identify apps like Zoom, Teams)
Dynamic path selection (based on jitter, latency, loss)
Protocol/service matching (e.g., steer DNS or VoIP differently)
Fortinet identifies applications using deep packet inspection (DPI) and routes traffic according to pre-defined or custom rules.
2. Secure SD-WAN
This isn't just SD-WAN—Fortinet embeds security directly into the SD-WAN solution:
Built-in NGFW (next-gen firewall)
Application control
IPS (Intrusion Prevention)
Web filtering, SSL inspection
“Unlike pure-play SD-WAN vendors, Fortinet tightly integrates SD-WAN with security.”
🔸 Benefits of Fortinet SD-WAN:
Based on both your slide and the admin guide:
✅ Efficient WAN use (maximize throughput across available links)
🚀 Improved application performance (steer real-time apps over better links)
💸 Reduced cost (offload from MPLS to broadband where suitable)
🔐 Security with performance (security inspection without needing extra hardware)
Shall we continue to the SD-WAN Use Cases next, like Direct Internet Access and Remote Internet Access?

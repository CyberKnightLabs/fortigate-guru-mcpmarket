---
topic: "AV- protocol option"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# AV- protocol option

Instructor-Level Explanation: Protocol Options in FortiGate
🔹 Where to Find It
You apply protocol options when editing or creating a Firewall Policy:
```
Policy & Objects > Firewall Policy > Protocol Options
```
This allows you to control how FortiGate handles specific protocols, like HTTP, FTP, POP3, DNS, etc., especially under proxy inspection.
🔧 Breakdown of the Configuration Menus
🔹 Name
✅ What: The name of your Protocol Options Profile
📚 Why: You’ll reference this in your firewall policies under the Protocol Options dropdown.
🧠 Trainer tip: Use descriptive names, e.g., http-clean, ftp-restrict, so others know what the profile does.
🔹 Protocol Port Mapping (Very Important for Proxy Mode)
| Field | What It Does | When You Use It |
|---|---|---|
| HTTP, SMTP, POP3, etc. | These are application-layer protocols that FortiGate can inspect deeply. | When you're filtering or scanning app-level traffic. |
| Any vs Specify | If “Any” is selected, FortiGate inspects traffic regardless of port. If “Specify” is selected, FortiGate only inspects if the traffic is on that port. | Use Specify if you're trying to reduce inspection overhead or ensure security by exact port mapping. |
FTP: Specify → 21,222,23
This means FortiGate will only inspect FTP traffic on ports 21, 222, or 23.
🔥 Note: Port mapping works ONLY in Proxy Mode, because proxy-based inspection can identify app-layer protocols reliably even when multiplexed over specific ports.
How to Teach Best Practices for Protocol Options
<!-- img-text:1 -->
| Situation | Instructor Recommendation |
|---|---|
| You want deep inspection on common protocols | Use Proxy mode + "Specify" only the needed ports |
| You want high throughput and low latency | Use Flow mode + leave ports on "Any" |
| Users report download stalls | Enable “Comfort Clients” |
| You're seeing logs of skipped files | Check “Log Oversized Files” and increase max scan size if safe |
<!-- /img-text:1 -->

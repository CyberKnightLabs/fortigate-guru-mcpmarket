---
topic: "FortiGuard Troubleshooting Tips"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGuard Troubleshooting Tips

🔐 FortiGuard Troubleshooting Tips
Quick Cheat Sheet
🌐 🧭 Management VDOM Connectivity
Question: Can the management VDOM reach the Internet?
✔️ Why it matters
All FortiGuard traffic originates from the management VDOM
Traffic VDOMs never talk to FortiGuard directly
✔️ Check
Default route in management/root VDOM
Outbound HTTPS (TCP 443) allowed
🌍 🔎 DNS Resolution Check
DNS must work unless a proxy is used
Required FQDNs
🦠 Antivirus & IPS
update.fortiguard.net
🌐 Web Filtering & Antispam
service.fortiguard.net
✔️ Failure symptoms
AV/IPS not updating
Web filter shows “rating unavailable”
⏳ 🪪 FortiGuard Contract Sync Delay
Licensing updates are NOT instant
✔️ Normal behavior:
⏱️ 1–2 hours to propagate
⏱️ Up to 24 hours in rare cases
✔️ Common mistake:
Assuming license failure immediately after renewal
🚨 🧠 Common Misdiagnosis to Avoid
❌ “FortiGuard is down”
✔️ Reality: Contract not synced yet
❌ “Traffic VDOM can’t reach FortiGuard”
✔️ Reality: Management VDOM routing issue
❌ “DNS works for users, so FortiGuard is fine”
✔️ Reality: FortiGate DNS may be different

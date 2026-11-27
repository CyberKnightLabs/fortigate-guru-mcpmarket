---
topic: "FortiGuard Web Filtering"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGuard Web Filtering

🌐 FortiGuard Web Filtering
Category Lookup & Troubleshooting — Cheat Sheet
🔍 🏷 Web Filter Category Lookup (FortiGuard Portal)
Purpose
Verify how FortiGuard categorizes a URL before troubleshooting
https://www.fortiguard.com/threatintel-search
Compare portal result with FortiGate behavior
How
Enter domain (e.g. fortinet.com)
Select FortiOS version
Review:
Category
Category group
Database version
📌 Key point
Portal shows the authoritative FortiGuard category
FortiGate should match unless:
Cache issue
DB out of date
Override exists
🧠 🛠 Web Filtering Troubleshooting Flow
1️⃣ Get Specifics
🔗 Which URL(s)?
🎯 Consistent or random?
👥 All users or specific users?
➡️ Vague issues = impossible troubleshooting
2️⃣ 📜 Check Logs First
Was traffic:
🚫 Blocked intentionally?
🟡 Monitored?
Check:
Web filter logs
Policy logs
➡️ Logs tell you policy intent vs result
3️⃣ 🔐 Authentication Check
Is user-based policy involved?
Validate:
User/group mapping
FSSO / SSO status
Wrong user = wrong policy = wrong category action
4️⃣ 🔁 Attempt Reproduction
Reproduce with:
Same user
Same policy
Same device
Run real-time debug during test
➡️ Real-time debug = source of truth
🧪 🔧 Real-Time Debug Reminder
Use while reproducing the issue:
Confirms:
URL sent to FortiGuard
Category returned
Action applied

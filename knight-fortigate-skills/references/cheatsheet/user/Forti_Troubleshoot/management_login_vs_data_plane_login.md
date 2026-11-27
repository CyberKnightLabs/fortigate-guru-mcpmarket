---
topic: "management login vs data-plane login"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# management login vs data-plane login

👤 Why “Firewall Users = 0” While You Are Logged In as Admin
<!-- img-text:1 -->
GUI screenshot (model not visible):
Dashboard widget "Firewall Users", tab "Count", showing "0 Users".
<!-- /img-text:1 -->
🔑 Key Concept (Very Important)
There are two completely different identities on a FortiGate:
🧑‍💼 1) Administrative users (Management plane)
Local admin
LDAP admin
TACACS+/RADIUS admin
Used for GUI / SSH / API access
Visible in:
Admin sessions
Logs
❌ NOT visible in Firewall User Monitor
👥 2) Firewall authenticated users (Data plane)
Firewall authentication
Identity-based policies
FSSO users
Captive portal users
Proxy authentication
✅ Visible in Firewall User Monitor

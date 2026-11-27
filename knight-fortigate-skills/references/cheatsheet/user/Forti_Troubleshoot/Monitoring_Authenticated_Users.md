---
topic: "Monitoring Authenticated Users"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Monitoring Authenticated Users

👤 Monitoring Authenticated Users — Cheat Sheet
🎯 What Is This About?
🔐 FortiGate tracks authenticated users for:
Identity-based firewall policies
FSSO / local / firewall authentication
Visibility and accountability (who did what)
This applies to:
Firewall authentication
Proxy authentication
FSSO (Collector Agent / DC Agent)
Local & remote user databases
🖥️ GUI Monitoring (Fast & Visual)
📍 Path:
Dashboard → Firewall User Monitor
👀 What You Can See
👤 User Name
🌐 IP Address
👥 User Group
⏱️ Session Duration
📊 Traffic Volume
🔑 Authentication Method (Firewall / Proxy / FSSO)
<!-- img-text:1 -->
GUI screenshot (FortiGate-70G, v7.6.5):
Dashboard > Status > + Add widget opens the "Add Dashboard Widget" panel.
- Under "User & Authentication" the widgets are: Assets ("Monitor connected assets."), Assets - FortiClient ("Monitor FortiClient assets."), Firewall Users ("Monitor logged in users."), FortiGuard Quota ("Monitor FortiGuard Web Filter quotas."), Identities ("Monitor detected user identities."), Matched Devices ("Monitor VLANs assigned to devices by FortiSwitch NAC policies."), Top Admin Logins ("Show admin logins aggregated by admin.").
- Other widgets visible above: FortiSandbox Files, Quarantine, Top Endpoint Vulnerabilities, Top Failed Authentication; below under "WiFi": Channel Utilization, Clients By FortiAP, FortiAP Status.
- VDOM: root, user admin.
<!-- /img-text:1 -->
🛠️ Useful GUI Actions
🔍 Search for a specific user
⛔ Deauthenticate (force logout)
📈 Quickly spot high-traffic users
🧭 Validate identity-based policy hits
🧑‍💻 CLI Monitoring (Deep & Precise)
🔎 Show All Authenticated Users
➡️ Run:
```
diagnose firewall auth list
```
This shows:
User IP ↔ username mapping
Source MAC address
Authentication type (fw / proxy)
Session duration & idle time
Packet and byte counters
User group membership
🎯 Filtering Authenticated Users (VERY Useful)
🧹 Clear Existing Filters
```
diagnose firewall auth filter clear
```
🌐 Filter by Source IP
```
diagnose firewall auth filter source IP_ADDRESS
```
Example use:
Find who is using a suspicious IP
👤 Filter by User
```
diagnose firewall auth filter user USERNAME
```
Example use:
Investigate a specific user’s sessions
👥 Filter by Group
```
diagnose firewall auth filter group GROUP_NAME
```
Example use:
Validate group-based firewall policy behavior
🧾 Filter by Policy
```
diagnose firewall auth filter policy POLICY_ID
```
Example use:
See which users matched a specific policy
🖧 Filter by MAC Address
```
diagnose firewall auth filter mac MAC_ADDRESS
```
Example use:
DHCP IP change but same endpoint
🔑 Filter by Authentication Method
```
diagnose firewall auth filter method fw | proxy | fsso
```
Example use:
Separate firewall auth from FSSO users
🧠 How to Read CLI Output (Key Fields)
src_mac → physical device identity
type: fw → firewall authentication
duration → total authenticated time
idled → idle time since last traffic
expire / allow-idle → auth timeout logic
packets / bytes → traffic usage
group_name → identity policy match
📌 If a user is not listed → they are NOT authenticated

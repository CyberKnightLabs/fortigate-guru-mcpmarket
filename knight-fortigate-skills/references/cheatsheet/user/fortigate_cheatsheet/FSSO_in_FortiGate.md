---
topic: "FSSO in FortiGate"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FSSO in FortiGate

FSSO in FortiGate – Mini Training + Troubleshooting Cheat Sheet
📘
What is FSSO (Fortinet Single Sign-On)?
FSSO allows FortiGate to apply firewall policies based on Active Directory (AD) user identity, without prompting users for credentials. It does this by:
Monitoring logons via a Collector Agent on your domain controller.
Mapping IP addresses to AD usernames/groups.
<!-- img-text:1 -->
⚠️ Common Problems in FSSO Setups

| Problem | Cause |
|---|---|
| Policies applying to wrong users | User is in multiple groups (e.g., `Domain Users`, `guestUsers`) |
| OU not visible / group not matched | FSSO group filter not configured |
| Correct user logs in but wrong policy hits | FortiGate caches old session or groups |
| Session doesn’t update on re-login | Logoff not detected or cache not refreshed |
| Group doesn’t show up on FortiGate | FSSO not sending it (due to missing filter) |
<!-- /img-text:1 -->
Sending that mapping to FortiGate for real-time policy enforcement.
<!-- img-text:2 -->
GUI screenshot (Windows FSSO Collector Agent, "Fortinet Single Sign On Agent Configuration"):
- Collector Agent Status: RUNNING
- Monitoring user logon events: checked; Support NTLM authentication: checked
- Listening ports: FortiGate 8000, FortiGate SSL 8001, DC Agent 8002, DCAgent SSL 8003; Enable SSL: unchecked; Preshared key: empty
- Logging: Log level Debug, Log file size limit(MB) 100; Log logon events in separate logs: checked
- Authentication: Require authenticated connection from FortiGate: checked; Password: (masked)
- Timers: Workstation verify interval (minutes) 5; Dead entry timeout interval (minutes) 480; IP address change verify interval (seconds) 60; Cache user group lookup result: unchecked; Cache expire in (minutes) 60 (greyed out)
- Common Tasks buttons: Show Service Status, Show Monitored DCs, Show Logon Users, Select Domains To Monitor, Set Directory Access Information (circled), Set Group Filters, Set Ignore User List, Sync Configuration With Other Agents, Export Configuration
- Bottom buttons: Advanced Settings, Save&close, Apply, Default, Help

Text between screenshots: "changes by selecting the 'OK' button."

Second dialog "Set Directory Access Information": AD access mode: Advanced. Text: "In Advanced mode, user group is shown in format "cn=mygroup,ou=Finance,dc=mycompany,dc=com". You need to config the LDAP access in Advanced mode." Buttons: Advanced Setting..., OK, Cancel.
<!-- /img-text:2 -->
Key Best Practices for Reliable FSSO
✔️ 1.
Use Group Filters in FSSO Agent
Only send specific, relevant groups (e.g., adminUser, guestUsers) — avoid sending generic groups like Domain Users.
How to set:
FSSO GUI → Set Group Filter → Add:
CN=adminUser,OU=LAB,DC=fortilab,DC=local
CN=guestUsers,OU=LAB,DC=fortilab,DC=local
✔️ 2.
Disable Group Lookup Caching for Testing
In the FSSO GUI:
Uncheck “Cache user group lookup result”
Or set cache expiry to 1 minute
✔️ 3.
Use Accurate Group Bindings in FortiGate
Always browse and select groups when creating user groups in FortiGate. Avoid typing group names manually.
✔️ 4.
Avoid Matching by ‘Domain Users’
This group is assigned to everyone and causes policy overlap.
✔️ 5.
Match Policies by Most Specific Group First
FortiGate applies policies top-down — so put the most specific deny/allow rules on top.
🔧
FSSO Command Cheat Sheet
🔄
Session & Group Refresh

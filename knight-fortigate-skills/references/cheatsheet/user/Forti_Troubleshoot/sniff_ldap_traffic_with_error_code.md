---
topic: "sniff ldap traffic with error code"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# sniff ldap traffic with error code

★ FortiGate LDAP Debug — Sniffer Tool Cheat Sheet
🕵️ Purpose
Use the packet sniffer to observe LDAP traffic between FortiGate and Active Directory, especially when bind fails.
▶ Core Sniffer Command (LDAP)
🔍 diagnose sniffer packet any "port 389" 3
▶ What This Command Means
🧠 any
→ Capture on all interfaces
🧠 "port 389"
→ Filter LDAP traffic (regular LDAP)
🧠 3
→ Verbosity level (headers + summary, readable)
<!-- img-text:1 -->
| AD code | Description |
|---|---|
| 0x525 | user not found |
| 0x52e | invalid credentials |
| 0x530 | not permitted to logon at this time |
| 0x531 | not permitted to logon from this workstation |
| 0x532 | password expired |
| 0x533 | account disabled |
| 0x701 | account expired |
| 0x773 | user must reset password |
| 0x775 | account locked out |

| LDAP Error | Description |
|---|---|
| 0 | SUCCESS |
| 2 | PROTOCOL ERROR |
| 7 | AUTH METHOD NOT SUPPORTED |
| 16 | NO SUCH ATTRIBUTE |
| 21 | INVALID SYNTAX |
| 32 | NO SUCH OBJECT |
| 34 | INVALID DN SYNTAX |
| 49 | INVALID CREDENTIALS/ ACCOUNT DISABLED |
| 50 | LDAP INSUFFICIENT ACCESS |
<!-- /img-text:1 -->

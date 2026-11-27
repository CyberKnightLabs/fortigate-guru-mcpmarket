---
topic: "FortiGuard Update Status"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGuard Update Status

🔐 FortiGuard Update Status
```
diagnose autoupdate versions — Quick Cheat Sheet
```
🎯 What This Command Does
Shows the current status of FortiGuard update components on the FortiGate, including:
AV engine version
Virus signature versions
Extended (IPS/AV extended) package
License validity
Last update source and time
Result of the last update attempt
➡️ Read-only status command (no traffic generated)
🧩 Output Sections Explained
🛠 AV Engine
Engine version currently running
Must be compatible with FortiOS version
Updated less frequently than signatures
Key fields:
Version → AV engine build
Contract Expiry Date → License validity
Last Update Attempt → Last check to FortiGuard
🦠 Virus Definitions
Actual malware signature database
Updated very frequently
Key fields:
Version → Signature DB version
Last Updated using manual update → How DB was installed
Result: No Updates → Already up to date
<!-- img-text:1 -->
```
Scheduled update: disable
Virus definitions update: enable
IPS definitions update: enable
DLP Signature status:
        DLP signature json file not found.

FortiGate-70G (global) # diagnose autoupdate versions

AV Engine
---------
Version: 7.00048 signed
Contract Expiry Date: Sun Sep  5 2027
Last Updated using manual update on Mon Sep 29 22:35:00 2025
Last Update Attempt: n/a
Result: Updates Installed

Virus Definitions
---------
Version: 1.00000 signed
Contract Expiry Date: Sun Sep  5 2027
Last Updated using manual update on Mon Apr  9 19:07:00 2018
Last Update Attempt: n/a
Result: Updates Installed

Extended set
---------
Version: 1.00000 signed
Contract Expiry Date: Sun Sep  5 2027
Last Updated using manual update on Mon Apr  9 19:07:00 2018
Last Update Attempt: n/a
Result: Updates Installed
```
<!-- /img-text:1 -->

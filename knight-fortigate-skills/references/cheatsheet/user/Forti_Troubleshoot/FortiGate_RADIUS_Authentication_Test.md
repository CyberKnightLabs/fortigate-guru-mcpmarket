---
topic: "FortiGate RADIUS Authentication Test"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate RADIUS Authentication Test

★ FortiGate RADIUS Authentication Test — Cheat Sheet
🔐 Purpose
Test RADIUS authentication from the FortiGate CLI using a configured RADIUS server object.
▶ CLI Test Command
🔍 diagnose test authserver radius <RADIUS_NAME> <scheme> <username> <password>
▶ What Each Parameter Means
🧩 RADIUS_NAME
→ Name of the RADIUS server object configured on FortiGate
Example: radius-ad, corp-radius
🧩 scheme
→ Authentication method used by RADIUS
Supported values:
chap
pap
mschap
mschap2
🧩 username
→ RADIUS username
🧩 password
→ RADIUS password
▶ Example Command
✔ Using MS-CHAPv2 (most common with AD)
```
diagnose test authserver radius corp-radius mschap2 forti <password>
```
▶ How to Choose the Correct Scheme
🟢 mschap2
→ Windows AD + NPS (most common, recommended)
🟡 mschap
→ Legacy AD environments
🟠 chap
→ Non-AD RADIUS servers
🔴 pap
→ Plain-text (use only with secure transport)

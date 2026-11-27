---
topic: "How to Investigate an Infection"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# How to Investigate an Infection

🧪 How to Investigate an Infection — Cheat Sheet
✅ 1️⃣ Verify Antivirus Is Working (Baseline Test)
Use EICAR test file
URL: eicar.org
Purpose:
Confirms AV engine + policy + inspection path are functioning
Expected result:
File is blocked
Log shows EICAR-Test-File
📌 If EICAR is NOT detected → stop here (AV not operational)
🔍 2️⃣ Could FortiGate Detect This Malware?
Use FortiGuard Online Scanner
URL:
https://www.fortiguard.com/faq/onlinescanner
What this tells you
Whether FortiGuard AV database already detects the file
Which AV database & engine version contains detection
Look for:
Antivirus DB version
Engine version
Detection name (or clean)
🧠 3️⃣ Interpret the Result
✔️ Detected Online
➡️ FortiGate should detect it if:
Same or newer AV DB version
Correct AV profile applied
Correct inspection (SSL deep inspection if HTTPS)
```
Next step:
```
Verify FortiGate AV DB version:
```
diagnose autoupdate versions
```
❌ NOT Detected Online
➡️ Expected behavior if:
New / zero-day malware
Zoo / research sample
Detection pending
✅ Action:
Submit file to FortiGuard Labs
Include:
File hash
Traffic method (HTTP / HTTPS / SMTP / etc.)
FortiGate model & FortiOS version
🧩 4️⃣ Identify Which AV Database Matters
| Database | Coverage |
|---|---|
| Extended DB (default) | Active + recently active malware |
| Extreme DB | Extended DB plus zoo malware |
📌 Online scanner usually reflects Extended DB first
⚠️ Common Reasons FortiGate Didn’t Detect (Even If Online Did)
❌ SSL deep inspection not enabled (HTTPS traffic)
❌ Password-protected archive
❌ Archive depth / size limits exceeded
❌ AV profile not applied to policy
❌ Different AV DB version than online scanner

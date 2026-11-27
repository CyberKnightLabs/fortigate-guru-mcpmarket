---
topic: "antivirus function +CDR"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# antivirus function +CDR

How Fortinet Antivirus Works
FortiGate's antivirus engine scans content using signature-based detection from FortiGuard.
It dynamically updates with the latest threat signatures — so it's not static like traditional AV.
Scanning is done in a specific order to optimize performance and reduce false positives.
✅ Order of Scanning (shown in Slide 1)
Antivirus Scan – Detects known viruses/malware via FortiGuard signatures.
Grayware Scan – Identifies non-malicious but potentially unwanted software (toolbars, adware).
AI Scan – Uses machine learning for heuristic and behavior-based scanning, ideal for unknown threats.
💡Trainer Tip: Always emphasize to students that scanning order matters — a hit in step 1 may prevent further scanning if configured to block.
🔬 Standard Techniques Used by Fortinet (Slide 2)
🧬 Signature-Based Detection
The most common technique.
Matches known malware fingerprints using FortiGuard.
Best for: Well-known threats with identifiable payloads.
🌡️ Virus Outbreak Prevention
Proactive protection during outbreak events.
Blocks files based on outbreak signatures before full verification.
Instructor note: Think of this like a temporary quarantine during a global pandemic.
📄 External Malware Block List
Uses third-party intelligence feeds or custom lists.
Allows importing external blacklists (e.g. from threat intelligence platforms).
Ideal for: Organizations that use curated external threat feeds.
🔗 EMS Threat Feed
Integrates with FortiClient EMS to use endpoints’ detection info.
Adds endpoint-context to the firewall decisions.
Example use: Blocking traffic from an endpoint with detected malware.
⚙️ Advanced AV Techniques (Slide 3)
🧩 Content Disarm and Reconstruction (CDR)
Strips out active content (macros, scripts) from Office/PDF files.
Reconstructs a safe, clean version of the file for delivery.
Great against zero-day malware hiding in document files.
🔧 Options Inside CDR
<!-- img-text:1 -->
| Option | Trainer Explanation |
|---|---|
| Apply CDR to office files | Strips macros/scripts from `.doc`, `.xls`, `.ppt` files. Great against phishing and macro malware. |
| Apply CDR to PDF files | Removes embedded scripts or JavaScript inside PDFs. Prevents malicious redirects or form exploits. |
| Retain original file after CDR | For forensic or audit purposes, retains both original and sanitized versions. Useful in high-security zones. |
| Allow transmission if a CDR error occurs | Allows files through even if CDR fails. **Trainer warning:** Only enable if business continuity > security. |
| Insert cover page to processed documents | Adds a "This file was sanitized" message. Helps educate users and creates audit traceability. |
<!-- /img-text:1 -->
🧠 Behavior-Based Detection
Analyzes how a file acts, not just what it is.
Catches threats that don’t match known signatures.
Use case: Polymorphic malware or fileless attacks.
📁 CIFS Scanning
Scans file shares using CIFS (SMB) protocols.
Protects users from downloading infected files off shared drives.
Trainer tip: Often overlooked but critical in Windows-heavy environments.
🤖 AI/ML, Behavioral, Human Analysis
Combination of machine learning, user behavior analytics, and human intelligence.
Enables adaptive defense, especially useful in APT scenarios.
Best Practice: Use with FortiSandbox and FortiAI for full capability.

---
topic: "FortiGuard Troubleshooting Cheat Sheet"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGuard Troubleshooting Cheat Sheet

🔐 FortiGuard Troubleshooting Cheat Sheet
Web Filtering, Antivirus & IPS (Docs-Based)
🔎 Primary Diagnostic Command
🔹 diagnose debug rating
Purpose
Shows FortiGuard connectivity, server health, protocol, and request status
Used mainly for:
Web Filtering
Antispam
Reputation services
🧾 Output Sections Explained
🟦 Global Status Section
🏷 FortiGuard Flags (CRITICAL for NSE)
🅸 I – Initial
First contact with server
Used for:
Contract verification
Initial updates
🅳 D – Default
Server IP learned via DNS resolution
Normal starting state
🆂 S – Serving
Server provided by FortiManager
Common in centrally managed environments
🆃 T – Timing
FortiGate is actively testing server
Remains in this state for 15 seconds
If no reply → moves to Failed
🅵 F – Failed
Server is unreachable
FortiGate:
Stops using it
Retries every 15 minutes
Automatic failover to next server
🔁 Server Failover Logic (Docs-Accurate)
FortiGate tries lowest RTT server
If no reply:
Curr Lost increments
Flag → T
After timeout:
Flag → F
FortiGate switches to next server
Failed servers are re-tested every 15 minutes
<!-- img-text:1 -->
```
FortiGate-70G (global) # diagnose debug rating
Locale       : english

Service      : Web-filter
Status       : Disable

Service      : Antispam
Status       : Disable

Service      : Virus Outbreak Prevention
Status       : Disable
```
<!-- /img-text:1 -->
If you see all features disable .It means that there is no active rule available.

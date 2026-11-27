---
topic: "FortiGuard Web Filtering troubleshoot"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGuard Web Filtering troubleshoot

🌐 FortiGuard Web Filtering
Global & System-Level Checks — Cheat Sheet
🚦 1️⃣ Is Web Filtering Globally Disabled?
Command
```
get system fortiguard
```
Key Field
<!-- img-text:1 -->
| Value | Meaning |
|---|---|
| **disable** ✅ | Web filtering is **globally ENABLED** (default) |
| **enable** ❌ | Web filtering is **globally DISABLED** (policies ignored) |
<!-- /img-text:1 -->
```
webfilter-force-off
```
📌 Critical
If webfilter-force-off = enable → NO web filter policy will work
This overrides all profiles and rules
🧠 2️⃣ Web Filter Cache Awareness
```
webfilter-cache = enable
```
webfilter-cache-ttl = 3600 (seconds)
🔎 Meaning:
FortiGate may use cached category results
Changes in FortiGuard DB may not apply immediately
➡️ Intermittent behavior ≠ policy issue (often cache-related)
🌍 3️⃣ FortiGuard Connectivity & Conserve Mode
⚠️ Two silent breakers of web filtering:
❌ FortiGate cannot reach FortiGuard
⚠️ Device enters conserve mode
📉 Impact:
Category lookups fail
Fallback / inconsistent filtering
Random allow/deny symptoms

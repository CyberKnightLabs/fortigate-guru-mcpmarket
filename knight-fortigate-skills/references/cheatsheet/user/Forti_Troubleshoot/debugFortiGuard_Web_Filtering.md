---
topic: "debugFortiGuard Web Filtering"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# debugFortiGuard Web Filtering

🌐 FortiGuard Web Filtering
Real-Time Debug — Cheat Sheet
🎯 Purpose
Use this debug to:
See live URL rating requests
Verify FortiGuard reachability
Understand category decision & action
Troubleshoot “rating unavailable” or wrong category issues
▶ Enable Real-Time Web Filter Debug
1️⃣ (Optional) Filter by client IP
```
diagnose debug urlfilter src-addr <source_IP>
```
Limits output to a single user/device.
2️⃣ Enable URL filter debug
```
diagnose debug application urlfilter -1
```
-1 = maximum verbosity
3️⃣ Start debug output
```
diagnose debug enable
```
🔍 How to Read the Output
<!-- img-text:1 -->
| Field | Meaning |
|---|---|
| `hostname` | Domain being rated |
| `dst` | FortiGuard server IP |
| `dport=443` | HTTPS FortiGuard query |
| `src` | Client IP |
| `sport` | Client source port |
| `cat` / `url_cat` | FortiGuard URL category ID |
| `wf-act` | Web filter action |
| `MONITOR` | Allowed but logged |
<!-- /img-text:1 -->
🧾 Example Key Fields Explained
🧠 Important Observations
HTTPS/443 confirms FortiGuard is reachable
cat=52 (example) = category resolved successfully
If no output → FortiGuard rating not reached
If hostname shows but no category → rating failure
🛑 Stop Debug (Always Do This)
```
diagnose debug disable
diagnose debug reset
```

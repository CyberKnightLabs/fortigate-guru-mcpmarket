---
topic: "debug authetication"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# debug authetication

## 🔐 Authentication Real-Time Debug — Cheat Sheet
🎯 When Do You Use authd Debug?
Use this ONLY when you want to see live authentication decisions, for example:
User is not appearing in Firewall User Monitor
Identity-based policy not matching
Unsure if authentication is successful or rejected
Debugging local / LDAP / RADIUS / FSSO / captive portal
Verifying group membership resolution
This is data-plane authentication, not admin login.
▶️ Enable Real-Time Authentication Debug
Run these commands in order:
```
diagnose debug application authd -1
diagnose debug enable
```
What this does:
Enables verbose logging for the authd daemon
Shows every authentication step in real time
⚠️ This is very verbose — stop it after testing.
🧠 How to Read the Debug Output (Line by Line)
🔎 Incoming authentication request
You will see a line like:
authd_http_wait_auth … src 10.0.11.50
Meaning:
User at 10.0.11.50 is trying to authenticate
Triggered by HTTP / firewall auth / captive portal
⚙️ Policy & process mapping
Lines like:
policy_id=1
process#=0
Meaning:
Firewall policy ID 1 triggered authentication
Internal auth process started
This proves:
✔ Policy is identity-based
✔ Traffic reached auth engine
🔍 User lookup
Lines like:
pid=2013, user=user1
svr=user1
Meaning:
Username resolved correctly
Authentication backend responded
If user is wrong or missing → auth source issue.
👥 Group resolution (CRITICAL)
This is the most important line:
user1 (Users) authentication successful
Meaning:
Username = user1
Group = Users
Group mapping succeeded
This is what identity-based policies use
If group is missing → policy will NOT match.
⏱️ Authentication lifetime
You will see:
timeout=300
Meaning:
User authenticated for 300 seconds
After this → reauthentication required
🟢 Final success confirmation
Final line:
authentication_done … flag 30018000
Meaning:
Authentication completed successfully
Session inserted into auth table
User should now appear in:
Firewall User Monitor
```
diagnose firewall auth list
```
❌ What Failure Looks Like (Mental Model)
If authentication fails, you may see:
user not found
group_len=0
invalid password
auth timeout
backend unreachable
👉 No “authentication successful” line = failure
🧪 Verify After Debug (ALWAYS DO THIS)
After successful debug, confirm with:
```
diagnose firewall auth list
```
You should see:
User IP
Username
Group
Duration
Traffic counters
If not → traffic did not pass policy.
### 🛑 Stop Debug (IMPORTANT)
After testing, ALWAYS stop debug:
```
diagnose debug disable
diagnose debug reset
```
Never leave debug running in production.

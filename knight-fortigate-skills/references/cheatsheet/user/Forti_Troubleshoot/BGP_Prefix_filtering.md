---
topic: "BGP Prefix filtering"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# BGP Prefix filtering

📘 BGP Prefix-List — “Prefix Not Accepted” (Solution Explained)
🔍 The Root Cause (Why It Failed)
The prefix 172.16.54.0/24 was being implicitly denied because:
Prefix-lists are processed top-down
The first matching rule wins
A broader deny (172.16.0.0/16 ge 17) was matched before the specific allow
Result:
👉 172.16.54.0/24 was denied unintentionally
✅ The Fix (What This Config Does)
Rule 1 — Explicit Allow (Must Come First)
```
edit 1
 set prefix 172.16.54.0 255.255.255.0
 unset ge
 unset le
```
Meaning
Matches exactly 172.16.54.0/24
No ge / le → exact prefix only
ID = 1, so it is evaluated first
✅ This explicitly permits the desired subnet
Rule 2 — Broader Deny (Evaluated After)
```
edit 2
 set action deny
 set prefix 172.16.0.0 255.255.0.0
 set ge 17
```
Meaning
Denies all subnets of 172.16.0.0/16
Starting from /17 and longer
Acts as a catch-all deny
- 🎯 Why the ID Must Be Lower
- If the deny rule had a lower ID, this would happen:
- 172.16.54.0/24 ⟶ matches 172.16.0.0/16 ge 17 ⟶ DENIED
- 👉 The allow would never be reached
- 🧪 How to Verify After Fix
- 1️⃣ Refresh inbound routes safely:
```
execute router clear bgp soft in
```
- 2️⃣ Check received routes:
```
get router info bgp neighbors <IP> route
```
- 3️⃣ Confirm prefix appears as *>

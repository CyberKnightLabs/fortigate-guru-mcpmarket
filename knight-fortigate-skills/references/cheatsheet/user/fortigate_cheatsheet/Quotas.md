---
topic: "Quotas"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Quotas

What Are Category Usage Quotas?
FortiGate lets you define daily limits for specific web categories, per user or per session, based on:
⏱️ Time-based quota (e.g., 30 minutes/day)
📦 Traffic-based quota (e.g., 500MB/day)
👉 Once the quota is hit, access is blocked or downgraded (e.g., from allow → monitor or deny).
🧠 Why Use It?
Not everything is black or white — sometimes you need controlled freedom.
Think of it like saying:
🗣 “Yes, you can use YouTube… but only for 1 hour a day.”
🔐 Where Can It Be Applied?
Only categories marked as:
✅ Monitor
⚠️ Warning
👤 Authenticate
Not available for Allow or Block categories because those are absolute.
🔧 How It Works (Behind the UI)
From the image:
🔹 Step 1: Switch to Proxy Mode
Make sure your Web Filter Profile is in Proxy-based mode. Quotas won’t even appear in Flow-based mode.
🔹 Step 2: Select a Category (e.g., Education, Streaming Media, Social Media)
🔹 Step 3: Set Action as Monitor, Warning, or Authenticate
🔹 Step 4: Enable Category Usage Quota
Click on Category Usage Quota → Create New
Then you choose:
🔸 Quota Type:
⏱️ Time (e.g., 30 mins/day)
📦 Traffic (e.g., 1024MB/day)
🔸 Enforcement: Once quota is hit, the site is blocked for the res

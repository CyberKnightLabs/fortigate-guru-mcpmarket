---
topic: "What is MAPI over HTTPS"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What is MAPI over HTTPS

🧠 What is MAPI over HTTPS?
A modern protocol used by Microsoft Outlook and Exchange to connect securely.
Introduced as the default protocol in Exchange 2016 and newer.
It’s more reliable and faster than RPC-over-HTTPS, with better reconnection logic and diagnostics.
🔍 Why is this important in FortiGate SSL inspection?
MAPI over HTTPS traffic looks like standard HTTPS, but it's not web browsing.
Without proper identification, SSL inspection might interfere with or break Outlook connectivity.
✅ When should you enable this?
Enable only if:
You have Microsoft Exchange 2016+ or Office 365 mail clients using Outlook with MAPI over HTTPS.
You are performing Full SSL inspection and want FortiGate to handle this traffic properly.
⚠️ Do not enable if this traffic isn’t in use—it can introduce unnecessary overhead.

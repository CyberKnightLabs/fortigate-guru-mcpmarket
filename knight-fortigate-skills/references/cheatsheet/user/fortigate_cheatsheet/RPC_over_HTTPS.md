---
topic: "RPC over HTTPS"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# RPC over HTTPS

RPC over HTTPS
Full Name: Remote Procedure Call over HTTPS (also known as Outlook Anywhere)
Purpose: Detects and properly handles RPC encapsulated in HTTPS sessions.
🧠 What is RPC over HTTPS?
Used mainly in Microsoft Exchange environments to allow Outlook clients to access Exchange servers securely without requiring VPN. It tunnels legacy RPC traffic inside HTTPS (TCP port 443).
🔍 Why does FortiGate care?
Because this traffic is not a typical web session—it carries RPC commands over SSL, which behave differently than regular HTTP/S. So:
Without detection, FortiGate may inspect or block this traffic improperly.
With this enabled, FortiGate bypasses or handles RPC-over-HTTPS separately to avoid breaking mail apps.
✅ When to enable:
Only if:
You are running on-prem Exchange (2010/2013/2016) with Outlook Anywhere enabled.
Clients connect from outside the LAN via HTTPS (e.g., remote workers accessing mail without VPN).

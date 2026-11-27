---
topic: "Advanced Network Settings"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Advanced Network Settings

Advanced Network Settings (Deep Dive)
This section includes optional but powerful settings that enhance how VPN tunnels integrate into routing, SD-WAN, and dynamic discovery scenarios.
Let’s go through each setting one by one — and explain what it does, when to use it, and give examples.
🔹 1. Add Route
✅ Automatically creates a route to the remote subnet when the tunnel is up.
Use Case: Useful for dial-up or dynamic VPNs where the remote peer subnet is unknown until the tunnel is negotiated.
Without it: You’d need to manually add a static route.
🧠 Example:
Remote FortiClient connects and gets an IP in 10.200.200.1/24. With "Add Route" enabled, FortiGate automatically adds a route like:
<!-- img-text:1 -->
When to Use These Settings?

| Setting | Use It When... |
|---|---|
| Add Route | Remote subnet is dynamic or you want auto-routing |
| Auto Discovery Sender/Receiver | You're using **ADVPN** |
| Exchange Interface IP | You need IP pushing or dynamic routing |
| Device Creation | You want the tunnel as an interface (for SD-WAN, zones) |
| Aggregate Member | You're load-balancing or bundling tunnels |
<!-- /img-text:1 -->

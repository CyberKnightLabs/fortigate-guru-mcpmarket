---
topic: "Web filter types"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Web filter types

Web filter types:
<!-- img-text:1 -->
| Mode | Flow-based | Proxy-based |
|---|---|---|
| How it works | Scans packets as they flow (stateless) | Intercepts full content (stateful, like MITM) |
| Speed | Fast | Slower |
| Resource Use | Low CPU/RAM | High CPU/RAM |
| Accuracy | Less thorough | Deep inspection (HTML/JS parsing, etc.) |
| Use case | High-performance, light filtering | Strict compliance, deep filtering |
<!-- /img-text:1 -->
Flow-based Inspection
✅ Default mode in FortiGate
🚀 Lightweight: Works on packet flow, not full content
🔍 Uses IPS engine to scan inline without buffering full sessions
🛡️ Works well for basic filtering, antivirus, and application control
⚠️ But limited in detecting complex threats or dynamic web content
📘 Example Use Case: You want to allow general web access but block known malicious sites or high-risk categories (e.g., adult, gambling) without heavy inspection.
🔐 Proxy-based Inspection
🧱 Intercepts and buffers the full request (like a man-in-the-middle proxy)
📄 Can modify headers, decompress content, and inspect JS/HTML
🔒 Needed for advanced features like:
Credential detection
Deep SSL inspection
Data Loss Prevention (DLP)
💻 But it's CPU/RAM intensive and might introduce latency
📘 Example Use Case: For a school or compliance-driven org, you want to block file uploads to personal cloud storage and analyze full HTTPS traffic for sensitive content.

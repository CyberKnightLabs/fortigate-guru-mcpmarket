---
topic: "Protocol Options -advance"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Protocol Options -advance

⚙️ Protocol Options — What These Sections Really Do
🧩 Common Options
These settings apply across multiple protocols (HTTP, SMTP, FTP, etc.) and influence inspection behavior and user experience.
✅ Comfort Clients
Purpose: Improves client compatibility during content inspection.
What it does:
Sends early responses (ACK/partial replies) to clients
Reduces perceived latency during scanning
When to enable:
Large file downloads
High-latency links
Users complaining about slow web/email
Trade-off: Slightly less strict inspection timing (not reduced security)
Mental model:
“Keep the user calm while FortiGate is still scanning.”
🚫 Block Oversized File / Email
Purpose: Enforces size limits for inspection.
What it does:
Blocks files or emails larger than inspection limits
Prevents bypass of AV/IPS due to size
When to enable:
High-security environments
Compliance-driven networks
When NOT to enable:
If large legitimate files/emails are expected
Key point:
If FortiGate cannot fully inspect it, this option says block it instead of letting it pass.
🌐 Web Options
These apply only to HTTP traffic and affect how FortiGate handles web payload formatting.
📦 Chunked Bypass
Purpose: Handles HTTP chunked transfer encoding
What it does:
Allows chunked HTTP responses to bypass deep inspection
Prevents web breakage with certain servers/CDNs
Why this exists:
Some web servers send content in dynamic chunks
Full reassembly may fail or cause delays
Security impact:
⚠️ Reduces visibility for AV/IPS on chunked content
Recommended use:
Enable only for troubleshooting
Not recommended in high-security policies
Mental model:
“If I can’t reassemble it safely, let it pass.”

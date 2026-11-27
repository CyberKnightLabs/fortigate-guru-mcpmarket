---
topic: "Proxy-base AV"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Proxy-base AV

Proxy-Based Antivirus Inspection Mode — Instructor Cheatsheet (FortiOS 7.6.2)
🔍 What is Proxy-Based Inspection?
Proxy-based inspection is a deep content inspection technique where FortiGate acts as a true Layer 7 proxy. It buffers the full file before releasing it to the client — allowing the antivirus engine to scan with maximum depth.
🧠 Think of it as: FortiGate "downloads the file first" → "opens it carefully" → "inspects and sanitizes it" → "then gives it to the user."
📦 Proxy Packet Flow Explanation
![Packet Flow](attachment from your image)
Client sends a request
FortiGate (Proxy) intercepts it and opens a separate connection to the server.
Receives packets from the server, buffers them fully
Antivirus engine scans the entire file
If clean → sends to client; if not → action (block/quarantine) is taken.
🧰 Configuration Requirements
🔹 Where to set this:
Security Profiles > AntiVirus > Feature Set = Proxy-Based
🔹 RAM Requirement:
Requires more than 2 GB RAM — because full file buffering is memory-intensive.
🔹 Inspection Supported for More Protocols:
✅ MAPI (Exchange mail protocol)
✅ SSH
✅ CDR (Content Disarm and Reconstruction)
✅ FortiNDR integration
<!-- img-text:1 -->
Key Features Available Only in Proxy Mode

| Feature | What It Does | Teaching Angle |
|---|---|---|
| **CDR** | Strips scripts/macros from Office/PDF files and reconstructs a clean copy. | Stops **zero-day threats** hiding in documents. |
| **NDR (Network Detection & Response)** | Sends suspicious traffic to FortiNDR for deep threat analysis using AI/ML. | Acts as a second-level investigation tool. |
| **Full Protocol Inspection** | Can scan MAPI and SSH content. | Extends AV coverage beyond standard HTTP/FTP. |
<!-- /img-text:1 -->
<!-- img-text:2 -->
Summary: Proxy vs Flow Mode

| Feature | Flow Mode | Proxy Mode |
|---|---|---|
| File Buffering | Partial (or stream-based) | Full file buffered |
| Memory Usage | Lower | Higher |
| Protocol Support | Basic (HTTP, SMTP, etc.) | Full (MAPI, SSH, etc.) |
| Deep Features | Not supported | CDR, FortiNDR, DLP |
| Performance | Higher throughput | Higher security |
<!-- /img-text:2 -->
<!-- img-text:3 -->
When to Use Proxy-Based Inspection?

| Use Case | Recommended? | Why |
|---|---|---|
| Deep inspection of sensitive documents | ✅ | Enables CDR and NDR |
| Resource-constrained environments | ❌ | Needs >2GB RAM |
| High-security zones (e.g. email gateways) | ✅ | Full file scanning + sandbox forwarding |
| Basic web traffic AV scanning | ❌ | Flow-based is enough |
<!-- /img-text:3 -->

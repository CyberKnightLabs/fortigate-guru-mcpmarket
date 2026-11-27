---
topic: "flow base and tcp reset"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# flow base and tcp reset

Flow-based antivirus inspection is being used, which simply sends a TCP RST to the client instead of an HTML replacement page.
Why no block page appears
In flow-based AV mode, FortiGate performs a quick stream scan; when malware is detected it interrupts the session by resetting the last packet.
Because the connection is broken immediately, there is no channel left to deliver a replacement (block) message, so the user just sees the download fail.

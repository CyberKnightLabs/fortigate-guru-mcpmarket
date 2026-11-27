---
topic: "streambase"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# streambase

🚀 Instructor-Level Explanation: Stream-Based Antivirus Scanning (Flow Mode, AV Engine 7.0+)
🧠 What is Stream-Based Scanning?
Stream-based scanning is a smart, lightweight enhancement to the traditional flow-based antivirus model. Instead of waiting for the entire file to arrive (which can consume memory and delay detection), FortiOS AV Engine 7.0+ begins scanning as soon as enough data is buffered.
🔹 Think of it like this: Instead of waiting for your entire pizza delivery before checking if it's the right order, you check each slice as it comes in.
⚙️ How It Works (AV Engine 7.0+)
✅ For Supported File Types (HTML, JavaScript):
FortiGate receives traffic and buffers it partially.
As soon as the AV engine gets enough data, it starts scanning right away.
No need to cache the full file.
Less memory usage, faster response.
🔁 Prior to AV Engine 7.0:
Operates in a hybrid model.
Initial AV scan is attempted inside the IPS engine.
If that engine decides the file is too complex or big → offloads to scanunit, and the entire file is cached before scanning.
Higher resource usage and longer latency.
⚡ When Does It Trigger?
<!-- img-text:1 -->
| Scan Type | Trigger Conditions |
|---|---|
| **Default Stream-Based Scan** | HTML / JavaScript files, no advanced AV features enabled |
| **Full (Legacy) Scan** | Unsupported file types or advanced features active |
<!-- /img-text:1 -->
❌ What Breaks Stream-Based Scanning?
If you enable any of these features, FortiGate switches to full scanning:
✅ Machine learning-based malware detection
✅ Extreme AV database
✅ Grayware checks
✅ Mobile malware database
✅ External block lists
✅ EMS threat feed
✅ FortiGuard outbreak prevention
✅ Data Loss Prevention (DLP)
✅ File filtering
🧠 Trainer tip: Always teach your engineers to balance performance vs. depth. If they enable everything blindly, they lose stream-based benefits.
📊 What It Looks Like in Logs / Debug (Forensic Teaching Example)
[flav-402] file is infected or suspicious. Wait until file close due to av_exempt enabled
[flav-402] virus EICAR_TEST_FILE detected!

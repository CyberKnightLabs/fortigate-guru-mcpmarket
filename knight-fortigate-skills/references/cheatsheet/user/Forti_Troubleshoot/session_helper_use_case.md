---
topic: "session helper use case"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# session helper use case

This question is testing why a session helper (FTP helper) is being triggered even though the policy uses proxy-based inspection.
It is not about SSL inspection, memory, or routing.
1. What the debug flow is showing (key lines)
From the exhibit:
```
proto=6, 10.0.11.50:51426 -> 100.65.1.111:211
```
➡ TCP traffic going to port 211 (non-standard FTP port)
Later in the flow:
```
run helper-ftp(dir=original)
```
⚠️ This is the most important line
It tells us:
FortiGate is invoking the FTP session helper
This happens at the kernel/session level
This behavior is independent of proxy vs flow inspection
2. Why this is surprising (and why the question exists)
Normally:
FTP helper is triggered when traffic matches FTP ports
Default FTP port = 21
But here:
Destination port = 211
Still, helper-ftp is running
So the real question is:
Why does FortiGate think this traffic might be FTP?
3. The role of Protocol Options (Fortinet concept)
In FortiOS, Protocol Options control:
Which protocols are associated with which ports
Whether helpers are triggered automatically
Important detail from Fortinet documentation:
If a protocol port is mapped to Any, FortiGate will attempt to apply the helper to traffic on any TCP port.
4. What happens when a protocol port is set to Any
If FTP (or another protocol) is mapped to Any under Protocol Options:
FortiGate assumes:
“This could be FTP on any port”
The FTP helper is triggered
You will see:
```
run helper-ftp(dir=original)
```
This happens even with proxy-based inspection
This exactly matches the debug output.

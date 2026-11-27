---
topic: "ssl debug commands"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ssl debug commands

```
diag debug reset
diag debug enable
diag debug console timestamp enable
diag debug application ssl 3
diagnose wad debug enable  level verbose
diag debug flow filter addr X.X.X.X
diag debug flow trace start 10
```
Explanation of Debug Commands
✅ diag debug reset
Clears any previous debug settings.
Ensures a clean start.
✅ diag debug enable
Turns on the debugging engine.
Required before you can capture any output.
✅ diag debug console timestamp enable
Adds timestamps to each debug line.
Makes it easier to correlate events with browser actions.
✅ diag debug application ssl 3
Enables SSL proxy debug logs (level 3 = verbose).
This shows SSL handshake events, cert resigning, failures, etc.
✅ diag debug application wad 3
Enables WAD (Web Application Daemon) debug logs.
WAD handles full proxy inspection, web filtering, certificate validation, and forwarding decisions.
✅ diag debug flow filter addr X.X.X.X
Tells FortiGate to only show debug logs for traffic from/to the IP address of your test client.
Replace X.X.X.X with the IP of the machine you're browsing from.
✅ diag debug flow trace start 10
Starts packet/session tracing for up to 10 flows.
Shows how packets traverse the FortiGate policy engine and which UTM modules act on them.
📌 Once test is done:
✅ diag debug disable
Stops the debug session.

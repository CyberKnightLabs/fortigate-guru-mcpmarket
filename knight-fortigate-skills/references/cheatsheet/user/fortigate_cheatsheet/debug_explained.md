---
topic: "debug explained!"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# debug explained!

Your Reliable Debug Flow Workflow
🔁 Use this 5-step pattern every time:
🔹 1. Reset any old debug state
```
diagnose debug reset
```
🔹 2. Set your filters (optional, but important)
🔸 Option A: Filter by source or destination IP
```
diagnose debug flow filter addr <ip-address>
```
🔸 Option B: Filter by destination port (e.g. HTTPS or QUIC)
```
diagnose debug flow filter dport 443
```
🔸 Option C: Filter by interface
```
diagnose debug flow filter intf <interface-name>
```
You can combine filters — it will narrow down the debug.
🔹 3. Enable debug output
```
diagnose debug console timestamp enable
diagnose debug flow show console enable
diagnose debug flow trace start 100
```
The 100 is how many packets to show before stopping automatically.
🔹 4. Start the test traffic
➡️ Try ping, curl, or open the website/app from the client.
🔹 5. Stop the debug (very important!)
```
diagnose debug disable
```

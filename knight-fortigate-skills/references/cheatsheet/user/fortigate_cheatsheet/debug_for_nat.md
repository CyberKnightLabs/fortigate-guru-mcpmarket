---
topic: "debug for nat"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# debug for nat

Enable Debug Logs for VIP/NAT Troubleshooting
This will show you detailed logs for traffic flow and NAT decisions:
```
diagnose debug enable
diagnose debug console timestamp enable
diagnose debug flow filter addr 10.91.10.91
diagnose debug flow show function-name enable
diagnose debug flow trace start 10
```
  Filters flow debug by the VIP's external IP
  Shows 10 packets worth of flow trace
  Useful to see why traffic is accepted, dropped, or translated
How to end to debug
```
diagnose debug reset
diagnose debug disable
```

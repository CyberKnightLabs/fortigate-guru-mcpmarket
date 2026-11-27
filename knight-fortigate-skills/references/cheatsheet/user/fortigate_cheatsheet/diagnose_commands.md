---
topic: "diagnose commands"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# diagnose commands

Test Category of a Domain (CLI)
```
diag debug rating
diag debug enable
diag debug console timestamp enable
diag debug flow filter addr <IP>
diag debug flow show function-name enable
diag debug flow trace start 10
diag debug flow trace stop
diag debug rating www.youtube.com
```
Check FortiGuard Connection Health
<!-- img-text:1 -->
| Field | Healthy Value | Meaning |
|---|---|---|
| Status | Enable | FortiGuard service is working |
| License | Contract | Subscription active |
| Weight | Negative (-100 to -500) | Lower = more trust/stability |
| RTT | <200ms | Fast response time |
| Lost | 0 | No packet loss |
<!-- /img-text:1 -->
```
diagnose debug rating
```

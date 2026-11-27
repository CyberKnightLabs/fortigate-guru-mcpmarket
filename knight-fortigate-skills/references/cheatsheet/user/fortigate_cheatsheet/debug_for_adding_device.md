---
topic: "debug for adding device"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# debug for adding device

<!-- img-text:1 -->
| Command | What it does |
|---|---|
| `diagnose debug enable` | Turns on debug output in your SSH/Telnet session. |
| `diagnose debug timestamp enable` | Adds timestamps to the debug output (very helpful for sequence of events!). |
| `diagnose debug application dmapi 255` | Shows device-level ops (registration, deletion, refresh, sync, auto-updates). |
| `diagnose dvm debug enable all` | Enables all Device Manager debug logs. |
| `diagnose debug application securityconsole 255` | Debugs ADOM-to-device database copy and policy package imports. |
| `diagnose debug application depmanager 255` | Debugs registration/install processes (includes CLI scripts run on devices, revision history) |
| `diagnose debug dpm conf-trace enable` | Shows CLI config scripts run directly on FortiGate devices during installs. |
<!-- /img-text:1 -->
Best Practices & Warnings
ALWAYS reset (diagnose debug reset) before starting a new debug.
Turn off debugs after troubleshooting. Leaving debug on for a long time can fill logs/disks and impact performance.
Never run debugs during peak hours unless absolutely necessary.
Use timestamps for any debugging that involves troubleshooting time-sensitive issues.
5. Quick Debug Workflow
Reset old debugs:
diagnose debug reset
Enable debug & timestamp:
```
diagnose debug enable
diagnose debug timestamp enable
```
Cheat Sheet
<!-- img-text:2 -->
| Use Case | Debug Command(s) |
|---|---|
| Registration problems | `diagnose debug application dmapi 255` |
| Device database problems | `diagnose debug application securityconsole 255` |
| Policy install issues | `diagnose debug application depmanager 255` |
| See all debug filters/info | `diagnose debug info` |
| Reset debug levels/filters | `diagnose debug reset` |
| Add timestamps | `diagnose debug timestamp enable` |
<!-- /img-text:2 -->

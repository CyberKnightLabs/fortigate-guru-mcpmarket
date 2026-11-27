---
topic: "Primary Election Logic"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Primary Election Logic

Primary Election Logic
🔄 When override is disabled (default):
Election order:
Monitored Ports (number of up interfaces)
HA Uptime
HA Priority
Serial Number
```
diagnose sys ha reset-uptime
diagnose sys ha dump-by vcluster
```
hen override is enabled:
Election order:
Monitored Ports
HA Priority
HA Uptime
Serial Number
```
config system ha
    set override enable
end
```

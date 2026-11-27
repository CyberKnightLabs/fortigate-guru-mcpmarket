---
topic: "commands  for troubleshoot fgm"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# commands  for troubleshoot fgm

<!-- img-text:1 -->
| Command | Information |
|---|---|
| `# get system status` | Current status – serial number, firmware version, ADOM status, HA Status |
| `# get system performance` | Overall resource utilization – CPU, memory, disk |
| `# execute top` | Lists processes with high CPU or memory usage |
| `# execute iotop` | Lists processes with high I/O usage |
| `# diagnose debug crashlog read` | Crash logs |
| `# diagnose sniffer packet <interface> <filter> <verbose> <count> <timestamp>` | Packet sniffer |
| `# diagnose fgfm session-list`<br>`# diagnose dvm device list` | Confirming FGFM tunnel is up |
| `# diagnose system print df`<br>`# diagnose system print partitions` | Disk partition layout and status |
| `# diagnose debug klog read` | Lists all kernel logs. Useful to identify if FortiManager is running out of memory. |
<!-- /img-text:1 -->

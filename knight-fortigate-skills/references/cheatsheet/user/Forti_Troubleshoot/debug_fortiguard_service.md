---
topic: "debug fortiguard service"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# debug fortiguard service

1️⃣ Enable update debug (highest verbosity)
```
diagnose debug application update -1
```
Enables full debug logging for the FortiGuard update process
Includes AV engine, signatures, IPS updates
2️⃣ Turn on debug output
```
diagnose debug enable
```
Starts printing debug messages to the CLI
Required to actually see output

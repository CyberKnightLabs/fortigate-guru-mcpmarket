---
topic: "FSSP cli commands"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FSSP cli commands

<!-- img-text:1 -->
| Command | Description |
|---|---|
| `diagnose firewall auth list` | View current authenticated users |
| `diagnose firewall auth clear` | Clear all auth sessions |
| `diagnose debug authd fsso list` | View FSSO login entries |
| `diagnose debug authd fsso refresh-logons` | Force FortiGate to refresh session mappings |
| `diagnose debug authd fsso refresh-groups` | Refresh group mappings from FSSO collector |
| `diagnose debug authd fsso clear-logons` | Force full logon reset (clears old mappings) |
<!-- /img-text:1 -->

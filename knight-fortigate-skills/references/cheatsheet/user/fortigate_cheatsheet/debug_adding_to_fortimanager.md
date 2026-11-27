---
topic: "debug adding to fortimanager"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# debug adding to fortimanager

<!-- img-text:1 -->
| Command | Information |
|---|---|
| `# diagnose debug enable`<br>`# diagnose debug timestamp enable` | Enable debug output on SSH/Telnet session<br>Enable timestamp in the debug output |
| `# diagnose debug application dmapi 255`<br>`# diagnose dvm debug enable all` | Debug device-level operations: registration, deletion, refresh, auto-updates, resync process |
| `# diagnose debug application securityconsole 255` | Debug ADOM-to-device database copy process and import policy packages |
| `# diagnose debug application depmanager 255`<br>`# diagnose debug dpm conf-trace enable` | Debug the registration and install processes, including CLI scripts run directly on devices, retrievals, and revision history |
<!-- /img-text:1 -->

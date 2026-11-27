---
topic: "Logging appreance at session ( begin or end of session)"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Logging appreance at session ( begin or end of session)

Log ( beginning or end of connection )
If you want ot see the logs immidately after your session you should enable this feature:
<!-- img-text:1 -->
GUI screenshot (FortiGate VM, hostname FGVMEVUIMKQQQIA6):
Policy & Objects > Firewall Policy > Edit Policy
- Firewall/Network Options: Protocol options = default
- Security Profiles: AntiVirus, Web filter, DNS filter, Application control, IPS, File filter all off; SSL inspection = no-inspection
- Logging Options: Log allowed traffic = on, "All sessions" selected (marked "1" with an arrow); "Generate logs when session starts" = on (circled, marked "2", handwritten note "begin of Session"); Capture packets = off
- Enable this policy = on
<!-- /img-text:1 -->

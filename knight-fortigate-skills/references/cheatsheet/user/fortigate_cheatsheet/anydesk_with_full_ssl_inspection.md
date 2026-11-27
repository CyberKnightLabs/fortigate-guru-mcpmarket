---
topic: "anydesk with full ssl inspection"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# anydesk with full ssl inspection

<!-- img-text:1 -->
GUI screenshot (FortiGate): Policy & Objects > Firewall Policy > Edit Policy
- ID: 10
- Name: anydesk_exception
- Incoming interface: inside (internal7)
- Outgoing interface: outside (wan1)
- Source: all
- Negate source: off
- Destination: AnyDesk-AnyDesk (Internet Service)
- Negate destination: off
- Schedule: always
- Action: ACCEPT (selected) / DENY / IPsec
- Inspection mode: Flow-based (selected) / Proxy-based
<!-- /img-text:1 -->
IPv4 Policity, Incoming Interface: lan, Outgoing Interface: sd-wan, source: lan, destination: "Anydesk-anydesk", Action ACCEPT, nat activated, in security profiles its desactivated Antivirus, Web Filter, DNS filter, Application Control and SSL Inspection.

---
topic: "vpn monitoring gui"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# vpn monitoring gui

<!-- img-text:1 -->
GUI screenshot (FortiGate IPsec monitor widget "IPsec"):
- Top-right button highlighted: "View tunnel connections"
- Donut charts: Uptime 1 Total (Connected < 1 hour: 1); VPN tunnel 1 Total (ToBranch: 1)
- Filter: VPN tunnel == ToBranch

| Name | Remote Gateway | Member | Bytes | Phase 1 | Phase 2 Selector | Status | Proxy ID Source | Peer ID |
|---|---|---|---|---|---|---|---|---|
| ToBranch | 100.65.1.111 | 100.65.1.111 | 397.67 kB | ToBranch | ToBranch | Up | 10.0.11.0/255.255.255.0 | 100.65.1.111 |

- Group row: "Site to Site - FortiGate" (1)
- Row action buttons: Reset Statistics, Bring Down (highlighted), More
- More menu: Locate on VPN map, Show in FortiView, Show matching logs (highlighted)
<!-- /img-text:1 -->

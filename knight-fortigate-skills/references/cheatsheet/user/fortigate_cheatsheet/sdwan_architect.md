---
topic: "sdwan architect"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# sdwan architect

<!-- img-text:1 -->
1. The four building blocks (learn them once – everything else snaps on)

| # | Building block | What it really is | Where you see it in GUI | Key sub-knobs |
|---|---|---|---|---|
| 1 | SD-WAN member | A forwarding interface you want the tower to use | Network → SD-WAN → Members | - Interface / VPN tunnel<br>- Gateway (or “detect-protocol” for PPPoE/LTE)<br>- Priority / Weight / Cost<br>- Zone membership |
| 2 | Zone | A label that groups members with the same role (e.g. “Underlay”, “Overlay”, “5G-Backup”) | Network → SD-WAN → Zone | - Zone name<br>- Health expectation (optional) |
| 3 | Performance SLA | A probe that measures latency, jitter, loss (Active) – or reads the session table (Passive) | Network → Performance SLA | - Probe target(s)<br>- Protocol (Ping/HTTP/UDP-echo/TCP)<br>- Thresholds & fail-time |
| 4 | Service / Rule | The decision matrix; matches traffic → chooses zone(s) & strategy | Network → SD-WAN Rules | ① Matching object (app, ISDB, addr, DSCP …)<br>② Strategy (Manual, Best Quality, Lowest Cost, Max Bandwidth, Load-balance)<br>③ Tie-breakers & SLA list |

Mnemonic: M-Z-S-R → Members → Zone → SLA → Rule.
<!-- /img-text:1 -->
SDWAN COMPONENT
2. Underlays vs. Overlays — and why Fortinet calls them “members”
Underlay = the raw carrier circuit: MPLS, DIA, Starlink, 5G, etc.
Overlay = the IPsec / ADVPN tunnel built on top of one (or several) underlays.
FortiGate treats both as SD-WAN members.
That lets you build elegant two-zone designs:
<!-- img-text:2 -->
```
Zone: Underlay          Zone: Overlay
+-----------+           +---------------+
| DIA link  |           | Hub-VPN (IPsec)|
| 5G link   |<===+=====>| ADVPN shortcut |
+-----------+    |      +---------------+
                 |  (rule chooses zone)
              Internet
```
<!-- /img-text:2 -->
<!-- img-text:3 -->
3. Health-check science (it’s more than a ping)

| Mode | What it measures | CPU load | Ideal use |
|---|---|---|---|
| Active | Sends probes every N s; calculates L/J/Loss | Light (ASIC offload since 7.4 NP7) | Critical apps, SLA enforcement |
| Passive | Reads session table for real RTT & retransmissions | Near-zero | Congested circuits where extra packets hurt |
| Embedded SLA DB | 2000+ SaaS IPs pre-populated (Microsoft 365, Salesforce, etc.) | None – uses active probes behind the scenes | Quick wins for “steer O365 to best RTT < 100 ms” |

Tip: always pick ≥ 3 probe targets per link (1 public DNS, 1 CDN, 1 HQ IP) – matches Fortinet best-practice 7.6 page 883.
<!-- /img-text:3 -->
<!-- img-text:4 -->
4. Rule strategy deep-dive

| Strategy (CLI keyword) | How it works | Typical example |
|---|---|---|
| Manual | Priority list; use 1->2->3 unless SLA fails | Voice → MPLS, then DIA |
| Best-quality | Pick link with lowest weighted `(lat + jitter + loss)` (weights editable) | SaaS / VDI sessions |
| Lowest-cost | Use cheapest link that still meets SLA cost-factor | Bulk backup to cloud |
| Max-bandwidth | ECMP across all healthy links; keep utilisation < set % | Guest Wi-Fi internet |
| Load-balance | Hash-based per-flow load splitting (like classic SD-WAN) | Generic web browsing |

Gotcha: Rule-matching order is top-down (service-ID), not automatic. Place the most specific rules first.
<!-- /img-text:4 -->

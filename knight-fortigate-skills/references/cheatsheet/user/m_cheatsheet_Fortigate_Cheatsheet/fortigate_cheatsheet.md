---
topic: "fortigate-cheatsheet"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# fortigate-cheatsheet

FortiGate Cheat Sheet
Interfaces • Verification • Routing
1 — Configure an interface
```
config system interface
  edit port6
    set mode static
    set ip 172.16.74.89/24
    set allowaccess ping ssh https http
  next
end
```
2 — Verify: show vs get vs diagnose
| Command family | Shows |
|---|---|
| show | Configuration only. Hides default values. |
| show full-configuration | Configuration + every default value. |
| get | Operational / runtime state (incl. defaults). |
| diagnose | Deep live troubleshooting. |
```
show system interface port6              # config, non-default only
show full-configuration system interface port6   # + all defaults
get system interface                     # summary: IP / status / access
get system interface physical            # link state, speed, up/down
diagnose hardware deviceinfo nic port6   # deep NIC counters
```
3 — Interface fields worth knowing
| Field | Meaning / gotcha |
|---|---|
| set mode dhcp \| static | DHCP client vs manual IP. |
| set defaultgw enable | DHCP mode only. Auto-installs a default route. |
| set distance 5 | AD of the DHCP default route. Beats static (10). |
| set dns-server-override | DHCP can overwrite your DNS servers. |
| set src-check enable | Reverse-path check (RPF). Drops asymmetric traffic. |
| set role wan\|lan\|dmz | GUI convenience + policy/route references. |
| set dedicated-to | mgmt port on hardware is quarantined; VM = none. |
| set secondary-IP enable | Extra IPs on one interface (static mode only). |
| allowaccess ... fgfm | FortiManager protocol (TCP 541), on mgmt port. |
4 — Routing table
```
get router info routing-table all        # active (best) routes = FIB
get router info routing-table database   # all routes incl. inactive
get router info routing-table details 8.8.8.8   # which route wins for an IP
```
5 — Reading a route line
```
S*  0.0.0.0/0 [10/0] via 172.16.74.254, port6, [1/0]
```
| Token | Meaning |
|---|---|
| S | Source: S static, C connected, O OSPF, B BGP, K kernel, R RIP. |
| * | Candidate default route. |
| 0.0.0.0/0 | Destination prefix (/0 = default). |
| [10/0] | [admin distance / metric]. |
| via 172.16.74.254 | Next-hop gateway. |
| port6 | Egress interface. |
| [1/0] | [priority / weight] — FortiOS tiebreaker. |
Database codes:  >  selected route   *  FIB route   p  stale
6 — Route selection & default distances
Order:  longest prefix match  →  lowest distance  →  lowest priority/metric.
| Route type | Default AD |
|---|---|
| Connected | 0 |
| DHCP default (defaultgw) | 5 |
| Static | 10 |
| OSPF | 110 |
| BGP (external) | 20 |
Trap: a DHCP-learned default (AD 5) silently outranks your static default (AD 10).

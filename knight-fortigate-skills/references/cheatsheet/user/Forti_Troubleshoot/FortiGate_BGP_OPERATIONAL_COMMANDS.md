---
topic: "FortiGate BGP OPERATIONAL COMMANDS"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate BGP OPERATIONAL COMMANDS

FortiGate BGP OPERATIONAL COMMANDS – CHEAT SHEET
1️⃣ get router info bgp summary
High-level health view (first command you always run)
🔑 Key Interpretation
Number in State/PfxRcd → session is ESTABLISHED
Word (Idle/Active/etc.) → session is DOWN
<!-- img-text:1 -->
```
# get router info bgp summary

VRF 0 BGP router identifier 172.16.1.254, local AS number 65100
BGP table version is 1
2 BGP AS-PATH entries
0 BGP community entries

Neighbor        V         AS MsgRcvd MsgSent   TblVer  InQ OutQ Up/Down  State/PfxRcd
100.64.1.254    4        100      18      20        1    0    0 00:02:55        1
100.64.2.254    4        100      18      18        1    0    0 00:02:56        2

Total number of neighbors 2
```
Callouts: "Remote AS" (AS column), "Packet count (received and sent)" (MsgRcvd/MsgSent), "How long the connection has been up" (Up/Down), "Neighbor state and prefixes received" (State/PfxRcd).
<!-- /img-text:1 -->
Prefixes received = routing success
2️⃣ get router info bgp neighbors
Deep neighbor-level troubleshooting
<!-- img-text:2 -->
```
# get router info bgp neighbors
VRF 0 neighbor table:
BGP neighbor is 100.64.1.254, remote AS 100, local AS 65100, external link
  BGP version 4, remote router ID 100.64.1.254
  BGP state = Established, up for 00:49:26
  Last read 00:00:26, hold time is 180, keepalive interval is 60 seconds
  Configured hold time is 180, keepalive interval is 60 seconds
  Neighbor capabilities:
Route refresh: advertised and received (old and new)
Graceful restart helper
Address family IPv4 Unicast: advertised and received
Address family VPNv4 Unicast: advertised
Address family IPv6 Unicast: advertised
Address family VPNv6 Unicast: advertised
Address family L2VPN EVPN: advertised
Received 12 messages, 0 notifications, 0 in queue
Sent 12 messages, 7 notifications, 0 in queue
```
Highlighted (red boxes): neighbor IP and remote AS, remote router ID, BGP state/uptime, last read/hold time/keepalive, received/sent message and notification counters.
<!-- /img-text:2 -->
🚨 Red Flags
Last read > Hold time → session will drop
Notifications sent > 0 → errors occurred
3️⃣ get router info bgp neighbors <IP> advertised-routes
What THIS FortiGate is advertising
<!-- img-text:3 -->
```
# get router info bgp neighbors 100.64.2.254 advertised-routes

VRF 0 BGP table version is 1, local router ID is 172.16.1.254
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete

   Network          Next Hop          Metric LocPrf  Weight RouteTag Path

*> 0.0.0.0/0        100.64.2.1                  xxx       0        0 100 i <-/->

Total number of prefixes 1
```
Callouts: "Next hop IP" (Next Hop), "Local preference value" (LocPrf), "Route weight" (Weight), "AS path and route origin codes" (Path).
<!-- /img-text:3 -->
<!-- img-text:4 -->
| Column | Meaning | Exam / Ops Tip |
|---|---|---|
| Network | Advertised prefix | Must exist in routing table |
| Next Hop | Next hop sent | Often self or interface IP |
| Metric | MED | Lower preferred |
| LocPrf | Local Preference | Used internally |
| Weight | Local weight | FortiGate/Cisco local only |
| Path | AS_PATH + origin | Routing policy impact |

Origin Codes

| Code | Meaning |
|---|---|
| i | IGP (network command) |
| e | EGP (legacy) |
| ? | Incomplete (redistribute) |
<!-- /img-text:4 -->
4️⃣ get router info bgp neighbors <IP> route
What THIS neighbor advertised to us
<!-- img-text:5 -->
```
# get router info bgp neighbors 100.64.2.254 route
VRF 0 BGP table version is 1, local router ID is 100.65.0.101
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete

   Network          Next Hop            Metric     LocPrf Weight RouteTag Path
*> 0.0.0.0/0        100.64.2.254    0                          0        0 100 i <-/1>

Total number of prefixes 1
```
Highlighted (red box): the Status codes lines.
<!-- /img-text:5 -->
<!-- img-text:6 -->
| Field | Meaning |
|---|---|
| Status codes | Route state |
| Next Hop | How to reach prefix |
| Metric (MED) | Inbound preference |
| LocPrf | Local decision value |
| Path | AS path + origin |

Status Code Cheat Sheet

| Code | Meaning |
|---|---|
| `*` | Valid |
| `>` | Best path |
| `i` | Learned via iBGP |
| `s` | Suppressed |
| `d` | Dampened |
| `h` | History |
| `S` | Stale (GR) |
<!-- /img-text:6 -->

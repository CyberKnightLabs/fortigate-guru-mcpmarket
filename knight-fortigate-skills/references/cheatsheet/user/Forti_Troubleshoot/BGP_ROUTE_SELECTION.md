---
topic: "BGP ROUTE SELECTION"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# BGP ROUTE SELECTION

<!-- img-text:1 -->
| # | Tie Breaker | Scope | What It Means (Simple) | Quick Example |
|---|---|---|---|---|
| 1 | Highest Weight | Local router only | Cisco-specific knob, highest wins | Path A weight 200 > Path B 100 |
| 2 | Highest Local Preference | AS-wide | Preferred exit from AS | ISP-A LP 300 > ISP-B LP 200 |
| 3 | Locally originated | Local router | Routes you injected yourself win | `network 10.0.0.0/8` |
| 4 | Shortest AS_PATH | Global | Fewer AS hops preferred | `65001 65002` beats `65001 65002 65003` |
| 5 | Lowest Origin type | Global | IGP < EGP < Incomplete | IGP beats Incomplete |
| 6 | Lowest MED | Between same AS | Preferred entry into AS | MED 50 beats MED 100 |
| 7 | eBGP over iBGP | Protocol | External paths preferred | ISP route beats internal |
| 8 | Lowest IGP cost to next hop | IGP | Closest next hop wins | OSPF cost 10 beats 20 |
| 9 | Oldest eBGP route | Stability | Stable path preferred | Older route kept |
| 10 | Lowest BGP Router ID | Tie-break | Lower RID wins | 1.1.1.1 < 2.2.2.2 |
| 11 | Lowest neighbor IP | Last resort | Final deterministic choice | 192.0.2.1 < 192.0.2.2 |
<!-- /img-text:1 -->
BGP ROUTE SELECTION – TIE BREAKERS (CHEAT SHEET)
🧠 How to Remember the Logic
Policy → Path Quality → Topology → Stability → Random
```
Weight → Local Pref → AS_PATH → MED → eBGP → IGP → Age → IDs
```
🎯 Very Small Real-World Example
Two paths to 8.8.8.0/24:
```
Path A: ISP-A
Local_Pref: 200
AS_PATH: 65001 65010
MED: 100
Path B: ISP-B
Local_Pref: 150
AS_PATH: 65002
MED: 50
```
Decision:
Local Pref checked first → Path A wins
AS_PATH and MED are never evaluated
👉 Higher rules stop evaluation immediately
⚠️ Common Exam Traps
| Trap | Correct Understanding |
|---|---|
| MED compared across all ASes | ❌ Only same neighboring AS |
| AS_PATH checked before Local Pref | ❌ Local Pref comes first |
| Weight shared across routers | ❌ Local only |
| Router ID used early | ❌ Absolute last |

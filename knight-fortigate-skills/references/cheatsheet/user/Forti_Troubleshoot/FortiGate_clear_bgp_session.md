---
topic: "FortiGate clear bgp session"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate clear bgp session

FortiGate — Restart / Clear BGP (CHEAT SHEET)
🔴 First Rule (Must Remember)
“Clear” does NOT always mean “restart the session.”
There are two classes of BGP clears:
Hard clear → session reset (traffic impact)
Soft clear → policy refresh (safe)
1️⃣ HARD CLEAR (SESSION RESET)
These commands tear down the BGP session
TCP drops → FSM restarts → routes withdrawn → re-learned
⚠️ Use ONLY during maintenance or emergencies
<!-- img-text:1 -->
| Command | What It Does | Impact |
|---|---|---|
| `clear bgp all` | Resets all BGP peers | 🔥 High |
| `clear bgp as <AS>` | Clears peers in AS | 🔥 High |
| `clear bgp ip <IP>` | Clears specific peer | 🔥 Medium |
| `clear bgp external` | Clears all eBGP peers | 🔥 High |
| `clear bgp ipv6` | Clears IPv6 peers | 🔥 Medium |
<!-- /img-text:1 -->
What Actually Happens
TCP 179 resets
BGP states go Idle → Established
Routes withdrawn then reinstalled
2️⃣ HARD CLEAR (DIRECTIONAL)
These also reset sessions, but apply directionally.
3️⃣ SOFT CLEAR (SAFE — NO SESSION RESET)
✅ Preferred in production
TCP stays UP
No FSM restart
<!-- img-text:2 -->
| Command | What It Refreshes | Safe? |
|---|---|---|
| `soft in` | Reprocess received routes | ✅ Yes |
| `soft out` | Re-advertise routes | ✅ Yes |
| `soft vrf-leak` | Refresh leaked routes | ✅ Yes |
| `vpnv4/vpnv6 unicast soft in/out` | VPN routes only | ✅ Yes |
| `l2vpn evpn soft in/out` | EVPN routes | ✅ Yes |
<!-- /img-text:2 -->
Only routing information refreshed
4️⃣ Common Real-World Use Cases
✅ Use Soft Clear when:
You changed route-map
You modified prefix-list
You updated community policy
You changed LOCAL_PREF / MED
You want zero traffic impact
```
execute router clear bgp soft in
execute router clear bgp soft out
```
❌ Avoid Hard Clear unless:
Session is stuck
Capability negotiation failed
TCP issue recovered
Peer explicitly requests reset

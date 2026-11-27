---
topic: "fortigate-ntp-cheatsheet"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# fortigate-ntp-cheatsheet

FortiGate NTP & Time
```
Config • Verify • Time troubleshooting
```
1 — Configure NTP (custom server)
```
config system ntp
  set ntpsync enable        # master switch: act as NTP client
  set type custom           # your own server (fortiguard = Fortinet pool)
  config ntpserver
    edit 1
      set server 172.16.71.99
    next
  end
  set server-mode disable   # enable only if FG should serve time
end
```
2 — Verify
```
show system ntp                     # config
show full-configuration system ntp  # + defaults (syncinterval, interface)
diagnose sys ntp status             # THE truth: synced? reachable? offset?
execute time                        # current clock + last sync
```
| diagnose sys ntp status field | Means |
|---|---|
| synchronized: yes | Clock is disciplined to a server. |
| reachable | Server answered (UDP 123 open, routed). |
| selected | This server is the chosen source. |
| reference time ... UTC | Authoritative UTC. Ground truth. |
| clock offset | FG clock vs server, in sec. Should shrink to ~0. |
3 — Fields worth knowing
| Field | Meaning / gotcha |
|---|---|
| set ntpsync enable | Without it, servers configured but no sync. |
| set type custom\|fortiguard | custom = your server; fortiguard needs internet. |
| set server-mode enable | FG answers NTP for downstream devices. |
| set interface fortilink | Server-mode LISTEN iface (not client egress). |
| interface-select-method auto | Client egress: routing picks iface (e.g. port6). |
| set source-ip x.x.x.x | Optional: pin the source address for sync. |
Why NTP matters on a firewall: log correlation, VPN/SSL cert validity, time-based policies, auth tokens. Wrong clock can break IPsec.
4 — Time troubleshooting method
A displayed clock = UTC + timezone offset + DST rule, applied per-view. GUI, CLI, and logs can disagree while the UTC clock is perfect.
| Symptom | Likely cause / check |
|---|---|
| GUI vs CLI differ | Stale render, or tz/DST rendered differently per path. |
| Persistent 1h gap | Stale DST rule in one code path (e.g. Iran post-2022). |
| set dst fails | No dst key in newer FortiOS; DST comes from tz data. |
| gui-date-time-source | system = FG clock; browser = your PC clock. |
Ground-truth rule — never trust a rendered clock:
```
diagnose sys ntp status      # read 'reference time ... UTC'
correct local = that UTC + your timezone offset
# whichever view matches is right; the other has a tz/DST bug
```
Fix / workaround:
```
config system global
  set timezone 80      # 80 = GMT/UTC: no offset or DST to misfire
end
# or upgrade FortiOS for corrected tz data
```
Discovery tip: type 'set' alone to list every valid key for your version; 'set timezone ?' dumps the numbered zone list.

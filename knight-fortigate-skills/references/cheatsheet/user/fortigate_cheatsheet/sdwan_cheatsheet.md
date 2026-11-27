---
topic: "sdwan cheatsheet"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# sdwan cheatsheet

One-page “Teacher’s” cheat-sheet
ENABLE   config system settings set sdwan-enable enable
BUILD
Members  →  Zone  →  SLA  →  Service‑rule
(M‑Z‑S‑R)
MEMBER knobs
priority  weight  cost   zone
SLA probe types
ping  http  tcp-echo  udp-echo
passive  (session-derived)
embedded-db (Office365 etc.)
RULE strategy
manual  best-quality  lowest-cost
maximum-bandwidth  load-balance
MATCH objects (top→bottom)
app, isdb, category, addr, ds, port, default
MONITOR
```
   diag sys sdwan health-check
   diag sys sdwan service id <n>
```
FortiView → SD-WAN Monitor
TROUBLE
probe‑fails? verify routing‑lookup, firewall policy, ISP ACL
sessions-stuck?  set firewall-session-dirty check-all|new
HA / UPGRADE
```
   set upgrade-mode uninterruptible
```

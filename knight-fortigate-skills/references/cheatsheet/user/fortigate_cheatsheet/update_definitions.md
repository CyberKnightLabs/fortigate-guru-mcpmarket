---
topic: "update definitions"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# update definitions

```
get system fortiguard-service status
```
NAME               VERSION            LAST UPDATE          METHOD    EXPIRE
AV Engine           7.035  signed    2024-11-14 00:28:00  manual    2025-07-08 23:59:59
Virus Definitions   1.000  signed    2018-04-09 18:07:00  manual    2025-07-08 23:59:59
Extended set        1.000  signed    2018-04-09 18:07:00  manual    2025-07-08 23:59:59
Important Tip:
GUI reflects global default settings
CLI may show different results if you're in a specific VDOM or per-feature config
How to update manual
Issue  the command
```
execute update-now
```
how to verify manual update?
```
diagnose debug application update -1
diagnose debug enable
```
after the debug make sure you disable it
```
diagnose debug disable
```
how to change the update from manual method to automatic
<!-- img-text:1 -->
✅ Summary of what you need:

| Goal | What to do |
|---|---|
| Enable automatic updates | `config system autoupdate schedule` + `enable` |
| Set FortiGuard to check frequently | `set frequency every` |
| Trigger a manual update | `execute update-now` |
| Force re-check from FDS | `execute update-now` or wait for schedule |
| See method change to "scheduled" | Wait until auto-update occurs at least once |
<!-- /img-text:1 -->
Confirm auto mode is in place
```
config system autoupdate schedule
set status enable
set frequency every
end
diagnose autoupdate status
```

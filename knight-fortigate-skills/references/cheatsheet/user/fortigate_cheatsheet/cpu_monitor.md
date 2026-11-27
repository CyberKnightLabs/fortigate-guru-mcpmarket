---
topic: "cpu monitor"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# cpu monitor

<!-- img-text:1 -->
```
# get system performance status
# diagnose sys top
```
<!-- /img-text:1 -->
<!-- img-text:2 -->
GUI screenshot (FortiGate-61E):
Dashboard > Status > CPU or Memory > Process monitor
- Window "Process Monitor - FortiGate-61E": CPU usage line graph (0%-100%, "40 seconds ago" to "Now") and a donut chart showing "1.82 GiB" (callout: "Total memory").
- Buttons: pause, "Kill Process", Search field.
- Process table (sorted by CPU, first rows):

| PID | Command | CPU | Memory | State | PSS |
|---|---|---|---|---|---|
| 726 | httpsd | 14.0% | 0.2% | S | 3.04 MiB |
| 730 | httpsd | 3.0% | 0.1% | [UNREADABLE] | 2.25 MiB |
| 159 | node | 1.8% | 2.9% | [UNREADABLE] | 54.19 MiB |
| 729 | httpsd | 0.4% | 0.1% | [UNREADABLE] | 2.36 MiB |
| 1 | initXXXXXXXXXXX | 0.2% | 0.3% | [UNREADABLE] | 4.6 MiB |
| 85 | insmod | 0.2% | 0.0% | S | 204 KiB |
| 164 | forticron | 0.2% | 0.3% | S | 5.56 MiB |
| 177 | wad | 0.2% | 0.1% | S | 2.07 MiB |
| 195 | cw_acd | 0.2% | 0.5% | S | 9.01 MiB |
| 202 | flpold | 0.2% | 0.0% | S | 462 KiB |
| 233 | wad_usrinfohist | 0.2% | 0.1% | S | 1.78 MiB |
| 725 | httpsd | 0.2% | 0.2% | S | 4.08 MiB |
| 732 | httpsd | 0.2% | 0.2% | S | 3.75 MiB |
| 106 | cmdbsvr | 0.0% | 0.8% | S | 14.62 MiB |
| 119 | zebos_launcher | 0.0% | 0.0% | S | 593 KiB |
| 120 | nsm | 0.0% | 0.3% | S | 5.16 MiB |
| 121 | ripd | 0.0% | 0.2% | S | 3.03 MiB |
| 122 | ripngd | 0.0% | 0.2% | S | 2.96 MiB |

(State values for PIDs 730, 159, 729 and 1 are hidden behind the "Total memory" callout.)
<!-- /img-text:2 -->
<!-- img-text:3 -->[screenshot text omitted]<!-- /img-text:3 -->

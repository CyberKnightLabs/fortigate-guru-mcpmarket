---
topic: "analzye ha"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# analzye ha

HA mode
```
Mode: HA A-P
```
Active-Passive cluster
Only one primary forwards traffic
Override setting
```
override: disable
```
Very important meaning (Fortinet rule):
When override is disabled, the device that becomes primary keeps that role until it fails — even if the original primary comes back.
Primary election reason
```
FGVM...7649 is selected as the primary because its override is larger than peer member FGVM...7650
```
Primary was elected based on priority
But override is currently disabled, so future re-election will not preempt
Configuration status
```
Configuration Status:
  FGVM...7649: in-sync
  FGVM...7650: in-sync
```
Configurations are synchronized
No mismatch or sync reset ongoing
Interface monitoring
```
port7: physical/1000auto, up
```
Port7 is monitored
Link status affects HA behavior

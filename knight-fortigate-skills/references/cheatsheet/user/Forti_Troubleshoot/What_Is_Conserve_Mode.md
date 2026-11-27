---
topic: "What Is Conserve Mode"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What Is Conserve Mode

🔒 What Is Conserve Mode?
Conserve mode is a self-protection mechanism in FortiOS that activates when memory usage crosses defined thresholds, to prevent the firewall from becoming unresponsive or crashing.
It is:
Automatic
Memory-driven
Kernel-controlled
Temporary (exits automatically when memory recovers)
🎯 Why Conserve Mode Exists
FortiGate memory is shared across kernel, sessions, UTM engines, caches, and daemons.
If memory exhaustion occurs:
New sessions cannot be allocated
Kernel instability may occur
Device may reboot or lock up
➡️ Conserve mode prevents this before total failure.
🚦 Memory Thresholds (Critical Concept)
FortiOS uses three configurable thresholds, defined as percentage of total RAM.
<!-- img-text:1 -->
Threshold Levels

| Threshold | Meaning | Default |
|---|---|---|
| Extreme | Start aggressively dropping new sessions | 95% |
| Red | Enter conserve mode | 88% |
| Green | Exit conserve mode | 82% |
<!-- /img-text:1 -->
🔴 Threshold Levels
|  |
|---|
CLI Configuration (Global Only)
```
config system global
    set memory-use-threshold-extreme 95
    set memory-use-threshold-red 88
    set memory-use-threshold-green 82
end
```
✔ These values apply to the entire FortiGate, not per VDOM.
🧪 How to Check Conserve Mode Status
✅ Primary Diagnostic Command
```
diagnose hardware sysinfo conserve
```
⚠️ What Happens During Conserve Mode?
When conserve mode is ON, FortiOS activates protective restrictions:
🚫 Restricted Actions
❌ System configuration changes blocked
❌ New sessions may be dropped
❌ Quarantine actions skipped
Including FortiSandbox analysis
❌ Some security actions are degraded or bypassed

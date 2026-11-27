---
topic: "sys top"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# sys top

Lesson — diagnose sys top
What this question is really testing
This question tests whether you understand:
How diagnose sys top sorting works
That sorting is interactive, not command-based
How to interpret memory vs CPU usage correctly
It is not testing:
What miglogd does
Process tuning
Performance optimization
Core concept (Fortinet rule)
```
diagnose sys top can be sorted dynamically using keyboard shortcuts.
```
These shortcuts are documented in the Fortinet CLI Reference.
The two most important interactive keys
| Key | Effect |
|---|---|
| m | Sort processes by memory usage |
| c | Sort processes by CPU usage |
This sorting happens immediately, without restarting the command.

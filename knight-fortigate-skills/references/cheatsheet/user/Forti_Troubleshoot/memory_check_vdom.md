---
topic: "memory check - vdom"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# memory check - vdom

The FortiGate kernel has direct access to the entire system memory.
There is no hard memory partition per VDOM at the kernel level.
All VDOMs share the same physical RAM pool, even though they are logically isolated.
🔍 Key Command
```
diagnose hardware sysinfo memory
```
<!-- img-text:1 -->
VDOM Reality Check

| Statement | True / False |
|---|---|
| Each VDOM has dedicated RAM | ❌ False |
| Memory is shared at kernel level | ✅ True |
| One VDOM can impact others | ✅ True |
| Resource limits are logical, not physical | ✅ True |
<!-- /img-text:1 -->
This command shows kernel-level memory statistics (Linux /proc/meminfo style).
🧪 Best Practice Checks
✅ Check memory health:
```
diagnose hardware sysinfo memory
```
✅ Check top memory consumers:
```
diagnose sys top
```
Check per-VDOM session pressure:
```
diagnose sys session stat
```
🧠 Can RAM be limited per VDOM on FortiGate?
❌ Hard RAM limits per VDOM: NOT supported
FortiGate does not support allocating or reserving a fixed amount of RAM per VDOM.
Why?
Because:
Memory is managed by the kernel
VDOMs are logical constructs, not virtual machines
The kernel sees one global memory pool
📘 Document reference (FortiOS Administration Guide – VDOM architecture)
“The kernel accesses the entire system memory directly.”
This line (from Fortinet training material and Admin Guide memory sections) explicitly confirms:
Memory is not segmented per VDOM
There is no per-VDOM RAM isolation
This matches the slide you shared.

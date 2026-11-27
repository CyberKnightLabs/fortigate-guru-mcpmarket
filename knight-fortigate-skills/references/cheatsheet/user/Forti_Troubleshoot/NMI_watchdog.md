---
topic: "NMI watchdog"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# NMI watchdog

2️⃣ What the NMI Watchdog Is (Conceptually)
NMI = Non-Maskable Interrupt
An NMI:
Cannot be ignored by the CPU
Interrupts the system regardless of kernel state
Forces the kernel to dump its state
NMI Watchdog Purpose
The NMI watchdog exists to:
Detect a hard system hang
Force a controlled crash
Generate a crash dump for Fortinet TAC
This is intentional, not dangerous, when used correctly.
3️⃣ Why Fortinet Wants the Device to Crash
This sounds counterintuitive, but it is critical:
A frozen device with no crash dump is undebuggable.
Fortinet cannot:
Reproduce scheduler deadlocks
Inspect kernel stacks
Analyze daemon starvation
without a crash dump.
So the goal is:
➡️ Turn a silent freeze into an analyzable crash
4️⃣ Enabling the NMI Watchdog (Before the Freeze)
This must be done in advance.
```
diagnose sys nmi-watchdog enable
```
What this does
Monitors daemon scheduling
If no daemon is scheduled for ~10 minutes, the system:
Triggers an NMI
Forces a kernel panic
Generates a crash dump
📌 This command is:
Supported on multi-CPU platforms
Commonly requested by Fortinet TAC
Safe to leave enabled during investigation
5️⃣ After the Device Freezes
If the model has a physical NMI button
Keep a laptop connected to the console
When the device freezes:
Press the NMI button
The system immediately crashes
Crash dump is written to disk
⚠️ Not all FortiGate models have an NMI button
(mid-range and low-end models often do not)
6️⃣ What Data Is Captured in an NMI Crash
A successful NMI crash dump contains:
Kernel stack traces
CPU core states
Scheduler queues
Spinlock holders
IRQ states
Memory allocator state
Daemon backtraces
This is gold for Fortinet TAC.
7️⃣ What NMI Watchdog Is NOT
<!-- img-text:1 -->
| Myth | Reality |
|---|---|
| NMI is a reboot | No — it's a forced crash |
| Fixes the issue | No — it exposes the issue |
| Needed for high CPU | No |
| Related to conserve mode | No |
| Everyday admin tool | No |
<!-- /img-text:1 -->
Important to avoid misuse:
|  |
|---|

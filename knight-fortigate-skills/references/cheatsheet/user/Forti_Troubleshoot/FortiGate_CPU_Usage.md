---
topic: "FortiGate CPU Usage"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate CPU Usage

FortiGate CPU Usage —
🧩 CPU Execution Spaces (How FortiGate Uses CPU)
FortiGate CPU time is divided into three distinct spaces:
👤 User Space
Runs FortiOS application daemons
Examples:
```
ipsengine
wad
scanunitd
httpsd
```
Indicates feature processing (UTM, proxy, management)
🔎 High User CPU usually means:
Heavy UTM inspection
Proxy mode traffic
Management-plane load (GUI, logs, API)
🧠 System Space
Executes kernel-level code
Handles:
Routing
Session table operations
Memory management
Packet path logic
🔎 High System CPU usually means:
Kernel stress
Internal FortiOS processing
Often requires Fortinet TAC for deep analysis
⚡ Interrupt Space (IRQ / SoftIRQ)
Handles hardware and network interrupts
Triggered mainly by incoming packets
🔎 High Interrupt CPU usually means:
L2 broadcast / multicast storms
Too many non-offloaded sessions
High session setup rate
NPU not offloading traffic efficiently
📊 Key Commands and What They Really Tell You
🔹 High-Level Snapshot (NOT real-time)
```
get system performance status
```
Shows:
CPU states: user, system, irq, softirq, idle
Memory usage
Session counters
Use this to classify the problem, not to debug it.
🔥 Real-Time CPU Breakdown (Primary Tool)
```
diagnose sys top
```
Correlate daemon to feature:
IPS → traffic inspection
WAD → proxy / web
HTTPSD → management
Use application-specific diagnose/debug
Optimize policy, inspection mode, or feature usage
🟡 If CPU is high in System Space
Kernel-intensive operations
Often not resolvable by config alone
```
Next steps:
```
Collect diagnostics
Open Fortinet TAC case
CPU profiling may be required
🔴 If CPU is high in Interrupt Space (IRQ)
Check session counters:
```
get system performance status
```
Check interrupt distribution:
```
diagnose hardware sysinfo interrupts
```
Common root causes:
Broadcast storms
Excessive new sessions/sec
NPU not offloading traffic
Bad NIC / cabling / upstream issue

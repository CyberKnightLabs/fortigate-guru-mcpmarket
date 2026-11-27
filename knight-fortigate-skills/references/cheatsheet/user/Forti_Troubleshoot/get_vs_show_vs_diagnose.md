---
topic: "get vs show vs diagnose"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# get vs show vs diagnose

<!-- img-text:1 -->
🧩 Core Comparison Table (Memorize This)

| Category | Purpose | Data Type | Examples | Used for |
|---|---|---|---|---|
| `get` | System state | Summarized | system status, HA | Inventory, health |
| `show` | Configuration | Static | policies, interfaces | Validation, audit |
| `diagnose` | Runtime internals | Live | CPU, memory, flow | Troubleshooting |
<!-- /img-text:1 -->
1️⃣ get — Read-only system state (high-level)
What get is for
```
get commands retrieve pre-formatted, summarized system state.
```
Think of get as:
Inventory
Status snapshot
Health overview
Characteristics
Read-only
No runtime internals
No live per-process metrics
Often not filterable
Output is atomic (single generated block)
Typical use cases
Firmware & build info
Database versions
License status
HA state
Interface status (high-level)
Examples
```
get system status
get system info
get system performance status
get system ha status
get system interface
```
What get will NEVER give you
❌ Per-process CPU
❌ Slab usage
❌ Session internals
❌ Debug-level detail
2️⃣ show — Configuration visibility (CMDB view)
What show is for
```
show displays what is configured, not what is happening right now.
```
Think of show as:
“What is written in the configuration database?”
Characteristics
Reads the CMDB (config database)
Static configuration only
Fully filterable by context (sometimes via grep-like behavior, sometimes not)
Deterministic output
Typical use cases
Verify configuration
Compare expected vs actual config
Export config for audits
Pre/post-change validation
Examples
```
show system global
show system interface
show firewall policy
show router static
show system vdom
```
Important distinction
```
show ≠ runtime
It tells you what should happen, not what is happening.
```
3️⃣ diagnose — Runtime & troubleshooting (deep visibility)
What diagnose is for
```
diagnose exposes live system internals, kernel state, and runtime behavior.
```
Think of diagnose as:
Real-time monitoring
Kernel inspection
Performance troubleshooting
TAC-level visibility
Characteristics
Live data
Often very verbose
Can impact performance if misused
Some commands are dangerous if run incorrectly
Output can change second by second
Typical use cases
CPU / memory analysis
Session tracking
Packet flow debugging
Slab and cache inspection
NP offload verification
Examples
```
diagnose sys top
diagnose sys session list
diagnose hardware sysinfo memory
diagnose hardware sysinfo slab
diagnose debug flow
diagnose sniffer packet
```

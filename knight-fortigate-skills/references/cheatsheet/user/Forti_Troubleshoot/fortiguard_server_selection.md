---
topic: "fortiguard server selection"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# fortiguard server selection

Cheat Sheet — FortiGuard Server Selection
Selection priority (memorize this order)
1️⃣ Server health (flags)
2️⃣ Lowest RTT (MOST IMPORTANT)
3️⃣ Weight (tie-breaker only)
Exam traps to avoid
❌ Choosing highest weight automatically
❌ Ignoring RTT
❌ Ignoring degraded server flags
❌ Assuming closest geography always wins
One-line exam rule
FortiGate prefers the healthiest FortiGuard server with the lowest RTT, not the highest weight.
When to use diagnose debug rating
FortiGuard lookup problems
Rating delays
Web / App / IPS reputation issues
Exam questions about FDS selection

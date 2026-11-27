---
topic: "ospf prefix"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ospf prefix

1️⃣ First: What a Distribute-List REALLY Is (Conceptual Model)
Core truth (this is critical):
A distribute-list does NOT control what OSPF learns.
It controls what OSPF installs into the routing table.
2️⃣ Is a Distribute-List Mandatory?
❌ NO — absolutely not mandatory
By default:
All OSPF routes are accepted into the routing table
No filtering occurs
✅ You only need distribute-lists when:
<!-- img-text:1 -->
| Scenario | Reason |
|---|---|
| You want to block specific routes | Security / policy |
| You want to allow only specific routes | Tight control |
| You are preventing route leaks | Multi-domain |
| You redistribute external routes | Sanity control |
| You want deterministic routing | Large environments |
<!-- /img-text:1 -->
3️⃣ Why FortiGate Uses Prefix-Lists (Not ACLs)
FortiGate follows RFC-compliant route filtering, not packet filtering.
Prefix-list advantages:
Prefix + mask logic
Length-based matching (ge / le)
Deterministic ordering
Scales cleanly
This is why:
```
set distribute-list-in "Allow-8.8.8.8/32"
```
must reference a prefix-list, not a firewall policy or ACL.
4️⃣ Prefix-List Matching Logic (This Is Where Most People Fail)
A prefix-list rule has TWO conditions:
1️⃣ Network match
2️⃣ Prefix length match
Both must be TRUE.
Example from your failure case
Advertised route:
Prefix-list rule:
```
set prefix 8.8.8.0 255.255.255.0
```
❌ Why it failed:
Network match: ❌ (8.8.8.8 ≠ 8.8.8.0)
Length match: ❌ (/32 ≠ /24)
OSPF behavior is exact and strict.
5️⃣ Prefix-List Rule Anatomy (Deep Breakdown)
```
set prefix <network> <mask>
set ge <min-prefix-length>
set le <max-prefix-length>
```
<!-- img-text:2 -->
| Component | Purpose |
|---|---|
| prefix | Base network |
| mask | Network boundary |
| ge | Minimum prefix length allowed |
| le | Maximum prefix length allowed |
<!-- /img-text:2 -->
Rule evaluation logic:
If ge and le are unset, FortiGate assumes:
```
exact match only
```
6️⃣ Writing Prefix-Lists Correctly (Patterns You MUST Know)
✅ Pattern 1: Allow ONE exact host route (your final fix)
```
set prefix 8.8.8.8 255.255.255.255
```
✔ Matches only:
```
8.8.8.8/32
```
Use this when:
Allowing loopbacks
Allowing default routes (/32 host routes)
Tight security
✅ Pattern 2: Allow /32s inside a /24
```
set prefix 8.8.8.0 255.255.255.0
set ge 32
```
✔ Matches:
```
8.8.8.8/32
8.8.8.9/32
...
```
❌ Does NOT match:
```
8.8.8.0/24
```
Use this when:
You want hosts but not aggregates
✅ Pattern 3: Allow a subnet and everything inside it
```
set prefix 8.8.8.0 255.255.255.0
set ge 24
set le 32
```
✔ Matches:
```
8.8.8.0/24
8.8.8.8/32
```
❌ Pattern 4: Common Mistake (Your original error)
```
set prefix 8.8.8.0 255.255.255.0
```
✔ Matches:
```
ONLY 8.8.8.0/24
```
❌ Will NOT match:
```
8.8.8.8/32
```
7️⃣ Rule Order Matters (FortiGate Is Deterministic)
Prefix-list rules are evaluated:
Top-down
First match wins
Best practice structure:
```
edit 1
 allow specific routes
edit 100
 deny everything else
```
Example:
```
edit 1
 set prefix 8.8.8.8 255.255.255.255
next
edit 100
 set action deny
 set prefix 0.0.0.0 0.0.0.0
 set ge 0
 set le 32
```
8️⃣ How Distribute-List-IN Works in OSPF
```
LSDB  →  Distribute-List  →  Routing Table
```
Route enters LSDB always
Route passes filter
Route installed into RIB
This explains your screenshot sequence perfectly.
9️⃣ Verification Checklist (Operational Workflow)
Step 1 – Is the route generated?
```
get router info routing-table all
```
Step 2 – Is the route advertised?
```
get router info ospf database brief
```
Step 3 – Is filtering applied?
```
show router ospf
```
Look for:
```
set distribute-list-in
```
Step 4 – Validate prefix-list logic
```
show router prefix-list
```
🔧 FULL CONFIG (Copy–Paste Ready)
1️⃣ Create prefix-list
```
config router prefix-list
    edit "PL-ALLOW-8.8.8.8-32"
        config rule
            edit 1
                set prefix 8.8.8.8 255.255.255.255
            next
        end
    next
end
```
2️⃣ Apply distribute-list to OSPF (INBOUND)
```
config router ospf
    set distribute-list-in "PL-ALLOW-8.8.8.8-32"
end
```
✅ Result
✔ Route appears in LSDB
✔ Route appears in routing table
❌ All other OSPF routes blocked
✅ Scenario 2 — Allow ALL /32 host routes inside 8.8.8.0/24
🔹 What this does
Allows: 8.8.8.x/32 only
Blocks: 8.8.8.0/24 aggregate
🔧 FULL CONFIG
1️⃣ Prefix-list
```
config router prefix-list
    edit "PL-ALLOW-8.8.8-HOSTS"
        config rule
            edit 1
                set prefix 8.8.8.0 255.255.255.0
                set ge 32
            next
        end
    next
end
```
2️⃣ Apply to OSPF
```
config router ospf
    set distribute-list-in "PL-ALLOW-8.8.8-HOSTS"
end
```
✅ Result
✔ 8.8.8.8/32 → allowed
✔ 8.8.8.9/32 → allowed
❌ 8.8.8.0/24 → blocked
✅ Scenario 3 — Allow 8.8.8.0/24 AND all subnets inside it
🔹 What this does
Allows aggregate
Allows more-specific routes
Typical enterprise behavior
🔧 FULL CONFIG
1️⃣ Prefix-list
```
config router prefix-list
    edit "PL-ALLOW-8.8.8-ALL"
        config rule
            edit 1
                set prefix 8.8.8.0 255.255.255.0
                set ge 24
                set le 32
            next
        end
    next
end
```
2️⃣ Apply to OSPF
```
config router ospf
    set distribute-list-in "PL-ALLOW-8.8.8-ALL"
end
```
✅ Result
✔ 8.8.8.0/24 → allowed
✔ 8.8.8.8/32 → allowed
🧠 IMPORTANT: Why You DON’T Need an Explicit DENY
FortiGate behavior:
Implicit deny exists at the end of prefix-lists
If no rule matches → route is dropped
So this is normal and expected.
🔍 Verification Commands (Always Do This)
```
get router info ospf database brief
```
✔ Confirms LSDB
```
get router info routing-table all
```
✔ Confirms RIB installation
```
show router ospf
```
✔ Confirms distribute-list is active
```
show router prefix-list
```
✔ Confirms prefix logic
🧠 Golden Rule (Memorize This)
Prefix-lists filter routes, not neighbors, not LSAs, not adjacencies.

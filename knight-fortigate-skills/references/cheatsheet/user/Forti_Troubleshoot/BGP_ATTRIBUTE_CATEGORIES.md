---
topic: "BGP ATTRIBUTE CATEGORIES"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# BGP ATTRIBUTE CATEGORIES

📘 BGP ATTRIBUTE CATEGORIES – CHEAT SHEET
<!-- img-text:1 -->
Attribute Categories (the "options")

| Category | Mandatory? | Passed to other ASes? | Meaning (Plain English) | Example Attribute |
|---|---|---|---|---|
| Well-known mandatory | Yes | Yes | Must exist in every BGP update | ORIGIN, AS_PATH, NEXT_HOP |
| Well-known discretionary | No | Yes | Known by all, but optional | LOCAL_PREF, ATOMIC_AGGREGATE |
| Optional transitive | No | Yes (even if unknown) | May be ignored but still forwarded | COMMUNITY, AGGREGATOR |
| Optional non-transitive | No | No (stops at AS boundary) | Local use only | MED |
<!-- /img-text:1 -->
🔹 Common BGP Attributes with Examples
<!-- img-text:2 -->
| Attribute | Category | What it Does | Simple Example |
|---|---|---|---|
| ORIGIN | Well-known mandatory | How route was created | IGP < EGP < Incomplete |
| AS_PATH | Well-known mandatory | List of ASes the route passed | `65001 65002 65003` |
| NEXT_HOP | Well-known mandatory | Next hop IP to reach prefix | `192.0.2.1` |
| LOCAL_PREF | Well-known discretionary | Preferred exit **inside AS** | Higher = better |
| MED | Optional non-transitive | Preferred entry **into AS** | Lower = better |
| COMMUNITY | Optional transitive | Tag routes with meaning | `no-export`, `65001:100` |
| AGGREGATOR | Optional transitive | Who summarized the route | AS + Router ID |
| ATOMIC_AGGREGATE | Well-known discretionary | Info lost during summarization | "Don't de-aggregate" |
<!-- /img-text:2 -->
🎯 Real-World Mini Examples (Very Important)
Example 1 – LOCAL_PREF (Inside your AS)
```
ISP-A Local_Pref = 200
ISP-B Local_Pref = 100
```
➡ Traffic leaves via ISP-A
📌 Used for outbound traffic engineering
Example 2 – AS_PATH (Shortest wins)
```
Path 1: 65001 65002
Path 2: 65001 65002 65003
```
➡ Path 1 wins (shorter AS_PATH)
Example 3 – MED (Between ASes)
```
ISP advertises:
Link-1 MED 50
Link-2 MED 100
```
➡ Neighbor enters via Link-1
📌 Used for inbound traffic engineering
Example 4 – COMMUNITY (Policy tagging)
```
Community: no-export
```
➡ Route will not be advertised outside local AS
📘 BGP ATOMIC_AGGREGATE — DEEP DIVE (CHEAT SHEET)
🔹 What is ATOMIC_AGGREGATE?
ATOMIC_AGGREGATE is a BGP attribute that signals information loss due to route aggregation (summarization).
It tells downstream routers:
“This route was summarized, and some more-specific path details were removed.”
🔹 Attribute Classification
| Property | Value |
|---|---|
| Category | Well-known discretionary |
| Mandatory | ❌ No |
| Must be recognized | ✅ Yes (well-known) |
| Passed to other ASes | ✅ Yes |
| Used in best-path decision | ❌ No |
🔹 Why Does ATOMIC_AGGREGATE Exist?
When BGP summarizes routes, it may:
Remove more-specific prefixes
Remove AS_PATH information
Hide alternate paths
This can create suboptimal routing or policy violations.
ATOMIC_AGGREGATE is a warning flag, not a policy tool.
🔹 When Is ATOMIC_AGGREGATE Set?
It is set automatically when:
A router aggregates routes
AND the aggregation loses path information
AND the router cannot preserve all original attributes
Typical trigger:
```
aggregate-address 10.0.0.0/8 summary-only
```
🔹 Relationship to AGGREGATOR Attribute
| Attribute | Purpose |
|---|---|
| ATOMIC_AGGREGATE | “Info was lost” |
| AGGREGATOR | “Who performed the aggregation” |
They are usually seen together.
🔹 Simple Visual Example
Before Aggregation
```
10.1.1.0/24 via AS 65010
10.1.2.0/24 via AS 65020
```
After Aggregation
```
10.1.0.0/16
AS_PATH: 65000
ATOMIC_AGGREGATE: set
AGGREGATOR: AS 65000, Router-ID 1.1.1.1
```
➡ Downstream routers cannot see:
Which /24 came from which AS
Which path was better

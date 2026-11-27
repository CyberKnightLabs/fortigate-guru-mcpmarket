---
topic: "troubleshoot stub"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# troubleshoot stub

Devices
FGT-A → ABR
Area 0.0.0.0 (backbone)
Area 0.0.0.5
FGT-C → ASBR
Redistributing static routes
FGT-B → Internal router
Lives only in Area 0.0.0.5
2️⃣ What SHOULD happen (normal OSPF behavior)
FGT-C (ASBR) redistributes static routes
→ Creates Type-5 LSAs (External LSAs)
FGT-A (ABR) receives Type-5 LSAs
→ Floods them into other areas if allowed
FGT-B should receive those routes
→ Install them in routing table as O E2
3️⃣ What ACTUALLY happens (your issue)
From your screenshots:
On FGT-A (ABR)
You see:
✅ Type-5 LSAs present
✅ Routes like:
```
10.40.1.0/24
172.16.100.0/24
```
This proves:
Redistribution is working
ASBR is correct
ABR is receiving external routes
On FGT-B (Area 0.0.0.5)
You see:
❌ NO Type-5 LSAs
❌ External routes missing from routing table
But you DO see:
Summary LSAs
Default route 0.0.0.0
4️⃣ Root Cause (This is the key learning)
🔴 Area 0.0.0.5 is a STUB area
<!-- img-text:1 -->
| Area Type | Allows Type-5 LSAs? |
|---|---|
| Normal | ✅ Yes |
| Stub | ❌ No |
| Totally Stub | ❌ No |
| NSSA | ⚠️ Type-7 only |
<!-- /img-text:1 -->
❗ Important Rule
Type-5 LSAs are BLOCKED in Stub areas
So even though:
The ABR has the routes
The ASBR advertises them correctly
➡️ FGT-B will NEVER receive them
This is expected behavior, not a bug.
5️⃣ How OSPF compensates in a Stub Area
Because Type-5 LSAs are blocked, the ABR does this instead:
Injects a default route (0.0.0.0/0)
Allows internal traffic to exit the area via the ABR
That is exactly what your screenshots show.
6️⃣ Solution Options (Choose based on design)
✅ Option 1 – Keep Stub Area (Recommended for edge sites)
Use the default route only
✔ Simple
✔ Scalable
✔ Secure
❌ No visibility of individual external routes
➡️ NO change needed
✅ Option 2 – Change area to NORMAL (Allow external routes)
If you must see external routes on FGT-B:
On FGT-B
```
config router ospf
    config area
        edit 0.0.0.5
            unset type
        next
    end
end
config router ospf
    config area
        edit 0.0.0.5
            unset type
        next
    end
end
```
⚠️ Result:
Type-5 LSAs allowed
More LSDB growth
Less scalable
✅ Option 3 – Use NSSA (Best compromise)
If you want:
Controlled external routes
No full Type-5 flooding
➡️ Use NSSA
On FGT-A (ABR)
```
config router ospf
    config area
        edit 0.0.0.5
            set type nssa
        next
    end
end
```
On FGT-C (ASBR)
```
config router ospf
    set nssa-external enable
end
```
✔ External routes become Type-7
✔ ABR translates Type-7 → Type-5
✔ Cleaner design
7️⃣ Why your configuration FIX worked
From your final screenshot:
```
set type stub
```
Once FGT-B was explicitly configured as stub:
Area type matched the ABR
LSDB synchronized
Default route injected correctly
OSPF stabilized
➡️ Mismatch fixed
8️⃣ Final Mental Model (Remember this)
If routes exist on ABR but not on downstream routers → check AREA TYPE first
<!-- img-text:2 -->
| Symptom | Root Cause |
|---|---|
| No external routes | Stub / Totally Stub |
| Only default route | Stub working correctly |
| Type-5 seen only on ABR | Area filtering |
| LSDB mismatch | Area type mismatch |
<!-- /img-text:2 -->
Quick decision table

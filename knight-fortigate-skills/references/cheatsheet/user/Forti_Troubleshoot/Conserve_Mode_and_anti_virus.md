---
topic: "Conserve Mode and anti virus"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Conserve Mode and anti virus

🧠 Conserve Mode (Advanced) — Inspection & Fail-Open Behavior Cheat Sheet
🔴 Key Principle (Read This First)
Conserve mode is a MEMORY protection state.
Fail-open settings decide what happens to INSPECTION when memory is under pressure.
They are related, but not the same mechanism.
🧩 Inspection Behavior During Conserve Mode
Condition 1 — Below EXTREME threshold
FortiGate is in conserve mode
Memory usage is below memory-use-threshold-extreme
New sessions may still be created
➡️ Inspection behavior depends on av-failopen
Condition 2 — Above EXTREME threshold
Memory usage exceeds extreme threshold
FortiGate enters hard protection mode
🚫 ALL new sessions that require inspection are BLOCKED
Proxy-based
Flow-based
No fail-open applies here
🛠️ av-failopen — Conserve Mode Inspection Control
CLI Location (Global only)
```
config system global
    set av-failopen [off | pass | one-shot]
end
```
This setting applies to:
Proxy-based inspection
Flow-based antivirus inspection
🔹 av-failopen off
Most restrictive
❌ New sessions requiring content scanning are blocked
Security is prioritized over availability
Often used in high-security environments
🔹 av-failopen pass (✅ Default)
Availability-first
✅ New sessions are allowed
❌ Antivirus inspection is bypassed
Inspection automatically resumes after conserve mode exits
📌 This is why traffic may continue flowing during conserve mode.
🔹 av-failopen one-shot
⚠️ Dangerous if misunderstood
Same behavior as pass during conserve mode
BUT:
Antivirus inspection remains bypassed
Even after conserve mode exits
🛑 Requires:
Manual config change or
Device reboot to re-enable antivirus scanning

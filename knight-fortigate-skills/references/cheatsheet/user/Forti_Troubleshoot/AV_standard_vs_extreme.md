---
topic: "AV standard vs extreme"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# AV standard vs extreme

🛡️ FortiGate Antivirus Databases — Cheat Sheet
🔹 Antivirus Databases Overview
FortiGate supports two antivirus databases:
Extended Database (Default)
Extreme Database (Advanced / High-End)
<!-- img-text:1 -->
Extended vs Extreme Database (Key Differences)

| Feature | Extended DB | Extreme DB |
|---|---|---|
| Default database | ✅ Yes | ❌ No |
| Known + recent inactive malware | ✅ Yes | ✅ Yes |
| Zoo / rare / test malware | ❌ No | ✅ Yes |
| Detection depth | Standard enterprise | Maximum |
| Performance impact | Low | Higher (CPU/Memory) |
| Supported models | All FortiGate HW & VM | **High-end models only** |
| License required | AV license | **Same AV license** |
<!-- /img-text:1 -->
📌 Important:
Extreme DB is not a separate license. It is hardware-gated, not license-gated.
🏗️ Which FortiGate Models Support Extreme Database?
✅ Supported (examples)
Extreme DB is available on mid-range to high-end FortiGate appliances, typically:
FG-600E / 600F and above
FG-1000E / 1800F / 2600F / 3000+
Chassis models (FG-3000+, FG-5000 series)
High-end NP-accelerated platforms
❌ Not Supported
Entry & branch models:
FG-40F / 60F / 70G
FG-80F / 100F
Most FortiGate-VM editions
Low-memory / low-CPU platforms
👉 Your FortiGate-70G does NOT support Extreme DB.
It will always use Extended DB, even if the AV license is valid.
🔑 Licensing Clarification (Very Important)
❌ No separate “Extreme DB license”
✅ Uses the same FortiGuard Antivirus license
🚫 Availability depends on hardware capability only
FortiOS will silently ignore use-extreme-db enable on unsupported models
⚙️ CLI Control (When Supported)
```
config antivirus setting
    set use-extreme-db enable
end
```
🔍 Verification:
```
diagnose autoupdate versions
```
If Extreme DB is unsupported:
Command is accepted
Device continues using Extended DB
No error is shown (by design)

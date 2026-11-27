---
topic: "Database Integrity Commands"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Database Integrity Commands

<!-- img-text:1 -->
| Command | What it does (Analogy) |
|---|---|
| `diagnose dvm check-integrity` | Checks/fixes device manager DB (like scanning your contacts for errors) |
| `diagnose cdb upgrade check objcfg-integrity` | Checks config DB for object issues (like verifying your address book for duplicates) |
| `diagnose cdb upgrade check reference-integrity` | Checks/repairs reference tables (like making sure every contact links to a valid email) |
| `diagnose cdb check update-devinfo` | Refreshes device info directly in the DB |
| `diagnose cdb check adom-integrity` | Checks/repairs ADOM DB (think: folder structure for different "projects" in your system) |
| `diagnose cdb check policy-packages` | Checks policy mappings, removes invalid mappings (like cleaning up orphaned rules) |
<!-- /img-text:1 -->
Database Integrity Commands (Think of these as diagnostic “scans” and “repairs”)
Cheat Sheet
Daily Health
Always use GUI/CLI shutdown, never hard power off.
Connect to UPS!
Before Upgrades
Backup!
Log off all admins.
Unlock ADOMs.
Run:
```
diagnose dvm check-integrity
diagnose cdb check adom-integrity
diagnose cdb check policy-packages
```
After Power Loss
Check logs for power failure.
If disk not clean, run:
diagnose system fsck harddisk
Backup before repairs.
If Integrity Error
Run all database check commands.
Repeat if problems persist.
Factory reset & restore from backup if you cannot resolve.
Example Scenario:
You walk in Monday—FortiManager won’t boot cleanly.
Console says disk not unmounted properly.
You run diagnose system fsck harddisk. It repairs and reboots.
You login, but policy push fails.
You run:
```
diagnose dvm check-integrity
diagnose cdb check adom-integrity
diagnose cdb check policy-packages
```
If errors found, follow prompts and rerun until all clear.
If still broken—factory reset, restore backup.

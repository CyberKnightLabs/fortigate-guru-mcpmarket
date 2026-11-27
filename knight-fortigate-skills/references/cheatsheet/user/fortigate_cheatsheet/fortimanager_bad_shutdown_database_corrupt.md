---
topic: "fortimanager bad shutdown - database corrupt"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# fortimanager bad shutdown - database corrupt

1. File System Integrity After Power Failure
Concept
When FortiManager loses power suddenly (for example, someone pulls the plug or there’s a power outage), the file system and database can become corrupted. Imagine your laptop is writing to a Word document, and you yank out the battery—sometimes, when you restart, the file is corrupted or missing some data.
Detection
Alert Message Console & Event Logs:
FortiManager will log a message like:
System lost power at 2023-10-22 10:02
Console on Boot:
You may see:
The disk was not unmounted properly.
You should run 'diag sys fsck harddisk'.
This is similar to how Windows or Linux might check the disk after a “dirty” shutdown.
Repair Process (Analogy: First Aid for Data)
Back up First: Always make a backup before “surgery.”
Run Disk Check:
Command:
```
diagnose system fsck harddisk
```
This checks and repairs the file system (think of it as “chkdsk” in Windows or “fsck” in Linux).
The system will reboot automatically after repair.
Prevention:
Always connect FortiManager to a UPS (uninterruptible power supply), so if the power goes out, the system keeps running, or at least shuts down gracefully.
2. Database Integrity: Best Practices
Why is this important?
FortiManager uses databases for device management, configurations, and policy storage. Corruption here can mean loss of devices, broken policies, or weird errors!
Best Practices (Think of these like “health routines” for your data):
Graceful Shutdown:
Always use GUI or CLI (execute shutdown) to turn off FortiManager.
Hard shutdowns (power off) risk damaging the internal database (just like unplugging a computer).
Follow the Proper Upgrade Path:
Never jump versions randomly! Always upgrade according to Fortinet’s official path.
Enable ADOM Locking:
This prevents multiple admins from making conflicting changes.
Check Database Integrity Before Upgrades:
Log out all admins, unlock all ADOMs, and check DB health.
If you upgrade with a corrupted DB, it could get much worse.
3. Database Integrity Commands (Think of these as diagnostic “scans” and “repairs”)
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
Tip: Sometimes, not all problems are fixed in one run! Re-run commands if issues remain.
How to Use
Before running these:
Backup database
Logout all admins
Unlock all ADOMs
After repairs, always verify by running the commands again!
4. If All Else Fails
If you can't fix the data integrity problem:
Factory reset FortiManager.
Restore from a good backup.
5. Cheat Sheet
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

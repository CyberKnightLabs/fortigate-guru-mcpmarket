---
topic: "what is Failed Reload"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# what is Failed Reload

What is a "Failed Reload" in FortiManager?
Definition:
A "Failed Reload" occurs when FortiManager tries to update the device-level database (internal copy of the firewall's config) from the revision history, and that update fails.
Typical Causes:
Inconsistent or corrupt FortiGate configuration.
Not following the correct upgrade path (for example, skipping intermediate firmware upgrades, or a manual edit that breaks config syntax).
Analogy
Imagine you have a saved version of a Word document (revision history) and want to restore it to your "active" working copy (device-level DB). If the saved file is corrupt or doesn’t match your current Word version, you might get an error.
Why Does This Matter?
If the device-level DB is not updated, FortiManager might not accurately reflect the real configuration on your FortiGate.
You may see sync errors, policy install failures, or device status as "unknown".
Troubleshooting a Failed Reload
Your goal:
Find out where the process is failing, and fix it.
Step-by-Step Guide
Step 1: Get the Device ID
Use:
```
diagnose dvm device list
```
Find the OID (device ID) of the problematic FortiGate.
What This Command Does:
It tries to reload the device-level DB from the revision history.
It outputs each stage of the process so you can see where it fails.
If successful:
You’ll see messages like:
Retrieving configuration file from FGT...
Configuration file import succeeded.
Reloading configuration file...
Configuration reload succeeded.
Device-level DB is now in sync with the firewall!
If it fails:
The output will stop at the failed stage (for example, "import failed" or "reload failed").
The error message helps you determine if the problem is with the revision history, the config file, or the FortiGate itself.
Step 3: Next Actions
If the reload is successful, no new revision is created, but your device DB is now fixed.
If it still fails, you may need to:
Check the FortiGate config for syntax issues or corruption.
Try to retrieve a fresh configuration from the FortiGate.
Rebuild the device DB or even re-add the device in severe cases.
Diagram Explanation
Device Manager:
Holds the device-level DB.
Revision history DB:
Stores all backup config versions.
FortiGate:
Real-world device, source of truth for config.
When a reload fails, it means that the device-level DB in FortiManager cannot be updated from revision history—so troubleshooting is needed.
<!-- img-text:1 -->
Cheat Sheet

| Task | Command / Location |
|---|---|
| Get Device ID | `diagnose dvm device list` |
| Test reload operation | `diagnose test deploymanager reloadconf <devid>` |
| If fails: check config | On FortiGate, look for config errors or corruption |

Summary Table

| Symptom | Likely Cause | First Troubleshooting Step |
|---|---|---|
| Reload fails | Corrupt/incompatible config | Run `diagnose test deploymanager reloadconf` |
| Still failing | Major DB or config issue | Check FortiGate config, or re-add device |
<!-- /img-text:1 -->

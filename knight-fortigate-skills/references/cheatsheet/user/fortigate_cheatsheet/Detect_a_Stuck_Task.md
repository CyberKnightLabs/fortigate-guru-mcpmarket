---
topic: "Detect a Stuck Task"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Detect a Stuck Task

How Do You Detect a Stuck Task?
a. Task Monitor GUI
Go to Task Monitor in the FortiManager GUI.
You’ll see tasks that are “pending,” “running,” or “completed.”
If you see tasks stuck at "pending" or "running" for a long time (and progress is 0% or does not change), it’s likely stuck.
b. CLI Command
Run this command:
```
diagnose dvm proc list
```
  This shows the list of processes and associated tasks.
  Example output from your reference:
Task 81 (pending) 1 lines, 0% done
ADOM:   My_ADOM (159)
User:   admin
Title:  retrievdevconftitle
Source: device_manager (0)
Started: Mon October 02 14:45:12 2023
Here, Task 81 is stuck at 0% done and is "pending"—meaning it's likely blocking the queue.
3. What Happens If a Task is Stuck?
Pending or stuck tasks block other new tasks from starting.
You cannot install new policy packages, make config changes, or perform other management tasks until the stuck job is cleared.
It may also cause the GUI to lag or freeze if multiple stuck jobs pile up.
4. How to Clear a Stuck Task
a. Try the GUI First
In Task Monitor, try to cancel or delete the stuck/pending task
<!-- img-text:1 -->
GUI screenshot (FortiManager FMG-A): System Settings > Task Monitor
- Toolbar: Group Error Devices, Delete, View Details, Show Status
- Task 114 selected (checkbox)

| ID | Source | Description | User | Status | Time U... | ADOM |
|---|---|---|---|---|---|---|
| 114 | Package Assignment | Package Assignment | admin | Success: 1 | 2s | Global Database |
| 112 | Package Assignment | Package Assignment | admin | Success: 5 | 36s | Global Database |
| 109 | Device Manager | get hitcount for policy package default | admin | Success: 1 | 2s | root |
| 108 | Device Manager | get hitcount for policy package default | admin | Success: 1 | 2s | root |
| 107 | Policy Consistency Check | Policy Check | admin | Success: 1 | <1s | root |
| 106 | Install Package | Install package to device from commit | admin | Success: 1 | 34s | root |
| 105 | Install Preview | Install Preview | admin | Success: 1 | 10s | root |
| 104 | Install Package | Copy Package 'default' | admin | Success: 2 | 5s | root |
| 103 | Install Package | Install package to device from commit | admin | Success: 1 | 38s | root |
| 102 | Install Package | Copy Package 'FortiWiFi-40F' | admin | Success: 2 | 4s | root |
| 100 | Install Preview | Install Preview | admin | Success: 1 | 11s | root |
| 99 | Install Package | Copy Package 'FortiWiFi-40F' | admin | Success: 2 | 4s | root |
| 98 | Install Package | Install package to device from commit | admin | Success: 1 | 30s | root |
| 97 | Install Package | Copy Package 'FORTI40' | admin | Success: 2 | 2s | root |
| 96 | Import Wizard | Import Device Objs/Policy | admin | Success: 1 | 3s | root |
| 95 | Import Wizard | Import Device Objs/Policy | admin | Success: 1 | 3s | root |
<!-- /img-text:1 -->
There are two helpful CLI commands:
b. If GUI Fails, Use CLI
```
diagnose dvm task repair
diagnose dvm task reset
```

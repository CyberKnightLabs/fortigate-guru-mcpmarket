---
topic: "replace a manged device"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# replace a manged device

Why Serial Number Matters
FortiManager uses the FortiGate serial number as a unique identifier.
When a device connects (management request), FortiManager checks the serial number.
If you swap the hardware, the serial number changes.
Replacing a Standalone Device – Step by Step
1. Take Note of the Original Device Name
Before doing anything, get the exact device name used in FortiManager.
Command:
```
diagnose dvm device list
```
<!-- img-text:1 -->
```
FMG-A # diagnose dvm device list
--- There are currently 3 devices/vdoms managed ---
--- There are currently 3 devices/vdoms count for license ---

TYPE            OID    SN                HA      IP              NAME           ADOM   IPS               FIRMWARE        HW_GenX
fmgfaz-managed  194    FGT60ETK00000001 -       10.90.10.12     FortiGate-60E  root   7.0 MR4 (2731)  N/A
                |- STATUS: dev-db: not modified; conf: in sync; cond: OK; dm: installed; conn: up
                |- vdom:[3]root flags:0 adom:root pkg:[modified]default
fmgfaz-managed  231    FWF40FTK00000002 -       10.90.10.13     FortiWiFi-40F  root   7.0 MR4 (2731)  N/A
                |- STATUS: dev-db: not modified; conf: in sync; cond: OK; dm: installed; conn: up
                |- vdom:[3]root flags:0 adom:root pkg:[modified]FortiWiFi-40F wtp:[installed]
fmgfaz-model    219    FGVMEVUIMKQQQIA6 -       10.71.10.76     VM64           root   7.0 MR6 (3500)  N/A
                |- STATUS: dev-db: unknown; conf: unknown; cond: unknown; dm: unknown; conn: unknown
                |- vdom:[3]root flags:0 adom:root pkg:[never-installed]

--- There are currently 0 FortiAP managed ---


--- There are currently 0 FortiSwitch managed ---


--- There are currently 0 FortiExtender managed ---


--- End device list ---


FMG-A #
```
<!-- /img-text:1 -->
2. Update the Serial Number in FortiManager
You must manually tell FortiManager about the new serial number.
Use the following command on FortiManager CLI:
```
execute device replace sn <devname> <serial_number>
```
<devname> is the name of the old FortiGate in FortiManager.
<serial_number> is the new FortiGate’s serial.
Important:
The new FortiGate should NOT try to connect to FortiManager before you do this!
If it does, it will appear as an "unregistered" device, which you must delete before retrying the command.
3. Verify the Serial Number Update
Check that the serial number is now correct in FortiManager:
```
diagnose dvm device list
```
you should see the updated serial number next to the original device name.
4. Send a Registration Request from the Replacement FortiGate
Now you can let the new FortiGate connect to FortiManager, initiating the management tunnel (FGFM).
The device should be recognized and managed as before, just with a new serial.
5. (If Needed) Reclaim the Management Tunnel
If, after changing the serial, the tunnel is down, you may need to reclaim it:
```
execute fgfm reclaim-dev-tunnel <optional device name>
```
This will force FortiManager to take ownership of the management tunnel for the device.
Cluster Members – Easier!
If the FortiGate is a cluster member (HA), FortiManager learns the new serial number automatically via the tunnel. No need to run the replacement command.
Key Gotchas
Don’t let the replacement device register before updating the serial in FMG.
If you see an unregistered device, delete it before retrying.
Always verify the serial number in the device list.
Reclaim the tunnel if connectivity doesn’t work right away
<!-- img-text:2 -->
Summary Table:

| Step | Command/Action | Purpose |
|---|---|---|
| 1 | `diagnose dvm device list` | Note original device name and serial |
| 2 | `execute device replace sn <devname> <serial_number>` | Update FMG with new serial |
| 3 | `diagnose dvm device list` | Confirm update succeeded |
| 4 | Register new FortiGate | Create FGFM tunnel |
| 5 | `execute fgfm reclaim-dev-tunnel <devname>` | Reclaim tunnel if needed |
<!-- /img-text:2 -->

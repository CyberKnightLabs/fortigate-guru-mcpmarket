---
topic: "import failed"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# import failed

What is a "Failed Import"?
When you import a configuration from a FortiGate to FortiManager (for example, after adding a new device), FortiManager tries to map all policies and objects from the FortiGate into its own ADOM database.
If something doesn’t match or is inconsistent, the import can fail for some objects or policies.
Why Does Import Fail? (Deep Dive)
Typical reasons for failed import:
Object/interface mismatch:
The address object in the ADOM database doesn’t match the binding/interface in the FortiGate device.
Duplicate or missing objects:
If an address, service, or interface exists in one place but not the other.
Policy referencing an object that fails import:
If a firewall policy references an object that couldn't be imported, the policy import will also fail.
How to Troubleshoot a Failed Import
Step 1: Check the Import Report
After import, you get a summary:
How many objects/policies imported OK
How many failed
Click Download Import Report for detailed errors.
Step 2: Read the Error Details
Example from your screenshot:
Error 1:
"firewall address", FAIL, (name=Test_PC ... reason=interface((firewall address:Test_PC) any<-port6) binding fail)
Error 2:
"firewall policy", FAIL, ... reason=interface(interface binding contradiction. detail: (firewall address:Test_PC) any<-port6) binding fail"
Translation:
FortiManager tried to import an address object called Test_PC.
In the ADOM, Test_PC was bound to "any" interface.
On the FortiGate, Test_PC was specifically bound to port6.
When a policy referenced Test_PC on port6, the mapping failed—because the interface binding didn’t match.
Step 3: Visual Example
Top right of image:
Device (FortiGate) — address object Test_PC is bound to port6.
Bottom left of image:
ADOM database (FortiManager) — address object Test_PC is bound to any.
Result:
When importing a policy that uses Test_PC on port6, the interface binding in the ADOM ("any") doesn’t match the device ("port6") —> import fails.
How to Fix (Step-by-Step):
Check the object in both FortiGate and FortiManager (ADOM):
Make sure interface bindings match.
```
Edit the object in the ADOM to match the device:
```
For address objects, ensure "Interface" is set to port6 (not "any"), or vice versa, depending on your intended design.
Re-import or manually resolve the error:
You may need to delete the problematic object in the ADOM and let FortiManager create it fresh from the device import.
<!-- img-text:1 -->
| Problem | Where to Look | Fix |
|---|---|---|
| Import fails | Import Report details | Match interface/object bindings in ADOM & device |
| Policy fails import | Download Report | Check referenced objects, correct in ADOM or FGT |
<!-- /img-text:1 -->
Cheat Sheet

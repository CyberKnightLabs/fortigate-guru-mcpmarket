---
topic: "lldp config"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# lldp config

1. How to Enable LLDP on FortiGate (GUI and CLI)
(LLDP must be enabled first on the interface!)
✏️ GUI Steps:
Go to Network > Interfaces
```
Edit the Interface you want (e.g., port1, wan1, etc.)
```
Under the Advanced section:
Find the option:
Device Detection ➔ Enable
Then check:
LLDP Enable
Save.
✅ Now FortiGate will send and listen for LLDP packets on that interface.
✏️ CLI Steps:
```
config system interface
edit "port1"   # or the interface you want
    set lldp-reception enable
    set lldp-transmission enable
end
```
You can control:
Reception (listening for LLDP packets)
Transmission (sending LLDP info)
2. How to View LLDP Neighbors (GUI and CLI)
🖥️ In GUI:
✅ Path:
Go to Network > Neighbors
You will see a live table showing:
Local Interface (e.g., port1)
Neighbor Chassis ID (MAC)
Neighbor Port ID (switch port like Gi0/1)
System Name (hostname)
System Description (OS, model)
🔵 Important: If you don't see "Network > Neighbors" in the menu, enable "Device Detection" in Feature Visibility.
⌨️ In CLI:
✅ Command to show all LLDP neighbors:
```
diagnose lldp dump
diagnose lldprx neighbor summary
```

---
topic: "ha monitoring (cli | gui)"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ha monitoring (cli | gui)

📋 Monitoring HA & Sync Status (CLI)
✅ HA Status
```
get system ha status
```
Shows:
Cluster state
Primary reason
```
Config sync state (in-sync)
```
CPU/memory stats per unit
✅ Checksum Verification
```
diagnose sys ha checksum show             # Show local
diagnose sys ha checksum cluster          # Show all units
diagnose sys ha checksum recalculate      # Fix mismatches
```
🖥️ Monitoring in GUI
🔍 Enable Checksum Column
Go to: System > HA
Right-click header → Select Columns > Checksum
States:
🔴 Not Synchronized = Checksum mismatch
✅ Synchronized = Match with primary
🌐 Reserved vs In-band Management
Reserved (Out-of-band)
```
config system ha
    set ha-mgmt-status enable
    config ha-mgmt-interfaces
        edit 1
            set interface "port10"
            set gateway 192.168.100.254
        next
end
config system interface
    edit "port10"
        set ip 192.168.100.1 255.255.255.0
        set allowaccess ping https ssh snmp
    next
end
```
In-band (Shared traffic interface)
```
config system interface
    edit "port1"
        set management-ip 10.0.10.1 255.0.0.0
        set allowaccess ping https ssh snmp
    next
end
```

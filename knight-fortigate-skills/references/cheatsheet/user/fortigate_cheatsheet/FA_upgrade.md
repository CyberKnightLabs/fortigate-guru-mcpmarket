---
topic: "FA upgrade"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FA upgrade

Context: Firmware Upgrade in HA Clusters
When you have multiple FortiGates in an HA cluster (Active-Passive or Active-Active), upgrading firmware must be done carefully to ensure zero downtime. FortiOS handles this through an uninterruptible upgrade process (default mode).
🔁 Upgrade Modes (CLI Configuration)
```
config system ha
    set upgrade-mode simultaneous | uninterruptible | local-only | secondary-only
end
```
Modes Explained:
simultaneous: All devices upgrade at the same time (not ideal for critical uptime).
uninterruptible: Default. Carefully staggers upgrade to ensure no traffic loss.
local-only: Only upgrades the current unit.
secondary-only: Only upgrades secondary units.
🔄 Uninterruptible Upgrade Process (Default Mode)
👇 Step-by-Step Process:
1. Primary Sends Firmware Image to Secondaries
The primary FortiGate uploads and pushes the firmware image to all secondary devices.
CLI Output (Primary):
Send image to HA secondary.
Secondaries Begin Upgrade
After receiving the image, secondary units:
Validate the image
Begin the upgrade
Automatically reboot after upgrade
CLI Output (Secondary):
Check image OK.
Please wait for system to restart.
Firmware upgrade in progress....
The system is going down NOW !!
ormer Primary Upgrades
Once the new primary is up and stable, the former primary becomes a secondary.
It then upgrades its own firmware, reboots, and joins the cluster.
CLI Output (Former Primary):
Firmware upgrade in progress....
Done.

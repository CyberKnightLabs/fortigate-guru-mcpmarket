---
topic: "recovery"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# recovery

🎯 What is “Recovery Logic” in FortiManager?
Whenever FortiManager pushes config changes to a FortiGate, it’s like sending instructions over a remote connection. But what if something goes wrong—say, you break the network, or a change makes the FortiGate unreachable?
Recovery logic is a safety mechanism that helps avoid permanent lockout, and gives the system a way to “undo” changes automatically.
Step-by-Step: What Happens During a Push?
FortiManager sends configuration commands (mostly set commands, which add/change config) to FortiGate.
FortiGate applies these set commands.
FortiGate tests whether the FGFM tunnel (the management link) is still alive and can “talk back” to FortiManager.
🔁 If the connection to FortiManager is lost after the change…
FortiGate waits 15 minutes (default timer).
If connection isn’t restored, FortiGate automatically issues matching unset commands, which try to roll back the config that was just applied (like “undo” for each “set”).
Example
If FMG sent set admin-port 8080 and lost contact, FGT tries unset admin-port after 15 min.
💣 If the Connection Still Fails after “unset”... (Optional, but Strong Safety)
There’s an additional safety net: you can enable automatic reboot and restore.
If “unset” didn’t fix it (maybe the original change broke routing or an interface down), FortiGate can reboot itself and reload the last known-good config file.
To enable this feature (it’s OFF by default):
```
config system dm
    set rollback-allow-reboot enable
```
<!-- img-text:1 -->
Summary Cheatsheet

| Stage | Action | Timer | Default |
|---|---|---|---|
| FMG pushes config | FGT applies `set` commands | - | - |
| Connection lost? | FGT waits, then issues `unset` for each command | 15 minutes | Always enabled |
| Connection still lost? | FGT reboots, reloads config file (if enabled) | After unset | Disabled by default |
<!-- /img-text:1 -->
```
end
```

---
topic: "Session Preservation in SSL VPN"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Session Preservation in SSL VPN

Session Preservation in SSL VPN (Multi-WAN Scenario)
This feature is used to prevent SSL VPN session drops when using multiple WAN interfaces (multi-WAN setup).
🧠 What’s the Problem?
When a FortiGate has multiple WAN interfaces (like port1, port2), it may route return traffic through a different WAN than the one used by the SSL VPN session. This can break session continuity and result in VPN disconnections.
🛠️ Solution: Enable preserve-session-route
This setting forces FortiGate to use the same interface for returning traffic as was used for incoming SSL VPN sessions — maintaining route symmetry.
🔧 CLI Configuration Example:
```
config system interface
    edit port1
        set preserve-session-route enable
end
```
This ensures that:
If a session comes in on port1, the reply goes out on port1 (even if SD-WAN or route policy says otherwise).
SSL VPN users stay connected without unexpected drops.

---
topic: "fmg keepalive"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# fmg keepalive

🚦 What is FGFM and Why Do We Need Keepalives?
FGFM is the secure tunnel/protocol between FortiManager and managed FortiGate devices. Think of it as a persistent, encrypted "phone line" that allows centralized configuration, monitoring, and updates.
But just like a phone call, you need to know if the line goes dead! That’s where keepalive messages come in—they are like someone on the other side of the call saying “I’m still here!” every so often.
1️⃣ How Keepalives Work (Basic Analogy)
FortiGate sends a small “ping” (keepalive message) to FortiManager at a regular interval.
If FortiManager stops hearing these “pings” for a set amount of time, it assumes the tunnel is dead and tears it down (hangs up the call).
2️⃣ Keepalive Configuration
Configured on FortiManager (CLI):
```
config system dm
    set fgfm-sock-timeout 360        # Maximum allowed silence, in seconds
    set fgfm_keepalive_itvl 120      # How often FG sends keepalive
end
```
  fgfm-sock-timeout: How long FMG will wait for a keepalive before declaring the tunnel dead.
  fgfm_keepalive_itvl: How often FGT sends a keepalive message.
What Happens When Keepalives Are Missed?
If FMG does not receive a keepalive message within the fgfm-sock-timeout window, it assumes the FGT is gone (maybe rebooted, network loss, etc), so it cleans up the tunnel.
You’ll see logs like
FGFMs: Timeout[360] for sock. FGFMs(FGVM...10.0.1.254): Cleanup devid=307 tunnel_ip from DVM (ret=0)
ranslation:
“After 360 seconds of silence, I (FortiManager) am closing the tunnel for device 10.0.1.254.”
4️⃣ Who Sends Keepalives?
Only the FortiGate sends the keepalive messages, regardless of who initiated the tunnel.
Each keepalive contains:
A configuration checksum (to confirm config is in sync)
IPS (Intrusion Prevention System) version (so FMG can check content version compliance)
5️⃣ How Does FortiManager Use This?
FMG receives the keepalive and checks the checksum.
If the checksum changes, FMG knows FGT config has changed (maybe someone made a change locally).
If FMG doesn’t get keepalives, it
Sample Debug (on FGT):
```
diagnose debug application fgfmd 255
diagnose debug enable
```
Sample Debug (on FMG):
fgfm_keepalive_handler: old chksum: 56 06 ae ab ea 15 72
fgfm_keepalive_handler: new chksum: 56 06 ae ab ea 15 72
Why Is This Important?
Reliability: Ensures FMG always knows if FGT is truly reachable or not.
Sync: Lets FMG see if FGT config was changed out-of-band (direct CLI, not via FMG).
Troubleshooting: If you see FGFM tunnels dropping or devices going "offline," often it’s because keepalives are lost (network/firewall issues, bad intervals, etc).
<!-- img-text:1 -->
Summary Cheat Sheet

| Setting | Where | Purpose | Default |
|---|---|---|---|
| fgfm-sock-timeout | FMG | Max silence allowed before tunnel teardown | 360s |
| fgfm_keepalive_itvl | FMG | How often FGT sends keepalives | 120s |
| Who sends keepalive? | FGT | Always the FortiGate | - |
| What's in keepalive? | FGT → FMG | Config checksum, IPS version | - |
| What if keepalive missed? | FMG | Tears down tunnel, marks FGT "down" | - |
<!-- /img-text:1 -->

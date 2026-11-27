---
topic: "FMG_to_FGT_NAT"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FMG_to_FGT_NAT

🚦 Background: What’s the Problem With NAT?
NAT (Network Address Translation) hides real IPs behind a public (translated) IP.
For centralized management, FortiManager (FMG) and FortiGate (FGT) need to reliably reach each other using routable (NATed) addresses.
The “FGFM” (FortiGate-FortiManager) tunnel is the secure channel they use for management.
1️⃣ FortiManager Behind a NAT Device
Scenario:
FMG is in a private network, public IP is on a NAT device (e.g., firewall/router).
FGT is not behind NAT (or can reach the NATed public IP of FMG).
How It Works:
Only FortiManager initiates device discovery.
During discovery, the NATed (public) IP of FMG is not automatically set on the FGT.
Only FortiManager tries to reestablish the FGFM tunnel if the connection drops.
Best Practice:
On the FGT, you should manually configure the NATed (public) IP of FMG:
```
config system central-management
  set fmg <FMG_NATed_IP>
end
```
On FMG, you should also set your public management address (and optionally FQDN):
```
config system admin setting
  set mgmt-addr <FMG_NATed_IP>
  set mgmt-fqdn <FMG_FQDN>
end
```
Result:
FGT can announce itself to FMG using the NATed IP.
Both sides can try to reestablish the FGFM tunnel if it goes down.
If only FMG is behind NAT, communication is stable as long as you set the NATed IP on the FGT.
2️⃣ FortiGate Behind a NAT Device
Scenario:
FGT is behind a NAT device (branch site, ISP, etc.).
FMG is on a public or reachable IP.
How It Works:
FMG can discover the FGT using its NATed (public) IP.
FMG does not automatically try to reestablish the FGFM tunnel if it drops.
To force a reconnect: Use the “Refresh Device” action in FortiManager’s Device Manager for the affected device.
FGT always tries to reestablish the FGFM tunnel (since it knows about FMG).
Configuration:
On FGT:
```
config system central-management
  set fmg <FMG_IP>
end
```
The FGT tells FMG its (NATed) public IP during registration.
On FMG:
No special NAT config needed.
Result:
FGT can initiate and maintain the connection.
If the tunnel breaks, only FGT tries to reconnect unless FMG is “refreshed.”
3️⃣ Both Devices Behind a NAT Device
Scenario:
Both FMG and FGT are each behind their own NAT devices (common in complex, multi-site or cloud/hybrid setups).
How It Works:
Both devices must know the NATed (public) IP address of the other.
FMG can discover the FGT using the FGT’s NATed IP.
Clicking “Refresh” in the FMG GUI (Connection Summary widget) triggers a one-time connection attempt.
If you configure FMG’s NATed IP on FGT:
FGT can announce itself to FMG.
If the tunnel is torn down, only FGT will attempt to reestablish it.
Configuration:
On FGT:
```
config system central-management
  set fmg <FMG_NATed_IP>
end
```
On FMG:
```
config system admin setting
  set mgmt-addr <FMG_NATed_IP>
end
```
You may also need to configure port forwarding and firewall rules for FGFM (TCP/FGFM port 541).
Result:
Manual intervention is often needed for initial pairing (refresh, authorize, etc.).
Tunnel maintenance: Only FGT tries to reconnect if the tunnel goes down, unless manually “refreshed” from FMG.
<!-- img-text:1 -->
🔎 Key Differences, Table Style

| Scenario | Who Initiates? | How to Reestablish? | Key Setting |
|---|---|---|---|
| FMG behind NAT | FMG | Both can reconnect if NATed IP is set | `set fmg <FMG_NATed_IP>` on FGT |
| FGT behind NAT | FGT | Only FGT can reconnect | Just register FGT as usual |
| Both behind NAT | FGT | Only FGT can reconnect | Set both sides’ NATed IPs |
<!-- /img-text:1 -->

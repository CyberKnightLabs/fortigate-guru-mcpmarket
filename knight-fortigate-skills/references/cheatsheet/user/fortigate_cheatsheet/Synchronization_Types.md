---
topic: "Synchronization Types"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Synchronization Types

✅ Synchronization Types
Complete Sync
New device joins → checksum checked → full config pushed if needed
Incremental Sync
DHCP leases, IPsec SAs, FIB, session info, etc.
Periodic Check
If checksum mismatch for 5 cycles → full config resync
✅ Heartbeat Interface
Uses 169.254.0.X IPs assigned by serial number
.1 = highest S/N
.2 = second highest, etc.
Static IPs persist even if HA role changes
<!-- img-text:1 -->
Heartbeat & Monitored Interfaces

| Heartbeat Interface | Monitored Interface |
|---|---|
| Syncs config/state | Triggers failover on link down |
| Physical port only | Can be physical, LAG, etc. |
| Use separate VLAN/switch | Avoid monitoring heartbeat int |
| Use 2 for redundancy | Configure **after** HA formed |
<!-- /img-text:1 -->
✅ Heartbeat & Monitored Interfaces
✅ Session Synchronization
```
config system ha
  set session-pickup enable
  set session-pickup-connectionless enable
  set multicast-ttl 120
```
<!-- img-text:2 -->
VPN Sync

| VPN Type | Behavior |
|---|---|
| IPsec | IKE/IPsec SAs synced automatically |
| SSL VPN | Not synced; users must reconnect |
| IPsec sessions | Sync only if `session-pickup` enabled |
<!-- /img-text:2 -->
```
end
```

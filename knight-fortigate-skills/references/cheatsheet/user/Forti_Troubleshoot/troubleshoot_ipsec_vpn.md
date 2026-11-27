---
topic: "troubleshoot ipsec vpn"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# troubleshoot ipsec vpn

<!-- img-text:1 -->
```
# diagnose vpn tunnel ?
down            Shut down tunnel.
up              Activate tunnel.
list            List all tunnel.
dialup-list     List dialup tunnel. [Take 0-8 arg(s)]
bundle-list     List all bundles.
flush           Flush tunnel SAs. [Take 0-8 arg(s)]
delinbsa        Remove tunnel sa.
deloutbsa       Remove tunnel sa.
stat            Tunnel statistic info.
fec             FEC statistics.
```
<!-- /img-text:1 -->
FortiGate IPsec VPN – Troubleshooting Cheat Sheet
1️⃣ Tunnel Overview (Phase 2 focus)
Command
```
diagnose vpn tunnel list name <TunnelName>
```
What to read
name=ToBranch → Tunnel identifier
src / dst → Phase-2 selectors (proxy-IDs)
rxp / txp → Packet counters (0/0 = no traffic)
dpd → Dead Peer Detection status
status=ok → Phase 1 alive
replaywin=2048 → Anti-replay enabled
life / expire → SA lifetime
npu_flag / enc_npuid / dec_npuid
Values ≠ 0 → hardware offload (NPU)
All zero → CPU (no offload)
Key insight
Tunnel UP ≠ traffic flowing
Counters tell the truth, not GUI
2️⃣ Detailed Tunnel View (Phase 1 + Phase 2)
Command
```
get vpn ipsec tunnel details
```
Phase 1 (IKE)
local-gateway / remote-gateway
mode: ike-v1 or ike-v2
status: up → IKE SA established
dpd → keepalive behavior
Phase 2 (IPsec SA)
mode: tunnel
src / dst → Quick Mode selectors
mtu: 1280 → Tunnel MTU (important for fragmentation)
replay: enabled
inbound / outbound SAs
SPI, encryption, authentication
NPU acceleration
encryption(outbound) decryption(inbound) → offload active
3️⃣ IKE Phase 1 Gateway State
Command
```
diagnose vpn ike gateway list name <TunnelName>
```
Critical fields
created: 710s ago → when Phase 1 came up
direction
initiator → this FortiGate started IKE
responder → peer initiated
status: established
proposal → must match peer
lifetime/rekey
DPD sent/recv → troubleshooting liveness
peer-id → remote gateway identity
Reset Phase 1
```
diagnose vpn ike gateway clear <TunnelName>
```
4️⃣ Tunnel Statistics (Fast Health Check)
Overall status
```
get vpn ipsec stats tunnel
```
total / up
errors → must be 0 in healthy state
Per-tunnel summary
```
get vpn ipsec tunnel summary
```
rx(pkt,err) / tx(pkt,err)
Errors ≠ 0 → encryption, MTU, selector mismatch
Selector & status view
```
get ipsec tunnel list
```
STATUS=up
TIMEOUT=xxxx
PROXY-ID-SOURCE / DESTINATION
Must match peer exactly
5️⃣ Anti-Replay (Why it Matters)
replaywin=2048
Protects against packet replay attacks
If you see drops:
Check asymmetric routing
Check packet reordering (QoS, SD-WAN)
6️⃣ DPD (Dead Peer Detection)
on-demand
idle=20000ms
retry=3
Meaning
No traffic → probe sent
If peer unresponsive → tunnel torn down
7️⃣ Hardware Offload (Performance Check)
Look for:
```
NPU acceleration: encryption(outbound) decryption(inbound)
```
If missing
Unsupported cipher
Transport mode
IPsec over TCP
VDOM / interface limitations
```
Debug with:
diagnose vpn tunnel list | grep npu
```
<!-- img-text:2 -->
| Symptom | Likely Cause |
|---|---|
| Tunnel UP, no traffic | Selector mismatch |
| rx=0 tx>0 | Routing issue on peer |
| Errors increasing | MTU / fragmentation |
| No NPU offload | Unsupported proposal |
| Tunnel drops | DPD / lifetime mismatch |
| Anti-replay drops | Asymmetric routing |
<!-- /img-text:2 -->
8️⃣ Common Failure Patterns (Exam & Real Life)

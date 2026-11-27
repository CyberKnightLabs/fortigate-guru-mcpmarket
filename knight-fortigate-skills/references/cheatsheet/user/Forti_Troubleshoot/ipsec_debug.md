---
topic: "ipsec debug"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ipsec debug

1️⃣ Purpose (When to Use This)
Use IKE real-time debug when:
Phase 1 or Phase 2 does not come up
Tunnel flaps, rekeys fail, or DPD drops
NAT-T, proposal, or authentication mismatches are suspected
This debug shows live IKE negotiation, not historical logs.
2️⃣ Mandatory Prep (Do This First)
Always enable timestamps to correlate events:
```
diagnose debug console timestamp enable
```
Why:
Lets you measure timeouts, retries, DPD intervals
Critical for TAC and NSE7 answers
3️⃣ Start IKE Debug (Recommended Method)
```
diagnose debug application ike -1
diagnose debug enable
```
Why -1?
-1 = all bitmasks enabled
Safest and fastest during troubleshooting
Fortinet-recommended value
To stop:
```
diagnose debug disable
```
4️⃣ Bitmask Breakdown (What Each One Shows)
<!-- img-text:1 -->
| Bitmask | What You Learn | When to Focus |
|---|---|---|
| 1 | Major errors | Immediate failures |
| 2 | Configuration changes | Tunnel edits / reloads |
| 4 | Connection attempts | Tunnel initiation |
| 8 | Phase 1 & 2 negotiation | Proposal / selector issues |
| 16 | NAT-T messages | NAT traversal problems |
| 32 | DPD messages | Tunnel stability |
| 64 | Encryption/decryption keys | Advanced crypto debug |
| 128 | Encrypted payloads | Rare, very noisy |
<!-- /img-text:1 -->
5️⃣ What to Look for in the Output
Phase 1 (IKE SA)
Healthy signs:
```
IKE_SA established
authentication successful
proposal matched
```
Common failures:
```
no proposal chosen
authentication failed
peer not responding
```
Phase 2 (IPsec SA)
Healthy signs:
```
IPsec SA established
Quick Mode completed
```
Common failures:
```
no matching selector
proxy ID mismatch
TS_UNACCEPTABLE
```
NAT-T
Look for:
```
NAT detected
switching to port 4500
```
If missing:
NAT device may be blocking UDP 4500
DPD
Healthy:
```
DPD request sent
DPD response received
```
Bad:
Repeated retries
Tunnel teardown after idle

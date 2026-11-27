---
name: vpn-crypto-defaults
topic: Choosing IPsec phase 1 / phase 2 algorithms and DH groups
triggers: ipsec proposal, phase1, phase2, encryption, gcm, sha1, dh group, pfs, vpn crypto, forticlient proposal
models: [all]
fortios: [all]
status: partly-verified
added: 2026-11-26
source: user instruction in a 40F lab session; admin-guide 7.6.8 p2739-2748; cheat sheet FortiGate_IPsec_Remote_Access_2
---
## Rule
Prefer AEAD (AES-GCM) proposals first, AES-CBC with SHA-256 or stronger only as the fallback. Never MD5, SHA1, DES or 3DES
unless a legacy peer forces it AND the user approves. Use DH groups 20 or 21 (or 19), PFS on in phase 2.
Always keep at least one proposal and one DH group that the peer also supports.

## Why
The vendor says MD5/SHA1 (and DES/3DES) can be configured but are not recommended. Algorithms picked only from doc examples
(aes-sha256 in phase 1, no GCM) were weaker than needed for no reason.

## How to apply
1. Ask (with the VPN questions): is there a legacy peer or client that cannot do GCM or DH 20/21?
2. Default for IKEv2 dialup/FortiClient or a modern site-to-site peer:
   - Phase 1: `aes256gcm-prfsha384 aes128gcm-prfsha256 aes256-sha256`, `dhgrp 20 21`
   - Phase 2: `aes256gcm aes128gcm aes256-sha256`, `pfs enable`, `dhgrp 20 21`
   Note: in phase 1 a GCM proposal has a PRF suffix (`-prfsha256/384`); in phase 2 GCM has no suffix.
3. Vendor IKEv2 phase 1 default: `aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256`.
   [REF admin-guide 7.6.8 p2739]
4. Phase 1 fails only when NO proposal or NO DH group overlaps with the peer; keep the fallback proposal for that reason.
   [REF cheatsheet FortiGate_IPsec_Remote_Access_2]

## Fallback / when the rule does NOT apply
Legacy peer (old Cisco ASA/IOS, old FortiGate): allow the weakest proposal needed, say it out loud, and offer to restrict it by peer.
IKEv1 peers: separate proposal rules apply (see the vendor IKEv1 sections).

## Verify
Read back both proposals; after the first connection, `diagnose vpn ike gateway list` shows the negotiated `proposal`; no SHA1/MD5 in use.

## Sources and open questions
Open: whether every FortiClient version negotiates GCM (the fallback `aes256-sha256` covers it).

Note 2026-11-26 (field test, FortiWiFi-40F FortiOS 7.6.8, FortiClient on Windows, IKEv2 + PSK + EAP): with the GCM-first proposals the
client negotiated the FALLBACK, not GCM. `diagnose vpn ike gateway list` showed `proposal: aes256-sha256`; `diagnose vpn tunnel list`
showed `esp=aes key=32` with `ah=sha256` (AES-256-CBC + HMAC-SHA256). So keep the CBC+SHA256 fallback for FortiClient; removing it
would likely break the client. IKE debug of the same client showed what FortiClient OFFERS: `AES_CBC 128 + HMAC_SHA_96 + PRF_HMAC_SHA` and `AES_CBC 256 + HMAC_SHA2_256_128 +
PRF_HMAC_SHA2_256`, both with DH `ECP384` (group 20); no GCM, no SHA1-free 128 option. The gateway matched proposal 2 (`aes256-sha256`, DH 20).
So for FortiClient the useful settings are `aes256-sha256` and `dhgrp 20`; GCM-first only helps other peers.
Neither `diagnose vpn ike gateway list` nor `diagnose vpn tunnel list` prints the DH group (the debug does). Tunnel counters on offloaded (`npu`) tunnels can look one-sided;
use traffic logs to judge traffic.

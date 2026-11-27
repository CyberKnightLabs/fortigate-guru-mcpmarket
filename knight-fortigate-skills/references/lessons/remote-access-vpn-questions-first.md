---
name: remote-access-vpn-questions-first
topic: Questions Claude must ask before building a remote-access (client) VPN
triggers: remote access vpn, dialup, forticlient, ipsec client, vpn client, split tunnel, full tunnel, vpn policy, user based policy
models: [all]
fortios: [all]
status: partly-verified
added: 2026-11-26
source: user instruction after a 40F lab session; admin-guide 7.6.8 (FortiClient dialup, SIA template, user groups)
---
## Rule
Before drafting a remote-access VPN, ALWAYS ask these in the first message, each with a recommended default.
Do not assume the answers (in the lab session Claude assumed split tunnel and pool-based policy without asking).

1. **Tunnel mode: full tunnel or split (explicit) tunnel?**
   - Split: only listed networks go through the VPN, internet stays local on the client.
   - Full: all client traffic goes through the FortiGate (inspection, central control); needs a VPN to internet/WAN policy with NAT and DNS.
2. **Policy method?** Address-based (source = VPN pool/zone) or **user/group-based** (policy matches who logs in).
   ALWAYS offer to write the policies per user or group, with different access per group.
3. Standard follow-ups: client and version (FortiClient 7.4.4+ has no IKEv1, use IKEv2), authentication (PSK + EAP, certificate, SAML),
   any legacy peer/client that cannot do GCM or DH 20/21 (see `vpn-crypto-defaults`),
   listening interface, **which IP the clients connect to (local gateway, `local-gw`)**, client pool, which resources the client may
   reach, DNS, MFA, where secrets are entered (guardrails B).
   `local-gw` default is `0.0.0.0` = the interface primary IP [REF cli 7.6.8 vpn ipsec phase1-interface]. Ask it when the interface
   has several IPs, a VIP/loopback is used, or several dialup tunnels share one interface; otherwise propose pinning it to the
   interface IP so the Remote Gateway the client types is explicit.

4. **Client-side work the USER must do** (Local ID, separate profile per user, certificate, XML/EMS, DNS suffix, pre-shared key entry).
   If the design needs ANY setting on the client, say it in the FIRST lines of the design message as a bold block
   "What YOU must do on the client" with exact field names and values per user/profile, and get the user's OK before pushing config.
   Never leave it inside a table or a later step (field case 2026-11-26: per-country tunnels needed a Local ID per FortiClient profile;
   Claude mentioned it only in a table row and the user had to ask).
   Also say what happens if the client step is skipped.

## Why
The choice changes the phase 1 settings, the routes the client receives, which policies exist and what the user can reach.
Answering later means rework (for example adding an internet policy, or moving groups from phase 1 into policies).

## How to apply
- Split tunnel: phase 1 `set ipv4-split-include "<address object>"`; optional `ipv4-split-exclude`. [REF cli 7.6.8 vpn ipsec phase1-interface]
- Full tunnel: the vendor SIA example sets NO split-include and adds a policy from the VPN interface to the WAN with `nat enable`,
  plus a botnet/C&C deny policy and a policy with security profiles. [REF admin-guide 7.6.8 p2857-2866]
  Also decide DNS (`dns-mode`, DNS servers) and what internet path the FortiGate itself has (in a multi-VDOM lab: inter-VDOM link, see
  `inter-vdom-link-prefer-npu`).
- User/group-based policy: groups may be set in phase 1 (`authusrgrp`) OR in the firewall policy (`set groups`), never both.
  For per-group policies: `unset authusrgrp` in phase 1, keep EAP (IKEv2) or XAUTH (IKEv1) enabled, then add `set groups <group>` in each policy.
  Users and groups are per VDOM. [REF admin-guide 7.6.8 p2976-2977]
- Offer a small matrix to the user: group, allowed networks, allowed services, then write one policy per row.

## Fallback / when the rule does NOT apply
Site-to-site tunnels (the "tunneled Internet browsing" example is branch-to-HQ, not FortiClient). The user already named every answer.

## Verify
Client route table (full: default via tunnel; split: only the listed networks), policy hit counters and logs show the user name,
test one allowed and one blocked flow per group, DNS resolves as intended.

## Sources and open questions
Open: confirm on a device that an empty split-include gives a full tunnel for the FortiClient version in use (the vendor example shows it, no explicit statement found).

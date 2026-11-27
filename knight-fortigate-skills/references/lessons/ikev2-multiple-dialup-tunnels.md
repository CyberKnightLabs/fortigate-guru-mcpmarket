---
name: ikev2-multiple-dialup-tunnels
topic: Several IKEv2 dialup tunnels on one interface (per country, per group): how the tunnel is selected
triggers: several dialup tunnels, per country vpn, peer id, local id, network-id, remote-gw-country, tunnel selection, ikev2 dialup
models: [all]
fortios: [7.6]
status: field-tested
added: 2026-11-26
source: IKE debug in a 40F lab session (FortiOS 7.6.8, FortiClient); cheat sheet FortiGate_IPsec_Remote_Access_2 (tests 1 to 3)
---
## Rule
When more than one dialup phase 1 shares an interface, NO tunnel may accept "any" peer ID. Give every tunnel an explicit peer ID
(`peertype one`, `peerid <id>`) and tell the user exactly which Local ID each FortiClient profile must send.
(Preferred but FortiClient has no GUI field: `network-id` via EMS or XML.)

## Why
At SA_INIT the gateway has no identity yet and picks the FIRST dialup phase 1 on the interface. At IKE_AUTH it re-validates the
peer ID. If the first tunnel accepts any ID, the log says `received peer identifier FQDN 'ca'`, `re-validate gw ID`, `gw validation OK`
and the client stays on that tunnel: the per-country tunnel is never reached, EAP then fails for users that are not allowed there.
Field case 2026-11-26: tunnel `AI-RA` (any ID) was first; `cisco` with Local ID `ca` stayed on it and was denied.

## How to apply
1. Ask the question list in `remote-access-vpn-questions-first`, then list per tunnel: peer ID, country (`remote-gw-match geography`,
   `remote-gw-country`), pool, group in policy.
2. Same phase 1 proposals and DH groups on all tunnels (the first tunnel is chosen by proposals before the ID is known).
3. One policy set per tunnel (tunnel interface as srcintf); groups in policies, `authusrgrp` unset in phase 1.
4. Country check = public IP of the client, one country per tunnel, applied after the ID selects the tunnel.
5. Lab: private client IPs are country "Reserved". Use `config system geoip-override` (GLOBAL setting, custom code such as A0).

## Fallback / when the rule does NOT apply
A single dialup tunnel per interface. A box-wide country gate: local-in policy with geography objects (cannot separate users).

## Verify
IKE debug filtered to the client: after `received peer identifier FQDN '<id>'` the log must continue on the intended tunnel name
(or show the profile switch). Event log field `vpntunnel` shows the tunnel; `srccountry` shows the geo result.

## Sources and open questions
[REF cheatsheet FortiGate_IPsec_Remote_Access_2] tests 1 to 3: ID selects/corrects the tunnel at IKE_AUTH; geography check at re-validate.
Open: exact behaviour when two specific tunnels are ordered differently; to be confirmed after the restructure of the lab tunnels.

Note 2026-11-26: the proposed fix (explicit peer ID `all` on the first tunnel, other tunnels `ca`/`us`/`mx`) was applied but NEVER tested,
because the user cancelled the per-country test and the lab was rolled back. Status of the fix itself: unverified. The failure
(any-ID first tunnel swallows the client) is confirmed by IKE debug. Also: `cmdb_patch` cannot clear `peerid` back to empty
(`peertype any` makes it inert); if a clean value matters, clear it in the GUI/CLI (`unset peerid`).

---
topic: "Troubleshoot by packet flow (traffic does not pass, one-way traffic, wrong path)"
fortios: [7.6]
models: [all]
source: "references/packet-flow.md (FortiOS Parallel Path Processing 7.6.0 + user cheat sheets)"
verified: no
---
## Symptoms
Host A cannot reach B (or only one way, or through the wrong interface / tunnel / SD-WAN member), or a VIP,
an IPsec tunnel or an authenticated policy "does not work".

## Quick checks (read-only), in packet order
Stop at the first stage that fails; that stage is the answer. Stage numbers refer to `references/packet-flow.md` section 1.
0. Gate: `device_info`, VDOM, HA; `cmdb_get system/settings` (central-nat, inspection mode NGFW profile/policy).
1. Logs: `log_traffic_forward` filtered on src/dst IP -> is there a log, which `policyid`, `action`, `msg`?
   No log at all -> the packet stopped before the policy (stages 1-8) or never arrived.
   `policyid=0` / deny -> stage 10 (policy) or earlier (routing gave an unexpected dstintf).
   Accept but no reply -> later stages (UTM, SNAT, egress) or the return path.
2. Ingress (1-4): did the packet arrive? `packet_capture` on the ingress interface, filter `host A and host B`.
   Arrives but no log -> DoS policy, ACL, inbandwidth (`cmdb_list firewall/DoS-policy`, `firewall/acl`).
3. IPsec (5, 18): tunnel traffic? `diagnose vpn tunnel list`, `diagnose vpn ike gateway list`; selectors cover A and B
   (pre-NAT addresses).
4. DNAT (7): destination is a VIP? `firewall_vip_list`; there is a route to the mapped IP; policy destination matches
   the NAT mode (VIP object in policy NAT, mapped address in central NAT).
5. Routing / RPF / SD-WAN (8): `monitor_router_lookup` for B (after DNAT) and for A (return / RPF);
   `get router info routing-table all`; SD-WAN: `diagnose sys sdwan` health and service.
6. Policy (10): `firewall_policy_list` -> first policy that matches srcintf, dstintf (from step 5), src, dst, service,
   schedule, user; `diagnose firewall iprope list` if needed. Policy mode: also `firewall/security-policy`.
7. Session (11-12): `diagnose sys session list` (with a filter) or `monitor_firewall_session_list`: session exists?
   `dev=` / `gwy=` / flags / offload state; helper needed (FTP, SIP)?
8. Auth (13): policy has users/groups? `monitor_user_firewall`, `log_event_user`.
9. UTM (16): accepted but blocked or broken -> UTM logs (`log_ips_attack`, `log_webfilter`, `log_app_ctrl`, `log_virus`),
   SSL inspection profile, flow vs proxy.
10. SNAT and egress (17-20): `packet_capture` on the egress interface: translated source as expected? shaping
    ("Denied by quota check")?
11. Return path: capture the reply on both interfaces; asymmetric route -> "reverse path check fail, drop".

## Decision tree
- No traffic log, nothing in a capture on the ingress interface -> problem is outside the FortiGate (upstream routing, ARP, switch).
- Capture shows the packet in, no log -> DoS / ACL / inbandwidth / IP integrity / IPsec selector -> `debug_flow`.
- "reverse path check fail, drop" -> routing back to the source points to another interface -> fix routes (or SD-WAN).
- "Denied by forward policy check (policy 0)" -> no policy for these interfaces/addresses, or disclaimer/auth not accepted.
- "No matching IPsec selector, drop" -> phase 2 selectors do not include the addresses.
- "iprope_in_check() check failed, drop" -> traffic to the FortiGate itself: allowaccess, trusthosts, local-in policy.
- "Denied by quota check" -> traffic shaper.
- Policy matched and accept, reply missing -> SNAT, egress route, return route, or the server.
- Works for new sessions only after a route change -> session pinned to the old route (clear the session; SNAT sessions need `snat-route-change`).
- Debug flow shows only the first packets -> session offloaded to NP (expected, not a fault).
Messages: [REF cheatsheet Debug_Flow], [REF cheatsheet Debug_Flow_Hardware_Acceleration].

## Debug (only with filters; how to turn off afterwards)
- `debug_flow` with `saddr` + `daddr` (+ `dport`), 10-20 packets; the output names the stage (DNAT, route, policy id, SNAT, drop reason).
- `debug_ike` for one peer when stage 5 or 18 is the suspect.
- `packet_capture` on ingress, then egress interface (10 packets usually enough).
- Guardrails H: CPU check, ask the user to generate the traffic and wait for "ready", then clean up and confirm
  debug is off (`debug_reset`).

## Typical fixes (each goes through the change workflow)
Missing or wrong route, policy order or interfaces, VIP policy destination, phase 2 selectors, RPF/asymmetric routing,
SNAT/IP pool, session clear after a route change, shaper. Each fix: backup, diff, approval, push, verify.

## Not-yet-verified items
- Exact RPF position (cheat sheets differ; see `references/packet-flow.md` section 1).
- The book's packet-flow diagrams for profile/policy mode are images only; the transcribed diagram is in cheat sheet `packet_flow`.

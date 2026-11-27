---
topic: "Packet flow (order of operations): the base for troubleshooting and design"
fortios: [7.6]
models: [all]
source: "FortiOS Parallel Path Processing 7.6.0 (p6-p20) + user cheat sheets packet_flow, Life_of_a_Packet_ingress, Debug_Flow, Debug_Flow_Hardware_Acceleration, FortiGate_Return_Packet_Routing, Session_Based_Forwarding, snat_and_routing"
verified: no
---

# Packet flow: the order FortiGate processes a packet

Read this first for every troubleshooting and design task. A FortiGate decides in a fixed order; each stage
only sees what the earlier stages produced. Find the stage where the packet stops, then check only that stage.
Full text: `references/parallel-path-processing/7.6.0/` (search `--book parallel-path-processing`).
Diagrams in the book are images; the user's cheat sheet `packet_flow` has the same diagram transcribed.

## 1. First packet of a session (no NP offload, NGFW Profile mode)

| # | Stage | What happens | Source |
|---|---|---|---|
| 1 | Interface + TCP/IP stack | packet received | [REF parallel-path-processing 7.6.0 p6] |
| 1a | ACL / HPE (NP7 only, optional) | ACL drops at the physical port before the CPU; HPE protects the CPU from floods | [REF parallel-path-processing 7.6.0 p18, p20] |
| 2 | Inbandwidth check | rate above interface `inbandwidth` -> drop | [REF cheatsheet Life_of_a_Packet_ingress] |
| 3 | DoS policy | only if configured; tracks SYN/UDP/ICMP floods | [REF parallel-path-processing 7.6.0 p6] |
| 4 | IP header integrity | protocol header length check (TCP/UDP/ICMP/SCTP/GRE); bad -> drop | [REF parallel-path-processing 7.6.0 p6] |
| 5 | IPsec decryption | inbound ESP that matches a tunnel is decrypted here, after header checks | [REF parallel-path-processing 7.6.0 p6] |
| 6 | Admission control | quarantine list, FortiTelemetry, captive portal | [REF parallel-path-processing 7.6.0 p7], [REF cheatsheet packet_flow] |
| 7 | **Destination NAT (VIP)** | destination IP is translated **before routing**, so routing sees the real server IP | [REF parallel-path-processing 7.6.0 p7] |
| 8 | **Routing + RPF + SD-WAN** | finds the egress interface (this is how the policy gets its dstintf); local vs forwarded; SD-WAN rule choice | [REF parallel-path-processing 7.6.0 p7], [REF cheatsheet packet_flow] |
| 9 | Stateful inspection | SYN -> new session, needs policy lookup; non-SYN must match a session | [REF parallel-path-processing 7.6.0 p8] |
| 10 | **Policy lookup** | iprope table on srcintf, dstintf, src, dst (post-DNAT), service; allow -> session created and tagged with UTM profiles and offload | [REF parallel-path-processing 7.6.0 p8] |
| 11 | Session management | later packets match the session table, not the policy table; idle timeout removes it | [REF parallel-path-processing 7.6.0 p8] |
| 12 | Session helpers | FTP, SIP, TFTP, H323, PPTP, DNS-UDP, RTSP, ... open the expected child sessions | [REF parallel-path-processing 7.6.0 p8-p9] |
| 13 | User authentication | after policy lookup; user must authenticate, then be authorized by the policy | [REF parallel-path-processing 7.6.0 p9] |
| 14 | Device identification | only if device detection is on the source interface | [REF parallel-path-processing 7.6.0 p9] |
| 15 | Agentless (SSL) VPN, local-in | traffic to the FortiGate itself: admin access, routing protocols, FortiManager, SNMP, local-in policy | [REF parallel-path-processing 7.6.0 p9] |
| 16 | UTM/NGFW | flow engine (IPS process, single pass) or proxy (wad); SSL decryption here; CP9/CP10 accelerate | [REF parallel-path-processing 7.6.0 p9-p10, p12] |
| 17 | Kernel egress: forwarding + **SNAT** | route to the exit interface, then source NAT | [REF parallel-path-processing 7.6.0 p10] |
| 18 | IPsec encryption | outbound packets into a tunnel encrypted (CP9/CP10, NP) | [REF parallel-path-processing 7.6.0 p10] |
| 19 | Traffic shaping | shapers applied (drop message "Denied by quota check") | [REF parallel-path-processing 7.6.0 p10], [REF cheatsheet Debug_Flow] |
| 20 | Interface out | (WAN optimization, if used, is before this) | [REF cheatsheet packet_flow] |

Disagreement to report: the cheat sheet `Life_of_a_Packet_ingress` puts the RPF check before IP header integrity;
the cheat sheet `packet_flow` and the book put it with routing (stage 8). Both put it before the policy lookup, which is
what matters for troubleshooting. The cheat sheet wins when the exact position matters; say so.

## 2. Rules that follow from the order (use them in every answer)

- **DNAT before routing and policy.** Routing is done on the **mapped (internal) address**, so there must be a route
  to it; a wrong route to the real server shows up as a VIP "not working". [REF parallel-path-processing 7.6.0 p7]
  How the policy names the destination depends on the NAT mode: in **central NAT** mode the policy destination is
  the mapped address (an address object such as `Addr_172.16.200.44`) [REF admin-guide 7.6.8 p1900-p1901]; in
  **policy NAT** (non-central) mode the VIP object itself is assigned to the policy [REF admin-guide 7.6.8 p1900].
  Check `central-nat` in `system/settings` before judging a VIP policy.
- **Routing before policy.** The dstintf of the policy comes from the route lookup. Missing or wrong route -> the expected
  policy is never evaluated, often shows as `policy 0` or the wrong policy ID. [REF parallel-path-processing 7.6.0 p7]
- **SNAT at egress, after policy.** Policies and routes match the original source address; the translated address
  appears only on the egress side (look at the egress interface in a capture). [REF parallel-path-processing 7.6.0 p10]
- **IPsec decrypt early, encrypt late.** Inner traffic of a tunnel goes through DNAT, routing and policy like any other
  traffic, with the tunnel interface as srcintf. Outbound traffic must route to the tunnel interface. [REF parallel-path-processing 7.6.0 p6, p10]
- **Auth after policy lookup.** A policy with users/groups needs the user identified first; unauthenticated traffic
  does not pass that policy. [REF parallel-path-processing 7.6.0 p9]
- **Routing once per session.** The first packet is routed; the decision is stored in the session. Return traffic
  uses the session, not a new route lookup. Existing sessions do not follow route changes until they are cleared or
  expire (for SNAT sessions only with `snat-route-change enable`). [REF cheatsheet Session_Based_Forwarding], [REF cheatsheet FortiGate_Return_Packet_Routing], [REF cheatsheet snat_and_routing]
- **Asymmetric return path** -> "reverse path check fail, drop". [REF cheatsheet Debug_Flow]
- **DoS policy, ACL, HPE come before everything else**: they can drop traffic that never reaches a policy, so policy
  logs show nothing. [REF parallel-path-processing 7.6.0 p6, p18]

## 3. Mode and offload differences

| Situation | What changes | Source |
|---|---|---|
| NGFW **Profile** mode | kernel does stateful inspection and policy match, then hands to flow (IPS) or proxy (wad); policy is known before UTM | [REF parallel-path-processing 7.6.0 p9, p11] |
| Profile mode, **flow-based** | single pass: IPS, app control, local URL filter, botnet, flow DLP together; AV stream-scanned; no Video filter, inline CASB, WAF, SSH filter; sniffer/interface policy only here | [REF parallel-path-processing 7.6.0 p12] |
| NGFW **Policy** mode | kernel matches the **SSL inspection & authentication policy** (`config firewall policy`); the IPS engine then matches the **security policy** (`config firewall security-policy`) using app and URL category; can need several packets; traffic flows while an "allow" candidate remains | [REF parallel-path-processing 7.6.0 p14] |
| NP7 / NP7lite, **first packet** | always goes through the CPU path above and decides if the session can be offloaded (not with proxy UTM) | [REF parallel-path-processing 7.6.0 p16] |
| **NP-offloaded** session | later packets skip routing, UTM and kernel; forwarded by the NP; DoS, ACL accelerated by the NP | [REF parallel-path-processing 7.6.0 p17] |
| **NTurbo** | flow-based UTM sessions offloaded; UTM still on CPU with CP pattern matching; not with DoS policies, session helpers, most tunnels | [REF parallel-path-processing 7.6.0 p18-p20] |

Troubleshooting consequence: offloaded packets are not seen by the CPU, so `debug_flow` and `packet_capture` may show
only the first packets. The GUI says to disable NPU offload on the policy to see all packets
(`set auto-asic-offload disable`). [REF cheatsheet Debug_Flow] That is a policy change: it goes through the change
workflow (backup, approval, verify, and set it back afterwards) and raises CPU load.

## 4. Stage -> symptom -> how to check (MCP tools)

Order of checks is the packet's order: stop at the first stage that fails.

| Stage | Typical symptom / debug flow message | Check (read-only first) |
|---|---|---|
| Arrival on the interface | nothing in logs at all | `packet_capture` on the ingress interface (filter host + port) |
| ACL / DoS / inbandwidth | dropped before any policy, no traffic log | read `firewall/DoS-policy`, `firewall/acl` with `cmdb_list`; interface `inbandwidth` |
| IPsec decrypt | tunnel up but no inner traffic; "No matching IPsec selector, drop" | `diagnose vpn tunnel list`, `diagnose vpn ike gateway list`; `debug_ike` (one peer); phase 2 selectors |
| Admission control | user redirected / blocked before policy | quarantine, captive portal on the interface |
| DNAT (VIP) | traffic to the public IP never reaches the server | `firewall_vip_list`; `debug_flow` shows the DNAT line; route to the mapped IP |
| Routing / RPF / SD-WAN | "reverse path check fail, drop"; wrong egress; wrong SD-WAN member | `monitor_router_lookup`, `get router info routing-table all`, `diagnose sys sdwan` (service / health) |
| Policy lookup | "Denied by forward policy check (policy 0)"; wrong policy ID in traffic log | `log_traffic_forward` (policyid, action), `firewall_policy_list` (order, interfaces), `diagnose firewall iprope list`, `debug_flow` with iprope |
| Session | traffic passes then stops; new route ignored | `diagnose sys session list` (after a filter) / `monitor_firewall_session_list`; session flags, expiry |
| Session helper | FTP/SIP data channel fails, control works | helper list; cheat sheets `Session_Helper`, `session_helper_use_case` |
| User auth | users not matched, policy with groups not hit | `log_event_user`, `monitor_user_firewall`, `debug_application authd` / `fnbamd` / `fssod` |
| Local-in (to the FortiGate) | "iprope_in_check() check failed, drop": admin access, trusthosts, local-in policy | interface `allowaccess`, admin trusthosts, `log_traffic_local` |
| UTM / SSL inspection | allowed by policy but blocked/broken: certificate errors, slow, resets | UTM logs (`log_ips_attack`, `log_webfilter`, `log_app_ctrl`, `log_virus`), SSL profile; proxy issues on wad |
| Policy mode security policy | allowed by the SSL/auth policy but blocked by the security policy | `cmdb_list firewall/security-policy`, app/URL category match |
| SNAT | server sees the wrong source / no return | policy NAT or central SNAT, IP pool; `packet_capture` on the egress interface |
| IPsec encrypt / routing to tunnel | traffic leaves the wrong interface instead of the tunnel | route to the tunnel interface, phase 2 selectors |
| Shaping | "Denied by quota check"; slowness | shaping policy, per-IP shaper |
| Return traffic | one-way traffic, reply never arrives or arrives on another interface | `packet_capture` both sides; RPF / asymmetric route; session `dev=` and `gwy=` (cheat sheet `FortiGate_Return_Packet_Routing`) |

Debug and capture rules from guardrails H always apply (CPU check, filter, interactive, cleanup).

## 5. Design checklist in packet order

When designing or reviewing a config, walk the flow once and answer each line:
1. Ingress: which interfaces, DoS policy / ACL / HPE needed, inbandwidth.
2. IPsec: which traffic arrives in tunnels; selectors match the inner (pre-NAT) addresses.
3. DNAT: which VIPs; route to every mapped address; policy destination = VIP object (policy NAT) or mapped address (central NAT).
4. Routing: every flow has a route to the right egress (and back, to avoid RPF drops); SD-WAN rules and health checks.
5. Policy: interfaces from routing, source before SNAT, destination per the NAT mode (item 3); order (most specific first); Profile vs Policy mode.
6. Session: timeouts, helpers needed (FTP, SIP...), failover behaviour of existing sessions.
7. Auth: which policies need users; where identity comes from (FSSO, RADIUS, SAML, captive portal).
8. UTM: flow vs proxy per policy, SSL inspection, features not available in flow mode.
9. Egress: SNAT (policy NAT or central SNAT), IP pools, shaping, IPsec encryption.
10. Offload: which sessions stay on NP/NTurbo and which go to the CPU (proxy, helpers, DoS), and CPU impact.

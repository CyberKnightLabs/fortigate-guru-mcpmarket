# Workflow: troubleshoot

Three tools, in this order of cost: **logs** (no load) -> **read-only commands** -> **debug / packet capture**
(CPU load, interactive). Guardrails H apply to debug and capture.

1. Gate (device, model, version, VDOM, HA via `device_info`). No fixes until the cause is shown.
2. Define the symptom: who/what -> where (source, destination, port, user, tunnel), since when, what changed,
   one-way or both, intermittent or constant.
2a. **Classify the problem** with `references/troubleshoot-router.md` (traffic, management access, IPsec, SSL VPN,
   routing protocols, SD-WAN, HA, performance/conserve mode, interfaces/hardware, authentication, security profiles/SSL
   inspection, FortiGuard, Fabric/FortiManager/logging, DHCP/DNS/NTP, wireless/switch, stability/upgrade). Its entry
   says where the problem lives, what to read first, which debug tool and which cheat sheets. More than one class can
   apply; rank them.
2b. **Place it on the packet flow** whenever traffic is involved (also for VPN, auth, UTM and SD-WAN problems) (`references/packet-flow.md`, sections 1 and 4): list the stages the traffic
   passes, in order (ingress interface, DoS/ACL, IPsec decrypt, DNAT, routing/RPF/SD-WAN, policy, session, helpers,
   auth, UTM, SNAT, encrypt, shaping, egress, return path). Note offload: is the session on NP/NTurbo?
   For "A cannot reach B" style problems follow `references/playbooks/troubleshoot-by-packet-flow.md`.
2c. **MANDATORY: use `parallel-path-processing` (7.6.0, the only version in the skill).** For every troubleshooting task, read the pages of the
   suspected stage and the matching packet-flow chapter, then cite them as `[REF parallel-path-processing 7.6.0 pN]`:
   `python3 scripts/search_docs.py "<stage or symptom>" --book parallel-path-processing`. Pick the chapter by the session type:
   Profile mode without offload (ch. 04), flow-based inspection (ch. 05), Policy mode (ch. 06), first packet of an NP session (ch. 07),
   NP-offloaded session (ch. 08). Say which one applies and why (check the session flags and `npu info` / offload lines from
   `diagnose sys session list`). Offloaded packets are not seen by `debug_flow` or CLI sniffer: if the session is offloaded, say so before
   concluding from a debug or capture that "nothing arrived".
3. Form 2-4 ranked hypotheses (free reasoning), each tied to one stage. Check stages in packet order and stop at the
   first one that fails. For each, state the evidence that would confirm or kill it.
   Sources for commands and their meaning: user cheat sheets first (`--book cheatsheet`, e.g. Debug_Flow, ipsec debug,
   Session Flags), then `troubleshooting-cheatsheet`, Admin Guide troubleshooting sections and the CLI Reference
   `diagnose` files for the device's version. Log fields and IDs: `log-reference`. Known bugs: `release-notes` known issues.
4. **Logs first**: MCP log tools (`log_traffic_forward`, `log_traffic_local`, `log_event_vpn`, `log_event_system`,
   `log_event_user`, `log_ips_attack`, `log_webfilter`, `log_dns`, `log_app_ctrl`, `log_virus`, `log_get` with filters,
   `log_search`). Filter by source/destination IP, policy ID or time. Explain each relevant line (action, policyid, msg).
5. **Read-only state**: `diag_command` (routing table, `diagnose sys session list | grep`, `diagnose vpn tunnel list`,
   `diagnose vpn ike gateway list`, HA status, `execute ping`/`traceroute`), plus REST monitor tools
   (`monitor_router_lookup`, `monitor_firewall_session_list`, `monitor_vpn_ipsec`, ...).
6. **Debug or packet capture** only if 4-5 did not explain it. Pick the narrowest one:
   - Policy / NAT / routing decision, drop reason -> `debug_flow` (filter on the exact host and port).
   - IPsec negotiation -> `debug_ike` (one peer or tunnel).
   - BGP neighbor / prefixes -> `debug_bgp` (one neighbor); OSPF adjacency / routes -> `debug_ospf` (named categories);
     HA sync / election -> `debug_ha` (`hatalk` or `hasync`).
   - Authentication / FSSO / FortiGuard / Fabric / FortiManager / DNS proxy / proxy -> `debug_application` for that daemon.
   - Does the packet arrive / leave, on which interface, is there a reply -> `packet_capture` (filter, 10 packets usually enough).
   Run the interactive procedure from guardrails H: CPU check, tell the user what traffic to generate, wait for "ready",
   call the tool, interpret, repeat with an adjusted filter if needed.
7. Clean up: debug off (`debug_disabled_after` true, or run `debug_reset`), capture stopped, any capture file deleted. Report it.
8. Conclude: the failing stage (with the `[REF parallel-path-processing 7.6.0 pN]` page that describes it), the session type
   (offloaded or not), root cause, confidence, the evidence lines that prove it. If inconclusive, say what to collect next.
9. Propose the fix as a change (`workflow-config.md`: backup, approval, verify). Do not apply without confirmation.
10. **Auto-capture lessons** (SKILL.md 2d): the root cause, the evidence that proved it and any command that did or did not work go into a lesson
    or a dated note, and the final answer names the file.

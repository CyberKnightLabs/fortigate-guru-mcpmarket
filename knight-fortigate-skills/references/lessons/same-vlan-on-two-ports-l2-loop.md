---
name: same-vlan-on-two-ports-l2-loop
topic: Two firewall ports trunked to switches that share an L2 domain
triggers: two ports, lan1 lan2, two switches, trunk, vlan on both ports, duplicate ip, loop, lacp, redundant interface
models: [all]
fortios: [all]
status: field-tested
added: 2026-11-26
source: design decision in a 40F lab session (two 3750X switches, VLAN 80-82)
---
## Rule
Before adding the same VLAN to two firewall ports, find out whether the two upstream switches are in the same L2 domain.
If yes, do NOT put one VLAN on both ports: terminate each VLAN on exactly one port (split VLANs per port), or use a proper
redundancy method.

## Why
The same VLAN/subnet on two FW ports that reach one L2 domain means a loop and duplicate gateway IP/ARP confusion.

## How to apply
1. LLDP on the FW (`monitor/network/lldp/neighbors`) shows which port goes to which switch/port. Read the switch side
   (trunk allowed VLANs, SVIs, `show vlan`, CDP/LLDP neighbors) with the Cisco MCP (read-only).
2. Check whether the switches meet through another switch/trunk carrying those VLANs.
3. Options in order: split VLANs per port (simple, lab); redundant interface (members must be unused); LACP aggregate
   only if the two switches are a stack/MLAG pair (separate standalone switches cannot do LACP together).

## Fallback / when the rule does NOT apply
Switches proven to be isolated from each other for those VLANs.

## Verify
Read back the interfaces; ARP table shows the hosts on the intended interface only; no duplicate-IP or flapping MAC logs on the switches.

## Sources and open questions
Own reasoning plus live device evidence in the session; no vendor page cited. status stays field-tested for the lab case.

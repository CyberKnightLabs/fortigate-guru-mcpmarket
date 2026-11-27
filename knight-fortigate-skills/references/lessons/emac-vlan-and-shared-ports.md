---
name: emac-vlan-and-shared-ports
topic: Sharing physical ports between VDOMs without conflicts (VLAN subinterface first, EMAC VLAN when needed)
triggers: shared port, port used by another vdom, duplicate, same vlan two vdoms, emac, mac vlan, move interface to vdom
models: [all]
fortios: [all]
status: field-tested
added: 2026-11-26
source: user instruction in a 40F lab session; cheat sheet EMAC_VLAN_Examples_final; FortiGate_Policy_Routing_Final (VDOMs linked over EMAC VLAN on an NPU link)
---
## Rule
On a lab/shared device, never move a physical port into a new VDOM before checking who already uses it.
Keep the physical port where it is and put per-VDOM VLAN subinterfaces on it. If the SAME VLAN (or untagged traffic)
must exist in several VDOMs, use EMAC VLAN (distinct MAC per interface).

## Why
Moving a physical port breaks the VDOM that already has VLAN subinterfaces on it (40F lab: `lan2` already carried VLAN 28 in
`Lab-VDOM1`). EMAC VLAN gives each VDOM its own MAC on a shared parent, so there is no L2 identity clash.

## How to apply
1. Read-only: list all interfaces of all VDOMs (`vdom=*`); for each candidate parent port, list VLAN/EMAC children, their VLAN IDs and VDOMs.
2. Pick an unused VLAN ID; create 802.1Q subinterfaces in the new VDOM, parent stays in its current VDOM.
3. Use EMAC VLAN only when the same VLAN/untagged segment is needed in more than one VDOM.
   Rules from the cheat sheet: (parent, VLAN ID) must be unique across VLAN and EMAC interfaces, including across VDOMs;
   not in a transparent VDOM; do not use the parent for management or HA heartbeat; limits 512 EMAC per parent, 600 MACs.
4. EMAC VLAN does not open traffic between VDOMs: routes and policies are still needed.

## Fallback / when the rule does NOT apply
A port that no other VDOM uses and the user wants dedicated: moving it is fine (state it, check references first).

## Verify
Read back each subinterface (vdom, parent, VLAN ID, IP), check ARP/MAC on the right interface, test traffic.

## Sources and open questions
[REF cheatsheet EMAC_VLAN_Examples_final] (rules table, examples 1-3). Open: nothing.

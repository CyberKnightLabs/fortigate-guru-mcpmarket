---
name: inter-vdom-link-prefer-npu
topic: Choosing the inter-VDOM link type (NPU VDOM link first, ethernet vdom-link as fallback)
triggers: inter-vdom, vdom link, vdom-link, npu_vlink, npu0_vlink0, connect two vdoms, vdom to internet through root
models: [all]
fortios: [all]
status: partly-verified
added: 2026-11-26
source: user instruction in a 40F lab session; cheat sheets FortiGate_NPU_Hardware_Acceleration_1 (parts B 4-6) and EMAC_VLAN_Examples_final (example 3)
---
## Rule
When two VDOMs must talk, ALWAYS look for the hardware-accelerated NPU VDOM link first (`npuN_vlinkM`).
Use the software `vdom-link` (type ethernet) only as the fallback, and say why.

## Why
The software link carries inter-VDOM traffic on the CPU; the NPU link lets it be offloaded.
Mistake that created this lesson (2026-11-26, FortiWiFi-40F): a software `vdom-link AI-root` was built without first checking
the existing `npu0_vlink0/1` interfaces, and without searching the cheat sheets (SKILL.md section 2b level 1).

## How to apply
1. Read-only: list interfaces and find `npu*_vlink*`. Note the `vdom` of each end, and any VLAN subinterfaces already on them
   (other VDOMs may use them). Check `hardware-acceleration` / release notes / feature matrix for the model.
2. Both ends of one pair start in `root`. Move one end to the other VDOM first (set `vdom`), then set IP and role.
3. One pair = two VDOMs. The bare ends can carry an IP directly like any L3 interface (checked: the 40F shows them as
   `physical`, mode static; worked in the lab). A VLAN subinterface is NOT mandatory; it is needed to get MORE pairs, or when
   the bare ends are taken (or when you simply prefer the VLAN style used in your lab guides). Rule from the vendor book:
   the VLAN interfaces go on the two ends of the same NPU VDOM link, same VLAN ID, same subnet, one VLAN ID per VDOM pair.
   EMAC VLAN as the subinterface type: on NP6/NP6XLite (SOC4)/NP6Lite the vendor book says traffic between EMAC VLAN
   interfaces on NPU VDOM links is NOT offloaded; use plain 802.1Q VLANs there. The EMAC-on-NPU-link lab in the cheat sheet
   was on a 70G (NP7Lite), do not copy it to a SoC4 model without checking.
4. Policies and routes are still needed on both sides (no automatic permit). Use a small transit /30 that does not overlap
   existing subnets or the reserved FortiLink/switch-controller ranges (10.255.0.0/16).

## Fallback / when the rule does NOT apply
- The model has no `npu*_vlink*` interfaces, or the ends/VLAN IDs are already used by another VDOM and cannot be shared.
- The cheat sheet warns that on NP7Lite (70G/71G) the docs do not confirm real NP acceleration: for such models and for
  other SoC models (e.g. 40F, not verified) say "offload not confirmed" instead of promising it.
- Then use `config system vdom-link` with `type ethernet`; it creates `<name>0` and `<name>1` in root; move one end to
  the other VDOM. Tell the user it is CPU-switched.

## Verify
Ping across the link both ways, test traffic end to end, read back both interfaces. For acceleration: check the session
offload flag on a live session and `hardware-acceleration` for the exact command for this model (command not yet verified here).

Vendor method to prove it: `diagnose ip address list` (interface index of the vlink interfaces), then `diagnose sys session list`;
the session shows `dev=<idx>->...`, flag `npu` and `npu info: ... offload=8/8` (vendor example). The MCP `diag_command` allowlist
does NOT include `diagnose ip address list`: run it yourself in the CLI, or use `get system interface` plus the session `dev=` numbers.

## Sources and open questions
[REF hardware-acceleration 7.6.8 p248-250] (NP6/NP6XLite SOC4/NP6Lite chapter): both ends start in root, assign each end to the
VDOMs; VLANs add more links; NP6 does not offload EMAC VLAN on NPU VDOM links; confirm with the session `npu info` lines.
[REF cheatsheet FortiGate_Policy_Routing_Final] lab used `npu0_vlink50.1/.2` (EMAC VLAN 50) between Lab-VDOM1 and root on a 70G.
[REF cheatsheet FortiGate_NPU_Hardware_Acceleration_1] sections 4-6: one NPU VDOM link = two interfaces; VLANs add pairs;
"VDOM link does not support NPU acceleration/offloading".
Open: which command is the official proof of offload on this model.

Note 2026-11-26 (field test, FortiWiFi-40F, FortiOS 7.6.8): `npu0_vlink0` (root) / `npu0_vlink1` (VDOM AI) with plain IPs worked
(L3 ping, internet through root with NAT). `diagnose sys session list | grep "npu info"` in VDOM AI showed `offload=8/8` on live
sessions. Treat as "offload observed", not as a vendor guarantee for the vlink path. Note: the `grep` on the device CLI has no `-E`
(options: -i -n -v -f -c -A -B -C). Cut-over order that worked: new link up and pinged, root policy added, zone member added,
default route switched, then verify; only then remove the old link (deletion needs the user's confirmations).

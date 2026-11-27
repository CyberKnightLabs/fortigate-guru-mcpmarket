---
topic: "FortiGate-NPU-Hardware-Acceleration (1)"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate-NPU-Hardware-Acceleration (1)

Hardware Acceleration & the NPU
How FortiGate Offloads Traffic to Dedicated Chips
A field guide for network security engineers — built strictly from the FortiOS 8.0.1 documentation
SPU • CP • NP7 / NP7Lite • ISF • session offload • inter-VDOM links • fragmented-packet reassembly
ISF load balancing • TCP session setup • GRE ECMP • IPsec over VNE • ACLs • DoS offload • VEP • HA sync • diagnostics
How to read this document
This guide explains what the NPU is and what it actually does inside a FortiGate, aimed at an engineer who knows FortiGate but has never looked under the hood at hardware acceleration. Every factual claim is taken from Fortinet's own FortiOS 8.0.1 Hardware Acceleration documentation. Where a sentence is quoted directly from Fortinet it appears in a tinted box:
“Many FortiGate models also contain network processors (NPs) that offload processing of high volume network traffic.”
Everything else is plain-language clarification. All source pages are listed at the end.
Platform note: callouts marked “70G/71G” flag where your FortiGate-70G (SOC5 / NP7Lite / ISF) behaves differently from the big discrete-NP7 boxes most of these pages are written around.
PART A  —  Foundations: what the NPU is
1. Why dedicated chips exist
A firewall must look at every packet. If the main CPU had to inspect, route, encrypt and forward every packet of every flow, a busy FortiGate would exhaust its CPU long before its network capacity. Fortinet's answer is to put dedicated silicon beside the CPU and hand it the repetitive, high-volume work. Fortinet calls these chips Security Processing Units (SPUs).
The docs group acceleration chips into two families:
“specialized content processors (CPs) that accelerate a wide range of important security processes”
“network processors (NPs) that offload processing of high volume network traffic”
| Chip family | Accelerates | Think of it as |
|---|---|---|
| CP | Security processing — scanning, detection/pattern matching, encryption. | Security co-processor |
| NP (NPU) | Network traffic — forwarding high volumes of packets for established flows. | Traffic co-processor |
| SoC | System-on-chip combining CPU + NP + CP in one package (e.g. SOC5). | Everything on one die |
Not universal: “Only selected entry-level FortiGate models do not include a CP processor,” and NPs are on “Many FortiGate models” — not all.
2. What the NPU offloads
The NPU (network processor, “NP”) moves traffic fast. Its purpose, in Fortinet's words:
“network processors (NPs) that offload processing of high volume network traffic ... optimized to provide high levels of network throughput.”
Practically: once the FortiGate decides what to do with a flow (policy, route, allow/deny), the NPU takes over forwarding the rest of that flow's packets in hardware, so they never burden the CPU. This is “fast path” / session offload.
NP7 vs NP7Lite
The current-generation processor is the NP7. A smaller integrated variant, NP7Lite, is used on compact/desktop models as part of a system-on-chip. Same offload concepts; different scale and front-panel wiring. A recurring theme in this guide is that NP7Lite drops a few capabilities the full NP7 has.
70G/71G callout: your 70G has an NP7Lite inside the SOC5, not a discrete NP7.
3. The FortiGate 70G / 71G architecture (SOC5, NP7Lite, ISF)
“[The 70G and 71G] uses the SOC5 CPU, NP7Lite processor, and CP10 content processor.”
One chip — the SOC5 (also called SP5) — holds the CPU, NP7Lite and CP10. The part that ties front-panel ports to it is the Integrated Switch Fabric (ISF):
“connects all of the front panel network interfaces to the NP7Lite processor”
“allows sessions passing between any FortiGate front panel interface pair to be offloaded by the NP7Lite processor”
Key point for the 70G: traffic reaches the NP7Lite through the ISF (an internal switch), not through dedicated NP lanes. The switch fabric is the on-ramp to the NPU, and any pair of front-panel ports can have its sessions offloaded.
Hardware switches on the ISF
“[config system virtual-switch can] create a virtual hardware switch that can include any front panel interface connected to the SOC5.”
To join one, an interface's mode must be static, and it can't be used in any other configuration, such as a firewall policy.
70G/71G limitation
“The 70G and 71G do not support DoS policy hardware acceleration.”
DoS policies still run on the 70G — just on the CPU, not offloaded. See Part D.
PART B  —  Connecting VDOMs with acceleration
4. Inter-VDOM link acceleration (the NPU VDOM link)
When you split a FortiGate into VDOMs, traffic between two VDOMs needs an internal link. In software the CPU carries it; the NPU VDOM link is a hardware-accelerated internal link so inter-VDOM traffic can be offloaded.
On NP7, these appear as npuN_vlinkM (e.g. npu0_vlink0, npu0_vlink1). The count is tied to the processor:
“One NPU VDOM link and two NPU VDOM link interfaces are available for each NP7 processor.”
| Model | NP7 processors | NPU VDOM link interfaces |
|---|---|---|
| FortiGate-1800F | 1 | 2 (npu0_vlink0, npu0_vlink1) |
| FortiGate-4200F | 4 | 8 |
The two interfaces are the two ends of one internal cable. They start in the root VDOM; you move each end into the VDOM you want to connect:
```
config system interface
    edit npu0_vlink1
        set vdom New-VDOM
end
```
The result is “an accelerated inter-VDOM link between root and New-VDOM.” One link has two ends, so by itself it connects exactly two VDOMs.
70G/71G callout: these pages target discrete-NP7 models. The 70G is NP7Lite/ISF and its architecture page does not document npu_vlink as its inter-VDOM mechanism. The config may let you create pairs, but whether they are truly NP-accelerated on NP7Lite is not confirmed by the 70G docs — verify before relying on it.
5. Using VLANs to add more accelerated inter-VDOM links
You have ONE accelerated pair = two ends = two VDOMs. To connect more VDOM pairs over the same hardware, add 802.1Q VLAN subinterfaces on the vlink ends:
“add VLAN interfaces to the NPU VDOM link interfaces to create inter-VDOM links between more VDOMs”
A VLAN on vlink0 (in VDOM A) pairs with a VLAN on vlink1 (in VDOM B) to form one logical accelerated link. The matching rule, quoted exactly:
“[the VLAN interfaces] must be on the same subnet, and must have the same VLAN ID”
| Setting | Marketing side | Engineering side |
|---|---|---|
| Interface | npu0_vlink0 | npu0_vlink1 |
| VLAN ID | 100 | 100 (same) |
| VDOM | Marketing | Engineering |
| IP / mask | 172.20.120.12/24 | 172.20.120.22/24 (same subnet) |
Add another VDOM pair with a different VLAN ID and subnet on the same ends — each VLAN ID is its own two-ended link.
The matched-pair rule is the whole model: one VLAN ID (same subnet) = one link between exactly two ends. A single VLAN cannot fan out to three VDOMs.
6. Choosing an inter-VDOM link type
| Link type | Accelerated? | Connects | Use when |
|---|---|---|---|
| NPU VDOM link | Yes (NP) | 2 VDOMs | Fast path between exactly two VDOMs. |
| NPU VDOM link + VLAN | Yes (NP) | Many pairs | Several VDOM pairs over one vlink pair (one VLAN ID per pair). |
| VDOM link (software) | No | Any two | Acceleration not available/needed; max flexibility. |
The software link: “VDOM link does not support NPU acceleration/offloading,” but you can create “as many VDOM links as necessary to communicate between any two VDOMs.”
PART C  —  How NP7 handles traffic (offload internals)
7. Reassembling and offloading fragmented packets (DFR)
Fragmented packets normally can't be offloaded, because the NP needs the full header to make a forwarding decision. NP7 has a defrag/reassembly engine (DFR) to handle a common case:
“When enabled, NP7 processors use defrag/reassembly (DFR) to re-assemble fragmented packets. The NP7 can re-assemble and offload packets that have been fragmented into two packets (1 header and 1 packet fragment). Traffic that has been fragmented into more than two packets is handled by the CPU.”
So the NP7 handles the simple two-fragment case in hardware; anything more fragmented falls back to the CPU. How the engine works:
“The DFR uses a de-fragmentation table with 512 entries per NP7 processor ... every fragmented packet is entered into the table as de-frag context with Source IP, Destination IP, and context ID ... When the second fragment is received, it is matched with the corresponding fragment in the table. The reassembled packet is then sent to its destination by the NP7 processor.”
The context waits for its partner fragment under min_timeout / max_timeout timers. The critical NP7Lite caveat:
“NP7Lite processors do not support re-assembling defragmented packets, instead on NP7Lite platforms, packet reassembly is done by the CPU.”
70G/71G callout: because your 70G is NP7Lite, fragmented-packet reassembly is done by the CPU, not offloaded. Fragmented traffic is therefore more CPU-expensive on the 70G than on a discrete-NP7 box.
8. ISF load balancing
The problem, in plain terms
A large FortiGate has more than one NP7 chip — a FortiGate-4200F has four. Picture them as four identical workers, each able to forward traffic in hardware. When a packet arrives on a physical port, that port is wired into the ISF (the internal switch fabric), and the ISF must decide WHICH NP7 chip will handle that packet.
If the ISF always sent every packet from a port to the same chip, that one chip would be overloaded while the others sat idle — four chips, but only one doing any work. ISF load balancing is the rule the ISF uses to spread incoming traffic across the NP7 chips so they share the load. Fortinet's one line:
“distribute traffic received by a physical interface or a LAG to the NP7 processors”
Why it hashes instead of just alternating
It cannot simply send packet 1 to chip A and packet 2 to chip B, because all packets of a single flow (one TCP connection) must go to the SAME chip — that chip holds the offload state for the flow. If two packets of one flow landed on different chips, offload would break.
So the ISF splits traffic BETWEEN flows, not within a flow. It does this by hashing a field from each packet: run the address through a function that always gives the same result for the same input, and use that result to pick a chip. Same flow → same hash → same chip every time; different flows → usually different chips. That keeps each flow pinned to one chip while still spreading many flows across all chips. The sw-algorithm setting chooses which field to hash on:
```
config system interface
    edit <interface-name>
        set sw-algorithm {l2 | l3 | eh | default}
    end
```
| sw-algorithm | Hashes on | In plain words |
|---|---|---|
| l2 | Layer 2 (MAC) address | Spread flows by source/dest MAC |
| l3 | Layer 3 (IP) address | Spread flows by source/dest IP |
| eh | Enhanced hashing | More fields hashed → more even spread |
| default | Chosen at start-up | Leave it alone (the default) |
When you would change it
The default is fine for most traffic. You change it when your traffic makes the default hash lopsided — for example, if almost everything comes from one source IP (traffic NAT'd behind a single address, or one busy server), hashing on L3 sends a huge share to one chip, because that one IP always hashes to the same chip. Switching to enhanced hashing (eh) considers more fields and spreads it more evenly. It is a tuning knob for “my NP7 chips aren't sharing the load evenly.”
You set it per incoming interface (or per LAG; for a LAG the LAG's own setting wins over its member ports' settings). On a few high-end chassis it combines with NPU port mapping (config system npu-post), which is out of scope here.
70G/71G callout: this whole feature is about CHOOSING among multiple NP7 chips. Your 70G has exactly one NP7Lite — one worker, no choice to make — so sw-algorithm does nothing meaningful on it. ISF load balancing only matters on multi-NP7 boxes such as the 1800F or 4200F.
9. Changing NP7 TCP session setup
This tunes how NP7 hardware establishes TCP sessions during the handshake:
“push TCP sessions to the SYN state instead of SYN/ACK”
Normally NP7 advances the session at the SYN/ACK stage; enabling this advances it earlier, at SYN. Fortinet's stated reason is to “guarantee the right order when establishing [a] TCP connection.” It is off by default.
```
config system global
    set early-tcp-npu-session {disable | enable}
end
```
This is a niche tuning knob; leave it default unless a specific ordering problem calls for it (confirm with TAC).
10. ECMP hashing of NP7-offloaded GRE tunnels
GRE tunnels can be offloaded by NP7. When a GRE tunnel runs over a software loopback and you want its traffic spread across equal-cost paths, this setting controls whether ECMP hashing (multi-tunnel support) applies to the offloaded tunnel:
“enable or disable ECMP hashing (or multi-tunnel support) for offloaded GRE tunnels”
```
config system gre-tunnel
    edit <tunnel-name>
        set loopback-ecmp-offload {disable | enable}
    end
```
Hard constraint: you cannot change loopback-ecmp-offload after the GRE tunnel is created — set it when you build the tunnel. The documented example pairs a loopback (loopb1, 10.10.10.1/32) with a GRE tunnel using that loopback as its interface.
11. Offloading IPsec over a VNE interface
A VNE (Virtual Network Enabler) interface is used in certain overlay designs. Historically IPsec over a VNE ran only in software; NP7/NP7Lite now offload it:
“NP7 and NP7Lite (SOC5) processors support offloading IPsec sessions over a VNE interface.”
Before this, FortiOS “only supported IPsec over a VNE interface at the software level,” so those sessions were not offloaded. The feature also fixes a phase-2 re-key problem that caused traffic interruptions and BGP neighbor drops. The VNE interface is built with config system vne-interface (settings include interface, ipv4-address, br, update-url, mode fixed-ip), and a phase-1 interface then uses vne.<port> as its interface.
70G/71G callout: this one explicitly includes NP7Lite (SOC5), so it applies to your 70G — IPsec over a VNE interface can be offloaded on NP7Lite.
PART D  —  Protection offloads
12. NP7 hardware ACLs
A normal firewall policy is evaluated by the CPU. An NP7 ACL drops unwanted packets in hardware, at the interface, before the CPU is involved:
“Access Control Lists (ACLs) use NP7 or NP7Lite offloading to drop IPv4 or IPv6 packets at the physical network interface before the packets are analyzed by the CPU.”
“ACL checking is one of the first things that happens to the packet”
“no CPU resources are used in the processing of the ACL”
```
config firewall acl
    edit 0
        set status enable
        set interface <interface-name>
        set srcaddr <firewall-address>
        set dstaddr <firewall-address>
        set service <firewall-service>
    end
```
- Both source AND destination must match before traffic is denied (destination ALL blocks everything from a source).
- Pre-NAT matching — for a VIP, match the external address, not the internal one.
- Interface limits — ACLs only work on switch-fabric-driven interfaces. IPv6 uses config firewall acl6.
70G/71G callout: the 70G's front-panel ports are all ISF (switch-fabric-driven), so NP7 ACLs fit its architecture well — a cheap hardware drop tool, and NP7Lite is named in the definition.
13. DoS policy hardware acceleration
“DoS policy hardware acceleration offloads processing required for IPv4 and IPv6 DoS policies ... Sessions for these types of policies bypass the CPU and are sent directly to NP7 processors.”
```
config system settings
    set policy-offload-level {disable | dos-offload | full-offload}
end
```
| Level | What NP7 handles |
|---|---|
| dos-offload | Most TCP/UDP flood, scan, session anomalies (tcp_syn_flood, udp_flood). udp_scan / udp_src_session / udp_dst_session and ICMP anomalies go to CPU. IP session anomalies offloaded for TCP only. |
| full-offload | Also udp_scan / udp_src_session / udp_dst_session; IP session anomalies for TCP and UDP. SCTP and ICMP sweep/session anomalies stay on CPU. |
- npu-dos-meter-mode — global (default) splits each threshold across all NP7s; local gives each NP7 the full threshold (4×NP7 box: 400 → 100 each global vs 400 each = 1600 local).
- npu-dos-tpe-mode — enable (default) writes the DoS meter ID into the session table; “if set to disable, UDP_FLOOD and ICMP_FLOOD DoS protection will not apply to offloaded sessions.”
70G/71G callout: the 70G does NOT support DoS policy hardware acceleration. DoS policies still work — on the CPU. NP7Lite DoS offload is supported on 120G/121G and 200G/201G, not on 50G/51G, 70G/71G, 90G/91G.
PART E  —  Tuning & operations
14. VEP: bandwidth control for accelerated VDOM links
Accelerated inter-VDOM links can soak up NP7 bandwidth other traffic needs. The VEP (Virtual Egress Processor) caps that:
“keeping accelerated VDOM link interfaces from consuming excessive NP7 bandwidth”
It is a global per-NP7 mode, not a per-interface knob:
```
diagnose npu np7 vep-mode {100G-2 | 100G | 50G-4 | 50G-2 | 50G}
```
| VEP mode | Multi-session cap | Single-session cap |
|---|---|---|
| 100G-2 (default) | 200 Gbps | 100 Gbps |
| 100G | 100 Gbps | 100 Gbps |
| 50G-4 | 200 Gbps | 50 Gbps |
| 50G-2 | 100 Gbps | 50 Gbps |
| 50G | 50 Gbps | 50 Gbps |
Operational: “After using this command to select a VEP mode, you must manually restart the FortiGate for the new VEP mode to take affect.” It applies to every NP7. In HA, change before forming the cluster, or pull/change/rejoin secondaries — the restart disrupts the cluster.
15. Distributing HA session-sync packets to multiple CPUs
In an HA cluster, session synchronization packets keep the standby unit's session table current. On NP7 boxes under heavy sync load, pinning that to one CPU is a bottleneck. This spreads it:
“synchronize HA session sync packets to multiple CPUs”
```
config system ha
    set sync-packet-balance {disable | enable}
end
```
Fortinet notes enabling it can help when the HA config uses session-sync-dev, or when HA / AUX interfaces carry the session-sync traffic, and the box handles a large volume of sync packets.
PART F  —  Verifying & diagnosing
16. Confirming that traffic is accelerated
To prove a flow is really on the NPU, read the live session and look for the NPU markers.
```
diagnose ip address list   # map interface indexes (index= / devname=)
diagnose sys session list  # find the session, read its flags
```
| Field | Example | Meaning |
|---|---|---|
| state= | state=may_dirty npu | The npu keyword = handled by the NPU. |
| npu info: flag= | flag=0x81/0x81 | NPU offload flags (per direction). |
| offload= | offload=9/9 | Offload state per direction; matching non-zero + npu state = offloaded. |
| dev= | dev=55->5/5->55 | Interface indexes per direction — correlate with the index list to confirm the path. |
The single most important marker is the word npu in the state= line. Present = offloaded; absent = the flow is on the CPU and something blocked offload.
Fortinet shows the markers but does not define every bit of flag= / offload=. The presence of npu in state= plus a matching dev= path is the practical “yes, accelerated” signal — exactly how the doc's own example reads it.
17. NP7 diagnose commands (reference)
The docs group the NP7 diagnostic tooling under these commands. Exact output fields are documented on each sub-page; the purpose of each:
| Command / tool | Purpose |
|---|---|
| diagnose npu np7 | Display NP7 processor information. |
| diagnose npu np7 pmon | NP7 performance monitoring (performance counters). |
| diagnose sys session list | Session details, incl. the no_ofld_reason field — why a session was NOT offloaded. |
| NP7 packet sniffer | Capture traffic on the NP7 data path. |
| Tracing packet flow (NP7) | Trace how packets move through NP7 processing. |
| IPsec NP7 debug tool | Debug NP7-offloaded IPsec VPN tunnels. |
The no_ofld_reason field in diagnose sys session list is the one to remember for troubleshooting: when a flow is NOT on the NPU, it tells you why (e.g. an inspection feature that prevents offload).
PART G  —  Summary & sources
18. One-page summary
- SPU = Fortinet's umbrella for acceleration chips: CP (security) and NP / NPU (high-volume traffic).
- NPU offloads established flows (fast path), freeing the CPU from per-packet forwarding.
- NP7 = discrete; NP7Lite = integrated in a SoC (SOC5). NP7Lite drops some features (fragment reassembly, DoS offload).
- 70G/71G = SOC5 + NP7Lite + CP10; the ISF connects all front-panel ports to the NP7Lite and any pair's sessions can offload.
- Inter-VDOM: one NPU VDOM link = 1 pair = 2 interfaces = 2 VDOMs per NP7; add VLANs (same VLAN ID + subnet per link) for more pairs.
- DFR reassembles 2-fragment packets in hardware (512-entry table/NP7); more fragments → CPU; NP7Lite does reassembly on CPU.
- ISF load balancing (sw-algorithm) spreads interface/LAG traffic across NP7s on multi-NP7 boxes.
- NP7 ACLs drop in hardware before the CPU; DoS offload sends DoS sessions to NP7 (not on 70G/71G).
- GRE ECMP (loopback-ecmp-offload, set at tunnel creation); IPsec over VNE offload works on NP7 and NP7Lite.
- VEP (vep-mode) caps accelerated-vlink bandwidth (reboot needed); sync-packet-balance spreads HA session-sync across CPUs.
- Verify: npu in state= (diagnose sys session list) = offloaded; no_ofld_reason tells you why not.
Sources (FortiOS 8.0.1 Hardware Acceleration)
Every quoted sentence is from one of these Fortinet pages:
•  Hardware acceleration (overview — SPU, CP, NP)
•  FortiGate 70G and 71G fast path architecture (SOC5 / NP7Lite / ISF)
•  Configuring inter-VDOM link acceleration with NP7 processors
•  Using VLANs to add more accelerated inter-VDOM links
•  Reassembling and offloading fragmented packets (DFR)
•  Configuring ISF load balancing
•  Changing NP7 TCP session setup
•  Support for ECMP hashing of NP7-offloaded GRE tunnels
•  NP7 and NP7Lite (SOC5) support for offloading IPsec over a VNE interface
•  NP7 access control lists (ACLs)
•  DoS policy hardware acceleration
•  Bandwidth control for NPU-accelerated VDOM link interfaces (VEP)
•  Distributing HA session synchronization packets to multiple CPUs
•  Confirm that the traffic is accelerated
•  NP7 diagnose commands
•  Technical Tip: NPU VDOM link vs NPU VDOM link with VLAN vs VDOM link
One topic from the guide's NP7 menu — “Disabling offloading IPsec Diffie-Hellman key exchange” — is an advanced IPsec tuning knob. Its page body was not cleanly retrievable at write time, so it is intentionally omitted rather than paraphrased inaccurately. If you want it, open that page and I will add a verified section.

---
topic: "FortiGate_NPU_Technical_Guide"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate_NPU_Technical_Guide

FORTIGATE NPU
Network processors, fast path, and hardware acceleration
A practical technical guide for network security engineers and FortiGate administrators
Reference baseline: FortiOS 8.0.1 Hardware Acceleration documentation supplied by the reader, supplemented only with related Fortinet Documentation Library pages where the 8.0.1 page was not independently retrievable.
## How to use this guide
This guide is written for a reader who already understands FortiGate interfaces, routing, firewall policies, NAT, VPNs, and VDOMs, but wants a deeper model of what the Network Processor (NPU) does. Each chapter separates the documented mechanism from practical interpretation. The exact features available depend on the FortiGate model, the NPU generation and architecture, the FortiOS release, and the traffic path.
| Source discipline  The guide explains Fortinet documentation in plain language. It does not assume that every FortiGate contains NP7, that every session is offloaded, or that a feature documented for one NPU family applies identically to another. Check the architecture and release-specific pages for the exact appliance. |
|---|
## Contents
- 1. What an NPU is
- 2. CPU, NP, and CP: different jobs
- 3. The session lifecycle and fast path
- 4. What can and cannot be offloaded
- 5. NP generations and platform architecture
- 6. Proving that a session is accelerated
- 7. NP7 DoS policy hardware acceleration
- 8. NP7 access control lists (ACLs)
- 9. Inter-VDOM link acceleration
- 10. Scaling accelerated VDOM links with VLANs
- 11. Bandwidth control on NPU-accelerated VDOM links
- 12. Troubleshooting method
- 13. Common misconceptions
- 14. Field checklist
- 15. Official Fortinet references
## 1. What an NPU is
NPU means Network Processing Unit. In FortiGate hardware-acceleration documentation, network processors accelerate supported network traffic by handling packet-forwarding work that would otherwise consume the FortiGate’s main processing resources. Fortinet describes this as offloading communication sessions from the CPU to the NPU fast path.
The useful distinction is not “hardware is fast and software is slow.” The distinction is that the CPU establishes and manages the session, while an eligible NPU can handle subsequent packets using the session information and actions supplied by the FortiGate. Some NPU families also accelerate additional work, such as IPsec encryption/decryption, anomaly checks, DoS protection, traffic shaping, or other platform-specific functions.
| Mental model  The CPU is the policy decision-maker for the ordinary session-setup path. The NPU is a specialized packet-processing engine that can apply the already-established forwarding and policy actions to later packets when the session qualifies. |
|---|
Why this matters operationally: a FortiGate can show substantial traffic throughput without the CPU doing an equivalent amount of per-packet forwarding work. Conversely, if traffic cannot be offloaded, the CPU may remain responsible for processing the session, and the observed throughput or CPU load can differ.
## 2. CPU, NP, and CP: different jobs
| Component | Documented role in the acceleration model | How to think about it |
|---|---|---|
| Main CPU / main processing resources | Receives the first packet of a new session, evaluates policy, determines whether the session is eligible for fast path, and sends session information to the NPU when eligible. | Control and general-purpose processing, including session setup and work that cannot use the fast path. |
| Network Processor (NP) | Matches packets against session keys / security-association information and fast-paths eligible traffic. NPU families may also handle other specified network functions. | Specialized packet engine for supported traffic paths. |
| Content Processor (CP) | A separate Fortinet hardware-acceleration family documented for content/security-processing capabilities. The exact role and supported inspection tasks vary by CP generation and platform. | Do not treat CP and NP as interchangeable: they are different processor families with different responsibilities. |
This guide focuses on NPU / NP behavior. It does not claim that every inspection feature is executed by an NP. In particular, Fortinet’s documentation explicitly says that application-layer content modification is not supported by the NP fast path in the listed cases; such sessions may remain on the main processing resources or use other documented acceleration mechanisms depending on policy and release.
## 3. The session lifecycle and fast path
Fortinet documents the general flow for NP hardware acceleration as follows:
- A packet initiates a new session and reaches the FortiGate’s main processing resources (CPU).
- The FortiGate evaluates the session against the applicable firewall policy and the fast-path eligibility requirements for the NPU family.
- If the session is eligible, the FortiGate sends the session key, or IPsec security-association (SA) key where applicable, together with the configured processing action to the appropriate network processor.
- The NP checks subsequent packets arriving on its attached ports against the session keys / SAs it has received. Matching packets can be forwarded through the fast path without every packet being sent through the CPU.
A session being allowed by a firewall policy does not, by itself, mean it is accelerated. Policy acceptance and hardware offload are separate questions: the policy determines whether traffic is allowed and what actions apply; fast-path requirements determine whether the NP can execute the relevant packet path.
| Example  A workstation opens a TCP connection through the FortiGate. The initial packet is handled by the main processing resources so the session can be created and checked against policy. If the resulting session is fast-path eligible, the FortiGate installs the session information on the NP. Later packets can then be handled by the NP. If the session requires processing that the NP fast path does not support, packets continue to use the main processing resources for the relevant path. |
|---|
Fortinet notes that performance depends on the proportion of traffic that is offloadable and on the type of network processing required. For optimal traffic types, throughput can reach wire speed; this is not a universal guarantee for every policy or packet type.
## 4. What can and cannot be offloaded
Eligibility is processor- and feature-specific. Always use the session fast-path requirements for the NPU in the actual appliance. For NP7, the Fortinet documentation lists support for most IPv4 and IPv6 traffic and, where appropriate, traffic types including NAT44/NAT66/NAT64/NAT46, LAG, static redundant interfaces, TCP, UDP, ICMP, SCTP, GTP-U, RDP, IPsec VPN traffic terminating on the FortiGate, QoS, SYN proxying, DNS session helper, inter-VDOM link traffic, and loopback-interface traffic. Exact supported combinations and caveats are described in the release-specific protocol and tunnel tables.
The NP7 fast-path requirements page also identifies baseline packet characteristics, including IPv4 or IPv6 at Layer 3 and supported Layer 4 protocols such as UDP, TCP, ICMP, or SCTP. VLAN tagging is supported in the documented fast-path conditions. These are not the only requirements; the full criteria and feature-specific caveats still apply.
A critical exclusion in the NP7 documentation is application-layer content modification. Fortinet lists sessions accepted by policies using proxy-based virus scanning, proxy-based web filtering, DNS filtering, DLP, Anti-Spam, VoIP, ICAP, Web Application Firewall, or Proxy options as cases where sessions are not offloaded by the NP fast path described there. Do not generalize this list to every FortiOS feature or every NPU family without checking the relevant page.
| Question | Correct interpretation |
|---|---|
| Does “allowed by policy” mean “offloaded”? | No. Policy acceptance is necessary for a normal forwarded session, but fast-path eligibility is a separate test. |
| Does “not offloaded” mean “blocked”? | No. It means the session is not using that NP fast path; the FortiGate can still process it through its main processing resources if policy permits. |
| Does enabling IPS always prevent offload? | No blanket conclusion is justified. Fortinet documents NTurbo offload for certain flow-based security-policy combinations. Use the exact release and policy requirements. |
| Can all VPN traffic be offloaded? | No universal claim. Fortinet documents specific supported IPsec cases and algorithms, with tunnel-type and configuration conditions. |
| Can all packets in an accelerated session be assumed to bypass CPU in every circumstance? | Use the documentation’s stated path and feature exceptions. Do not infer behavior beyond the session and packet conditions documented for the platform. |
## 5. NP generations and platform architecture
Fortinet documentation covers multiple network-processor families, including NP7, NP7Lite, NP6, NP6XLite, and NP6Lite. Their capabilities and physical connectivity differ. The label on a FortiGate datasheet is not enough to infer every detail of packet flow; Fortinet provides model-specific architecture diagrams and notes.
For NP7, Fortinet describes a fast path in which the receiving NP stores the session key. On platforms with multiple NP7s connected through an Integrated Switch Fabric (ISF), eligible traffic can be accelerated even when the egress interface is connected to another NP7 on the same ISF. The ISF connects data interfaces and NP7s, allowing the documented connectivity between them. This architecture-specific behavior should not be assumed on models without that topology.
Fortinet’s NP7 documentation gives a maximum throughput of 200 Gbps per NP7 using two 100-Gigabit interfaces; NP7Lite is documented at up to 40 Gbps using one 40-Gigabit interface in the cited 7.4 documentation. These are processor specifications, not a promise that any firewall configuration or real-world traffic mix will achieve that throughput.
A further capacity consideration is session-table capacity. Fortinet’s NP7 acceleration page says that an individual NP7 can support up to 12 million sessions, with the actual limit tied to processor memory. Once the processor reaches its session limit, excess sessions are sent to the CPU. Confirm the relevant appliance and FortiOS release documentation before using any such figure for sizing.
| Architecture rule  Never troubleshoot an NPU using a generic diagram alone. Identify the exact FortiGate model, FortiOS version, NPU family, port-to-NPU mapping, and whether the traffic path crosses an ISF or another platform-specific fabric. |
|---|
## 6. Proving that a session is accelerated
Fortinet provides a dedicated procedure to confirm acceleration. The key lesson is to verify the actual session, not merely the presence of an NPU in the hardware inventory or the fact that the policy is configured for ordinary forwarding.
A useful verification workflow is:
- Identify the exact source/destination pair, protocol, ingress and egress interfaces, firewall policy, and whether NAT or a tunnel applies.
- Generate traffic that creates a new session. If you changed an acceleration-related setting, clear only the relevant test session when operationally safe, then generate a fresh connection; existing sessions may retain state created under earlier conditions.
- Inspect the session using the Fortinet-documented session diagnostics for the target FortiOS release. Look for the NPU/offload indicators and any documented no-offload reason field.
- Compare the result with the applicable fast-path requirements, including policy inspection mode, tunnel type, packet protocol, interface topology, and feature restrictions.
- If the session is not offloaded, test one hypothesis at a time. Do not disable security profiles broadly as a first response, especially on a production firewall.
Fortinet’s related documentation also covers accelerated sessions in FortiView, NP traffic logging and performance monitoring, packet ordering under heavy load, session offload in HA active-active, and NP diagnostic commands. These are complementary tools: session-level evidence tells you whether a specific flow is offloaded; processor-level statistics help determine broader load or capacity conditions.
| Important  CLI commands and output fields vary by NP family and FortiOS release. Use the command shown by the exact Fortinet 8.0.x page for your model. This guide deliberately does not invent a universal command sequence where the source pages may differ. |
|---|
## 7. NP7 DoS policy hardware acceleration
Fortinet documents DoS policy hardware acceleration as an NP7 capability. The purpose is to allow supported DoS policy processing to be handled by hardware rather than requiring every relevant packet to take the ordinary CPU processing path. This is a specific NP7 feature, not a statement that every DoS policy or every anomaly check on every FortiGate is hardware accelerated.
When reading the Fortinet procedure, distinguish three things: (1) the DoS policy and its configured anomaly checks, (2) the platform and interface requirements for hardware acceleration, and (3) the evidence that the intended traffic is actually handled by the NP7 feature. An enabled policy is not, by itself, proof that a particular traffic path is accelerated.
For design and troubleshooting, verify the exact NP7 support notes and prerequisites in the release-specific page. Do not assume the accelerated path supports every anomaly type, threshold combination, ingress topology, or logging behavior identically to software handling unless Fortinet explicitly says so. Validate using the documented counters and diagnostics for the platform.
## 8. NP7 access control lists (ACLs)
Fortinet’s NP7 ACL documentation describes ACL functionality associated with NP7 processors. In practical terms, an NPU ACL is hardware-level packet filtering associated with the NP7 data path. It should not be confused with a normal FortiGate firewall policy: the two operate at different points and serve different purposes in the documented architecture.
The key engineering questions are: what traffic the ACL can match, where in the NP7 path the rule is applied, which interfaces or NP7 resources it affects, what the supported rule actions are, and how ACL capacity or precedence behaves. Those details are platform- and release-specific and must be taken from the NP7 ACL reference rather than guessed from generic router ACL behavior.
Treat NP7 ACL configuration as a hardware-path feature. Before changing it, document the existing rules and intended traffic match, confirm the rule scope and supported syntax for the exact appliance, and prepare a validation plan that proves both the intended match and the absence of unintended drops. Do not assume a hardware ACL is automatically equivalent to a security-policy rule or that it provides the same logging and inspection semantics.
## 9. Inter-VDOM link acceleration
VDOMs provide separate virtual firewall contexts within a FortiGate. An inter-VDOM link connects VDOMs so traffic can pass between them. Fortinet documents NP7 acceleration for inter-VDOM link traffic under the relevant architecture and configuration conditions.
The central point is that a logical link between VDOMs is not automatically accelerated merely because it exists. The link type, interface arrangement, NP7 architecture, VLAN use, and the specific FortiOS configuration all matter. The source procedure should be followed as written for the target release, then verified with Fortinet’s “confirm that the traffic is accelerated” procedure.
When investigating a slow inter-VDOM path, map the complete flow: source VDOM and interface, destination VDOM and interface, routes in each VDOM, policies on the relevant path, link configuration, VLAN tagging if used, and the NP7 path. Check routing and policy correctness separately from offload status. Acceleration does not create routes or authorize traffic; it changes how eligible traffic is processed after the path is established.
## 10. Scaling accelerated VDOM links with VLANs
Fortinet documents using VLANs to add more accelerated inter-VDOM links. The design idea is to use VLAN interfaces as distinct logical links over the supported physical/logical arrangement, allowing more inter-VDOM connections than would be available from one physical interface alone, subject to the documented NP7 configuration constraints.
Do not read “more VLANs” as unlimited capacity. Confirm the specific model’s supported VLAN and inter-VDOM acceleration design, required interface pairing, VLAN identifiers, and any release-specific restrictions. Each logical link still needs correct addressing, routing, and policy in the relevant VDOMs.
A clean implementation plan should state the VDOM pair, VLAN ID, parent interface, addressing on both ends, routing intent, required firewall policies, and expected acceleration evidence. Change one link first, validate reachability and acceleration, and only then repeat the pattern for additional links.
## 11. Bandwidth control on NPU-accelerated VDOM links
Fortinet provides a specific procedure for bandwidth control on NPU-accelerated VDOM-link interfaces. This matters because hardware acceleration can change which processing resources see the packets; traffic-management behavior must be supported by the particular hardware path and configured in the way Fortinet documents.
Separate the desired outcome from the mechanism. The desired outcome might be a cap or shaping behavior on traffic crossing the VDOM link. The mechanism must be the one supported for NPU-accelerated VDOM-link interfaces on the target model and release. Do not assume a generic interface shaper, policy shaper, and NP7-specific bandwidth-control option are interchangeable.
After configuration, verify both functional results: the link continues to forward traffic correctly and the intended bandwidth control is applied. Test under a controlled load and inspect the documented statistics. A low observed rate by itself does not prove shaping is working; the source, destination, link speed, traffic generator, policy, and congestion points can all affect the result.
## 12. Troubleshooting method
Use a layered sequence rather than jumping straight to “NPU problem.”
- Confirm ordinary forwarding: interface state, VLAN tagging, addressing, routing, policy match, NAT, and return path.
- Confirm hardware: exact model, NPU family, interface-to-NPU mapping, and supported architecture for the path.
- Confirm session eligibility: protocol, tunnel, security profile / inspection mode, packet modifications, and all release-specific fast-path criteria.
- Confirm the session result: use the documented session display and no-offload information where available.
- Confirm processor health and capacity: inspect the model-appropriate NPU statistics and session counts described by Fortinet.
- Confirm the feature-specific path: DoS acceleration, NP7 ACLs, inter-VDOM links, VLAN extension, and bandwidth control each have their own prerequisites and verification methods.
- Change one variable at a time, capture before/after evidence, and revert safely if the result differs from the documented expectation.
| Symptom | What to verify first |
|---|---|
| CPU is high while traffic is flowing | What proportion of sessions is offloaded? Are the busy sessions eligible? Are there proxy/content-modification features, unsupported tunnels, or capacity constraints? |
| Policy allows traffic but it is not offloaded | Check fast-path criteria and the session’s no-offload reason. Allowing traffic and offloading it are different outcomes. |
| Inter-VDOM traffic works but performance differs from expectation | Check the documented accelerated-link configuration and verify the actual session is accelerated. Also validate routes, policy, and VLAN/link topology. |
| A hardware ACL appears to drop unexpected traffic | Review match scope, rule order/semantics, interface/NP7 scope, and counters using the exact NP7 ACL documentation. |
| DoS policy is configured but acceleration is uncertain | Check the NP7 DoS hardware-acceleration prerequisites and the documented evidence for the relevant traffic. |
| Bandwidth is lower than expected on an accelerated link | Check the configured bandwidth-control mechanism, measured traffic conditions, link capacity, and the relevant NPU statistics. |
## 13. Common misconceptions
- “The FortiGate has an NPU, so all traffic is accelerated.” False. Offload depends on the model, traffic path, session characteristics, policy features, and fast-path criteria.
- “If a session is not offloaded, the firewall is not enforcing policy.” False. Offload is a processing path, not the same thing as policy enforcement.
- “NPU acceleration means security inspection is skipped.” Do not make this blanket claim. Fortinet documents particular acceleration paths and supported inspection combinations; use those exact requirements.
- “NP7 documentation applies to every FortiGate.” False. NP family and platform architecture differ. Check the model-specific architecture page.
- “The theoretical NPU throughput is what my configured firewall will deliver.” Not necessarily. Fortinet says results depend on offloadable traffic percentage and the type of processing required.
- “Creating an inter-VDOM link automatically enables acceleration.” Not established. Follow the documented configuration and verification procedure.
- “An NP7 ACL is just another firewall policy.” Do not treat them as equivalent; their role, placement, matching and logging semantics must be read from the dedicated documentation.
## 14. Field checklist
- ☐ Record FortiGate model, FortiOS build, NPU family, and platform architecture.
- ☐ Draw the real traffic path, including ingress/egress interfaces, VDOMs, VLANs, tunnels, and NAT.
- ☐ Confirm route and firewall-policy correctness before investigating acceleration.
- ☐ Check the exact NP family’s session fast-path requirements.
- ☐ Identify inspection features or packet modifications that may prevent NP offload.
- ☐ Create a fresh test session when safe and inspect its offload status using release-specific diagnostics.
- ☐ For NP7 DoS acceleration, validate the dedicated prerequisites and counters.
- ☐ For NP7 ACLs, document scope, match criteria, action, and verification evidence.
- ☐ For inter-VDOM links, verify both configuration and acceleration; for VLAN-scaled links, validate each logical link.
- ☐ For bandwidth control, test the intended rate behavior under controlled traffic and inspect the documented statistics.
- ☐ Record evidence before and after changes; avoid broad security-profile changes as a troubleshooting shortcut.
## 15. Official Fortinet references
Primary source set supplied for this guide (FortiGate / FortiOS 8.0.1 Hardware Acceleration):
- DoS policy hardware acceleration https://docs.fortinet.com/document/fortigate/8.0.1/hardware-acceleration/599810/dos-policy-hardware-acceleration
- NP7 access control lists (ACLs) https://docs.fortinet.com/document/fortigate/8.0.1/hardware-acceleration/487307/np7-access-control-lists-acls
- Configuring inter-VDOM link acceleration with NP7 processors https://docs.fortinet.com/document/fortigate/8.0.1/hardware-acceleration/251402/configuring-inter-vdom-link-acceleration-with-np7-processors
- Using VLANs to add more accelerated inter-VDOM links https://docs.fortinet.com/document/fortigate/8.0.1/hardware-acceleration/264634/using-vlans-to-add-more-accelerated-inter-vdom-links
- Confirm that the traffic is accelerated https://docs.fortinet.com/document/fortigate/8.0.1/hardware-acceleration/683709/confirm-that-the-traffic-is-accelerated
- Bandwidth control for NPU-accelerated VDOM-link interfaces https://docs.fortinet.com/document/fortigate/8.0.1/hardware-acceleration/120421/bandwidth-control-for-npu-accelerated-vdom-link-interfaces
- FortiOS 8.0.0 Hardware Acceleration index (related topics) https://docs.fortinet.com/document/fortigate/8.0.0/hardware-acceleration/search
- NP hardware acceleration alters packet flow https://docs.fortinet.com/document/fortigate/8.0.0/hardware-acceleration/824254
- NP7 session fast path requirements https://docs.fortinet.com/document/fortigate/8.0.0/hardware-acceleration/979212/np7-session-fast-path-requirements
- FortiGate NP7 architectures https://docs.fortinet.com/document/fortigate/8.0.0/hardware-acceleration/46115/fortigate-np7-architectures
- FortiGate NP6 architectures https://docs.fortinet.com/document/fortigate/8.0.0/hardware-acceleration/112876/fortigate-np6-architectures
- NP7 acceleration https://docs.fortinet.com/document/fortigate/7.6.0/hardware-acceleration/765824/np7-acceleration
Version note: the main topics requested were published as FortiOS 8.0.1 pages. Related explanatory references may be indexed under 8.0.0 or 7.6.x because the Fortinet documentation library organizes individual topics by release. Where behavior or syntax is release-specific, the target appliance’s FortiOS 8.0.1 page and model architecture take precedence.

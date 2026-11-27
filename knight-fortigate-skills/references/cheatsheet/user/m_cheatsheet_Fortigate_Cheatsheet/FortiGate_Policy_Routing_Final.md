---
topic: "FortiGate-Policy-Routing-Final"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate-Policy-Routing-Final

Policy Routing on FortiGate
PBR concepts and a captive portal lab • FortiGate-70G • FortiOS 7.6.6
## 1 What PBR changes
With ordinary routing, FortiGate looks up the destination IP address and uses the best matching route. Policy-based routing (PBR) lets you send selected traffic along a different path—for example, traffic from one PC, traffic to a particular internet service, or traffic belonging to an authenticated user group.
In this lab, the same LAN PC uses different WAN exits depending on who signs in to the captive portal. user1 uses the root VDOM’s WAN connection; test2 uses Lab-VDOM1’s own WAN connection. The PC’s IP address and default gateway stay the same.
A policy route selects the outgoing interface and next hop. A firewall policy must still allow the traffic, and source NAT must be configured where this lab’s traffic leaves toward the upstream network.
Lab topology: two VDOMs on one FortiGate, with a direct exit and an exit through root.
<!-- img-text:1 -->
Diagram titled "User-based policy routing — Lab-VDOM1 vs root VDOM". A dashed box labelled "FortiGate-70G — single appliance, two VDOMs" contains Lab-VDOM1 and root VDOM. LAN PC (192.168.26.10, "users: user1 / test2", Eth0 .10) connects over 192.168.26.0/24 to Lab-VDOM1 "Inside" (.26.254). Lab-VDOM1 (npu0_vlink50.1 · .50.1) connects over "VDOM-link" 192.168.50.0/28 to root VDOM (npu0_vlink50.2 · .50.2), green arrow toward root. Grey arrow from Lab-VDOM1 "port4 · 10.71.10.216" to Internet; green arrow from root "wan1 · 10.71.10.82" to Internet. Notes under the VDOMs: "default 0.0.0.0/0 → port4 · PBR: CaptivePortal-Group → vlink (gw .50.2)" and "default → wan1 · return 192.168.26.0/24 → .50.1 · NAT out wan1".
Box "How the exit is chosen":
- green: "user1 (CaptivePortal-Group) → matches the policy route → out the VDOM-link → root NATs out wan1 → seen as 10.71.10.82"
- grey: "test2 / everyone else → no PBR match → default route → out port4 → NATed to 10.71.10.216"
- "Policy routes are checked before the routing table; first match wins, and anything that doesn't match falls back to the default route."
- "A user/group rule only matches an authenticated session — that is why the captive-portal login comes first."
<!-- /img-text:1 -->
The 10.71.10.216 and 10.71.10.82 addresses shown here are private WAN addresses. They identify the source NAT address at each FortiGate exit. Any upstream NAT determines the public address seen on the internet.
## 2 How FortiGate selects the path
For a new forwarded session, FortiGate checks policy routes from top to bottom. The first matching entry with a usable forwarding path is applied. List order matters; the lowest rule ID is not necessarily first. Place specific rules above broader rules.
A PBR entry does not delete or replace the default route. It takes precedence for matching traffic. Without a usable match, FortiGate continues through the remaining routing choices. Where all are configured, the order is regular policy routes, ISDB routes, SD-WAN rules, then ordinary routing. This lab has no competing ISDB or SD-WAN rule.
The next hop must be reachable through the selected interface. If both interface and gateway are entered, FortiGate still checks that the routing table supports that path. If one is omitted, FortiGate must obtain the missing information from an active route. An unusable entry is skipped; PBR alone is not a guarantee that traffic will never use another exit.
## 3 Interfaces and routes in this lab
The client is 192.168.26.10/24 and uses Inside, 192.168.26.254, as its gateway. Lab-VDOM1 and root communicate over EMAC VLAN 50 on the NPU VDOM link. Each VDOM has its own routing table and firewall policies.
| VDOM | Interface | Address and purpose |
|---|---|---|
| Lab-VDOM1 | Inside | 192.168.26.254/24 — LAN gateway |
| Lab-VDOM1 | port4 | 10.71.10.216 — direct WAN exit |
| Lab-VDOM1 | npu0_vlink50.1 | 192.168.50.1/28 — link toward root |
| root | npu0_vlink50.2 | 192.168.50.2/28 — PBR next hop |
| root | wan1 | 10.71.10.82 — WAN exit through root |
Root interfaces: wan1 is the WAN exit and npu0_vlink50.2 receives traffic from Lab-VDOM1.
<!-- img-text:2 -->
GUI screenshot (FortiGate-70G): VDOM root > Network > Interfaces.

| Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|
| npu0_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu0_vlink1 | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| npu0_vlink50.2 (under npu0_vlink1) | EMAC VLAN | 192.168.50.2/255.255.255.240 | PING |
| npu0_vlink0 | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| wan2 (Physical Interface, greyed) | Physical Interface | 192.168.20.2/255.255.255.0 | PING |
| wan1 (selected) | Physical Interface | 10.71.10.82/255.255.255.0 | PING, HTTPS, SSH, HTTP, Security Fabric Connection |

Physical Interface group count: 9.
<!-- /img-text:2 -->
Lab-VDOM1 interfaces: Inside, port4, and npu0_vlink50.1 serve the three parts of the path.
<!-- img-text:3 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Network > Interfaces.

| Group | Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|---|
| NPU VDOM Link Interface (2) | npu0_vlink0 (collapsed, greyed) | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| Physical Interface (3) | port4 | Physical Interface | 10.71.10.216/255.255.255.0 | PING |
| Physical Interface (3) | port2 (greyed) | Physical Interface | 0.0.0.0/0.0.0.0 | |
| Physical Interface (3) | Inside (under port2) | VLAN | 192.168.26.254/255.255.255.0 | PING |
| Tunnel Interface (1) | NAT interface (naf.Lab-VDOM1) | Tunnel Interface | 0.0.0.0/0.0.0.0 | |
<!-- /img-text:3 -->
### Check the forward and return routes
In Network > Static Routes, keep Lab-VDOM1’s default route through 10.71.10.254 on port4. Root also has a default route through 10.71.10.254, using wan1. Root needs a route back to 192.168.26.0/24 through 192.168.50.1 on npu0_vlink50.2.
Lab-VDOM1 default route via port4. The 192.168.27.0/24 entry belongs to another internal path.
<!-- img-text:4 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Network > Static Routes.

| Destination | Gateway IP | Interface | Status |
|---|---|---|---|
| 192.168.27.0/24 | 192.168.50.3 | npu0_vlink50.1 | Enabled |
| 0.0.0.0/0 | 10.71.10.254 | port4 | Enabled |
<!-- /img-text:4 -->
Root default route and the return route to the LAN through 192.168.50.1.
<!-- img-text:5 -->
GUI screenshot (FortiGate-70G): VDOM root > Network > Static Routes.

| Destination | Gateway IP | Interface | Status |
|---|---|---|---|
| 0.0.0.0/0 | 10.71.10.254 | wan1 | Enabled |
| 192.168.26.0/24 | 192.168.50.1 | npu0_vlink50.2 | Enabled |
<!-- /img-text:5 -->
There is no NAT between the VDOMs in this design, so root receives the original client source, 192.168.26.10. Its LAN route provides source reachability and the path back to the client. Root’s SNAT session translates returning packets back to the client address.
## 4 Make Policy Routes visible
Select Lab-VDOM1. Go to System > Feature Visibility, enable Advanced Routing, and click Apply. Then open Network > Policy Routes > Create New.
Enable Advanced Routing in Lab-VDOM1 before opening Policy Routes.
<!-- img-text:6 -->
GUI screenshot (FortiGate-70G, v7.6.6): VDOM Lab-VDOM1 > System > Feature Visibility. A red arrow and box highlight "Advanced Routing" (enabled) under Core Features. Apply button at the bottom; Changes panel shows "No changes".
- Core Features enabled: Advanced Routing, IPsec VPN, Switch Controller, WiFi Controller.
- Security Features enabled: AntiVirus, Application Control, DNS Filter, File Filter, Intrusion Prevention, Video Filter, Web Filter. Disabled: Advanced DLP Features (greyed), Data Loss Prevention, Email Filter, Explicit Proxy, FortiTelemetry, Inline-CASB, Virtual Patching, Web Application Firewall, Zero Trust Network Access.
- Additional Features enabled: FortiExtender, Implicit Firewall Policies, Multiple Interface Policies. Others shown disabled: Advanced Wireless Features, Allow Unnamed Policies, DNS Database, DoS Policy, Dynamic Device & OS Identification, Email Collection, ICAP, Load Balance, Local-In Policy, Multicast Policy, Policy Advanced Options, Policy Disclaimer, Policy-based IPsec VPN, Purdue Levels.
<!-- /img-text:6 -->
The user/group filter is available in CLI from FortiOS 7.6.3 and in GUI from FortiOS 8.0.0. For this 7.6.6 lab, configure the ordinary fields in the GUI and add the group through CLI.
## 5 Understand the policy route fields
### Choose the traffic to match
The upper part of the form defines which traffic the policy route matches.
<!-- img-text:7 -->
GUI screenshot: Network > Policy Routes > Edit Routing Policy, section "If incoming traffic matches:".
- Incoming interface: Inside
- Source Address: IP/Netmask (empty), Addresses (empty)
- Destination Address: IP/Netmask (empty), Addresses (empty), Internet service (empty)
- Protocol: TCP / UDP / SCTP / ANY (selected) / Specify; protocol number field shows 0 (greyed)
- Type of service: 0x00, Bit Mask: 0x00
<!-- /img-text:7 -->
Incoming interface — The interface where the packet enters this VDOM. Select Inside. This keeps the rule limited to traffic arriving from the LAN.
Source Address — The sender’s IP address or subnet. Use 192.168.26.10/32 for one PC or 192.168.26.0/24 for the LAN. IP/Netmask enters the value directly; Addresses selects an existing address object. Any source, 0.0.0.0/0, removes only the source-IP restriction.
Destination Address — The IP address or subnet being contacted. Any destination, 0.0.0.0/0, means the rule can also match internal destinations; it does not mean “internet only.” Leave it unrestricted for the demonstrated rule.
User or group — The identity FortiGate has already learned through authentication. The lab uses CaptivePortal-Group, which contains user1. The group and incoming-interface conditions must both match; adding a source subnet would restrict the rule further. Creating a PBR entry does not display a login page.
### Internet Service and ISDB
Internet Service selects a named destination from Fortinet’s Internet Service Database (ISDB). An entry contains known destination IP ranges and associated protocols and ports. For example, selecting Microsoft-Azure directs matching Azure traffic along the chosen path without manually maintaining those IP ranges. A custom entry lets you define your own service ranges.
The Internet Service selector lists named services. It is shown here for explanation; the user-based lab rule leaves it empty.
<!-- img-text:8 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Network > Policy Routes > Edit Routing Policy, with the Internet service "Select Entries" pane open and search text "azu". Pane shows "INTERNET SERVICE (22)" with entries including: Microsoft-Azure, Microsoft-Azure.AD, Microsoft-Azure.Arc.Infrastructure, Microsoft-Azure.ATP, Microsoft-Azure.Connectors, Microsoft-Azure.Data.Factory, Microsoft-Azure.Databricks, Microsoft-Azure.Event.Hub, Microsoft-Azure.Front.Door, Microsoft-Azure.Front.Door.MicrosoftS[truncated], Microsoft-Azure.KeyVault, Microsoft-Azure.Microsoft.Defender, Microsoft-Azure.Monitor, Microsoft-Azure.Power.BI, Microsoft-Azure.Power.Platform, Microsoft-Azure.Resource.Manager, Microsoft-Azure.Service.Bus, Microsoft-Azure.SQL, Microsoft-Azure.Storage, Microsoft-Azure.Traffic.Manager, Microsoft-Azure.Virtual.Desktop, Microsoft-Azure.Windows.Admin.Cent[truncated].
Form behind it: Incoming interface Inside; Protocol ANY; Type of service 0x00, Bit Mask 0x00; Then: Action Forward Traffic, Outgoing interface npu0_vlink50.1, Gateway address 192.168.50.2, Status Enabled.
<!-- /img-text:8 -->
Use Internet Service as the alternative to a manually defined destination in this form. In policy routing it is destination-based. It does not mean “allow internet,” perform a URL lookup, or identify an application by inspecting its payload. A cloud provider entry may cover many services, so select the entry that fits the traffic you actually intend to steer.
### Protocol ports and packet markings
Protocol — The IP protocol, not an application name or TCP port. TCP is 6, UDP is 17, ICMP is 1, and SCTP is 132. Specify lets you enter a protocol number; ANY, shown as 0, applies no protocol restriction.
Destination ports — For TCP or UDP, select the destination port or range: 443–443 matches TCP HTTPS when TCP is selected. A range of 80–443 also includes every port between them; it does not mean only HTTP and HTTPS.
Type of service and Bit Mask — These match markings in the IP header. The value is the bit pattern to match; the mask selects which bits are checked. A mask of 0x00 ignores this field. Leave both at 0x00 here. This is a match condition, not bandwidth reservation, packet prioritisation, or a command to mark traffic.
A protocol-only practice can use separate entries for DNS (UDP/53 and TCP/53), HTTP (TCP/80), HTTPS (TCP/443), and ICMP (protocol 1, no ports), all with the same source and next hop. ICMP matches more than echo requests, and UDP/443 traffic such as QUIC would need a separate rule. The demonstrated user-based rule uses ANY instead.
### Choose what happens to matching traffic
Forward matching traffic through npu0_vlink50.1 to the root-side address 192.168.50.2.
<!-- img-text:9 -->
GUI screenshot: Edit Routing Policy, section "Then:".
- Action: Forward Traffic (selected) / Stop Policy Routing
- Outgoing interface (toggle on): npu0_vlink50.1
- Gateway address: 192.168.50.2
- Comments: empty ("Write a comment...", 0/255)
- Status: Enabled (selected) / Disabled
<!-- /img-text:9 -->
Action — Forward Traffic uses this entry’s outgoing path. Stop Policy Routing stops policy-route evaluation for matching traffic and returns it to ordinary routing. It does not drop the packet. In CLI this action is deny, which must not be confused with a firewall policy deny.
Outgoing interface — The interface on this VDOM that leads to the next hop: npu0_vlink50.1. Do not choose root’s wan1 here; root makes that next routing decision itself.
Gateway address — The next router’s address on the selected path: 192.168.50.2. It is the other end of the VDOM link.
Comments and Status — Use Comments to describe the purpose.
Keep internal destinations in mind. With destination ANY, user1’s forwarded traffic to an internal subnet can also follow this PBR, even if a more specific static route exists. If that is not intended, put a matching Stop Policy Routing exception above the broad rule, or restrict the rule’s destinations.
## 6 Add the captive portal group to the rule
The captive portal configuration is already complete. Both users can authenticate, but user1 belongs to CaptivePortal-Group and test2 belongs to a different group. FortiGate uses the authenticated client-IP-to-user mapping; the username configured on the PC’s operating system does not need to match the portal username.
In Lab-VDOM1, add the group to the existing policy route. This is the configuration shown in the lab screenshot; rule 1 leaves source, destination, and protocol unrestricted by default:
```
config router policy
    edit 1
        set input-device "Inside"
        set gateway 192.168.50.2
        set output-device "npu0_vlink50.1"
        set groups "CaptivePortal-Group"
    next
end
```
The actual rule matches Inside and CaptivePortal-Group, then forwards to root.
<!-- img-text:10 -->
```
FortiGate-70G (Lab-VDOM1) # config router policy

FortiGate-70G (policy) # edit 1

FortiGate-70G (1) # show
config router policy
    edit 1
        set input-device "Inside"
        set gateway 192.168.50.2
        set output-device "npu0_vlink50.1"
        set groups "CaptivePortal-Group"
    next
end

FortiGate-70G (1) #
```
<!-- /img-text:10 -->
Use the group name exactly as configured: CaptivePortal-Group. This matches eligible members of the group, not only user1. To match only one configured user instead, remove the group filter and use set users "user1". If using a different rule ID, edit that ID rather than overwriting rule 1.
The set ? output lists available CLI fields, including users, groups, and the ISDB options.
<!-- img-text:11 -->
```
FortiGate-70G (1) # set
input-device                  Incoming interface name.
input-device-negate           Enable/disable negation of input device match.
src                           Source IP and mask (x.x.x.x/x).
srcaddr                       Source address name.
src-negate                    Enable/disable negating source address match.
dst                           Destination IP and mask (x.x.x.x/x).
dstaddr                       Destination address name.
dst-negate                    Enable/disable negating destination address match.
action                        Action of the policy route.
protocol                      Protocol number (0 - 255).
gateway                       IP address of the gateway.
output-device                 Outgoing interface name.
tos                           Type of service bit pattern.
tos-mask                      Type of service evaluated bits.
status                        Enable/disable this policy route.
comments                      Optional comments.
internet-service-id           Destination Internet Service ID.
internet-service-custom       Custom Destination Internet Service name.
internet-service-fortiguard   FortiGuard Destination Internet Service name.
users                         List of users.
groups                        List of user groups.
```
<!-- /img-text:11 -->
```
show full-configuration also includes defaults.
```
## 7 Permit traffic and apply NAT at the correct exit
Configure the following under Policy & Objects > Firewall Policy in the relevant VDOM.
### Lab-VDOM1 to root
Allow Inside to npu0_vlink50.1, with source user1-Inside-26 and the required destinations and services. Leave NAT disabled. Root must receive the original LAN source so it can route the traffic and perform the final source NAT.
The inter-VDOM firewall policy allows the LAN traffic and leaves NAT off.
<!-- img-text:12 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Policy & Objects > Firewall Policy > Edit Policy.
- Name: permit-Inside-PC-To-Root-VDOM
- Schedule: always
- Action: ACCEPT
- Incoming interface: Inside
- Outgoing interface: npu0_vlink50.1
- Source: user1-Inside-26; User/group: empty; Destination: all; Service: ALL
- Inspection mode: Flow-based
- NAT: disabled
- Protocol options: default
Statistics (since last reset): ID 2, Last used 2h 53m 6s ago, First used 2d 23h 15m 54s ago, Active sessions 0, Hit count 32,960, Total bytes 856.81 MB.
<!-- /img-text:12 -->
### Lab-VDOM1 directly to the WAN
Allow Inside to port4 and enable NAT with Use Outgoing Interface Address. Traffic taking this path is translated to 10.71.10.216. This is the path test2 uses when no other PBR matches.
The direct-exit firewall policy applies source NAT using port4.
<!-- img-text:13 -->
GUI screenshot: Policy & Objects > Firewall Policy > Edit Policy (Lab-VDOM1 direct WAN policy).
- Name: Permit-Inside-To-Outside
- Schedule: always
- Action: ACCEPT
- Incoming interface: Inside
- Outgoing interface: port4
- Source: user1-Inside-26; User/group: empty; Destination: all; Service: ALL
- Inspection mode: Flow-based
- NAT: enabled
- IP pool configuration: Use Outgoing Interface Address
- Source port translation: When port conflicts
<!-- /img-text:13 -->
### Root to the WAN
Allow npu0_vlink50.2 to wan1, and enable NAT with Use Outgoing Interface Address. Root’s default route selects wan1, and the firewall policy translates the client source to 10.71.10.82.
Root permits traffic arriving on the VDOM link to leave through wan1.
<!-- img-text:14 -->
GUI screenshot (FortiGate-70G): VDOM root > Policy & Objects > Firewall Policy > Edit Policy.
- Name: Permit-Inside-PC-VDOM1-To-Internet
- Schedule: always
- Action: ACCEPT
- Type: Standard
- Incoming interface: npu0_vlink50.2
- Outgoing interface: wan1
- Source: all (Negate source off); User/group: empty; Security posture tag off
- Destination: all (Negate destination off); Service: ALL
Statistics (since last reset): ID 1, Last used 2h 53m 52s ago, First used 2d 22h 58m 3s ago, Active sessions 0, Hit count 28,740, Total bytes 844.24 MB.
<!-- /img-text:14 -->
Root applies source NAT using the wan1 interface address.
<!-- img-text:15 -->
GUI screenshot: Edit Policy (root, policy ID 1), lower part.
- Destination: all; Service: ALL
- Firewall/Network Options: Inspection mode Flow-based; NAT enabled; IP pool configuration: Use Outgoing Interface Address; Source port translation: Always; Protocol options: default
- Security Profiles: AntiVirus, Web filter, DNS filter, Application control, IPS, File filter all off; SSL inspection: no-inspection
Statistics: ID 1, Last used 2h 54m 16s ago, First used 2d 22h 58m 27s ago, Active sessions 0, Hit count 28,740, Total bytes 844.24 MB.
<!-- /img-text:15 -->
The screenshots use broad destinations and services for testing. For a deployed policy, allow only the required traffic. A firewall-policy hit counter shows that policy was used; by itself, it does not prove which policy route selected the path.
## 8 Test the same PC with two users
Sign in to the captive portal as user1 and open a new connection. Lab-VDOM1 recognises the group, applies the PBR, and hands the packet to 192.168.50.2. Root then uses its own default route, firewall policy, and NAT. The packet crosses the VDOM link with source 192.168.26.10 and leaves wan1 with source 10.71.10.82.
Deauthenticate user1 in the Firewall Users monitor, verify the old identity is gone, then sign in as test2. New traffic no longer matches CaptivePortal-Group. With no other matching PBR, Lab-VDOM1 uses its default route through port4 and translates the source to 10.71.10.216.
| Login | Lab-VDOM1 routing decision | WAN source NAT |
|---|---|---|
| user1 | PBR → npu0_vlink50.1 → root, 192.168.50.2 | root wan1: 10.71.10.82 |
| test2 | Routing table → default route → port4 | Lab-VDOM1 port4: 10.71.10.216 |
These are sequential tests on one PC. Merely switching browsers does not reliably switch identity: the firewall authentication mapping is associated with the client IP. PBR controls the exit only; authentication and firewall permissions must still succeed for either user.
## 9 Verify the route and troubleshoot
Run these in Lab-VDOM1. First confirm the identity, then the rule, then the live traffic path.
```
diagnose firewall auth list
show router policy
diagnose firewall proute list
get router info routing-table all
```
The authentication list should show 192.168.26.10 with the expected user and group. The PBR list should show rule 1, its group filter, outgoing interface, and gateway. Compare hit_count before and after a fresh test; old hits do not prove the current user matched.
Enable traffic logging on the test policies. For user1, verify npu0_vlink50.1 in Lab-VDOM1’s forward logs and wan1 with source NAT 10.71.10.82 in root’s logs. For test2, verify port4 and source NAT 10.71.10.216 in Lab-VDOM1. Live logs or session details provide stronger evidence than a lookup command alone.
If a connection still uses the previous exit, close it and test again. If necessary, clear only the test PC’s sessions in Lab-VDOM1; this interrupts that PC’s active connections. Keep the source filter in place when running clear.
```
diagnose sys session filter clear
diagnose sys session filter src 192.168.26.10
diagnose sys session clear
diagnose sys session filter clear
```
If traffic takes the wrong exit, check identity, rule order, gateway reachability, and existing sessions. If PBR matches but the internet is unreachable, check the firewall policy in both VDOMs, root’s return route, and NAT.
The policy route shows 33,996 hits, with Inside as the incoming interface and npu0_vlink50.1 as the outgoing interface.
<!-- img-text:16 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Network > Policy Routes.

| Seq.# | Incoming Interface | Outgoing Interface | Source | Destination | Hit Count |
|---|---|---|---|---|---|
| 1 | Inside | npu0_vlink50.1 | | | 33,996 |
<!-- /img-text:16 -->
test2 traffic is accepted by Permit-Inside-To-Outside, the firewall policy for the direct WAN path.
<!-- img-text:17 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Log & Report > Forward Traffic, filter "Application Name !== DNS, RDP,", source Memory.

| Date/Time | Source | Device | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|---|
| 2026/10/16 04:16:51 | test2 (192.168.... | WIN-290PL8... | 203.0.113.33 (pr... | DNS.Over.HTTPS | Accept (UTM Allowed) | Permit-Inside-To-Outside (1) |
| 2026/10/16 04:16:51 | test2 (192.168.... | WIN-290PL8... | 203.0.113.34 (si... | SAP.Concur | Accept (UTM Allowed) | Permit-Inside-To-Outside (1) |
| 2026/10/16 04:16:51 | test2 (192.168.... | WIN-290PL8... | 203.0.113.35 (... | Google.Services | Accept (UTM Allowed) | Permit-Inside-To-Outside (1) |
| ---omitted--- | | | | | | |
| 2026/10/16 04:16:51 | test2 (192.168.... | WIN-290PL8... | 10.71.10.60 | tcp/9997 | Accept (116.27 kB / 5.75 kB) | Permit-Inside-To-Outside (1) |
| 2026/10/16 04:16:50 | test2 (192.168.... | WIN-290PL8... | 203.0.113.36 (pus... | SSL_TLSv1.3 | Accept (UTM Allowed) | Permit-Inside-To-Outside (1) |

All visible rows: source test2, policy Permit-Inside-To-Outside (1).
<!-- /img-text:17 -->
user1 traffic is accepted by permit-Inside-PC-To-Root, the firewall policy for the path through root.
<!-- img-text:18 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Log & Report > Forward Traffic, filter "Application Name !== DNS, RDP,", source Memory.

| Date/Time | Source | Device | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|---|
| 2026/10/16 04:07:39 | user1 (192.168.26.10) | WIN-290PL8AONI2 | 203.0.113.37 (ad.doubleclick.net) | Google.Ads | Accept (UTM Allowed) | permit-Inside-PC-To-Root[truncated] |
| 2026/10/16 04:07:39 | user1 (192.168.26.10) | WIN-290PL8AONI2 | 8.8.4.4 (dns.google) | QUIC | Accept (UTM Allowed) | permit-Inside-PC-To-Root[truncated] |
| 2026/10/16 04:07:39 | user1 (192.168.26.10) | WIN-290PL8AONI2 | 203.0.113.6 (www.google.com) | Google.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root[truncated] |
| ---omitted--- | | | | | | |
| 2026/10/16 04:07:38 | user1 (192.168.26.10) | WIN-290PL8AONI2 | 10.71.10.61 | tcp/9997 | Accept (37.63 kB / 134 B) | permit-Inside-PC-To-Root[truncated] |
| 2026/10/16 04:07:37 | user1 (192.168.26.10) | WIN-290PL8AONI2 | 203.0.113.33 (private.canadianshield.cira.ca) | DNS.Over.HTTPS | Accept (8.18 kB / 171 B) | permit-Inside-PC-To-Root[truncated] |

All visible rows: source user1 (192.168.26.10), policy permit-Inside-PC-To-Root (column truncated).
<!-- /img-text:18 -->

---
topic: "EMAC_VLAN_Examples-final"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# EMAC_VLAN_Examples-final

Enhanced MAC VLAN Configuration and Lab Scenarios
Enhanced MAC VLAN (EMAC VLAN) is a FortiGate interface type that provides multiple logical interfaces with distinct Media Access Control (MAC) addresses on a shared underlying interface. This document covers three lab scenarios on a FortiGate 70G: untagged interfaces sharing an upstream network, tagged interfaces using separate VLANs, and communication between virtual domains (VDOMs) over NPU VDOM links.
FortiGate adds bridge functionality and a forwarding database (FDB) to MAC VLAN. The FDB learns MAC addresses as traffic passes through the interface.
When we create normal 802.1Q VLAN subinterfaces on a FortiGate port, those subinterfaces use the same MAC address as the parent port. Their VLAN tags distinguish the traffic belonging to each VLAN. With EMAC VLAN, each logical interface gets its own MAC address, separate from the parent and the other EMAC interfaces. This allows several VDOMs to share one physical port while each has a distinct Layer 2 identity—even when their EMAC interfaces are untagged and belong to the same subnet.
Each EMAC VLAN interface is configured and managed as a FortiGate interface, with its own VDOM assignment, IP configuration and applicable firewall policies.
The feature is based on Linux MAC VLAN. FortiGate’s enhanced implementation adds a MAC learning table and bridge functionality.
Each EMAC interface has its own MAC address and supports VIPs and IP pools. SNAT can be disabled, but the upstream network must have a route back to the original source subnet through the FortiGate.
|  | EMAC VLAN | Normal VLAN |
|---|---|---|
| Subinterface MAC address | Distinct per interface | Typically the parent MAC |
| Traffic selection | MAC learning and forwarding; VLAN ID when tagged | 802.1Q VLAN ID |
| VLAN ID | Optional; unset for untagged interfaces | required |
## Configuration Rules and Limits
| Rule | Detail |
|---|---|
| Transparent mode | Not supported in a transparent VDOM, which preserves the original source MAC. |
| Parent interface use | Do not reuse the parent for management, HA heartbeat or transparent mode. A physical parent cannot be part of a virtual wire pair. |
| Tagged interface identity | The VLAN ID and underlying interface pair must be unique across VLAN and EMAC interfaces, including across VDOMs. |
| Documented limits | 512 EMAC interfaces per underlying interface; 600 MAC addresses including EMAC interfaces. |
| Parent options | Physical, aggregate, or VLAN interface on a physical or aggregate interface. NPU VDOM links are used in Example 3. |
## Lab Topology
In a standard multi-VDOM design, a physical interface is typically assigned to one VDOM. EMAC VLAN provides a way for multiple VDOMs to use separate logical interfaces backed by the same underlying interface.
Each EMAC VLAN interface has a distinct MAC address, even though the interfaces share an underlying network interface. This allows an upstream router or switch to distinguish the logical interfaces at Layer 2.
EMAC VLAN does not, by itself, create a new security boundary or automatically permit traffic between VDOMs. Routing, firewall policies and the applicable Layer 2 forwarding behavior still need to be configured correctly.
## Deployment Scenarios
### Example 1 Untagged EMAC Interfaces on a Shared Port
Several VDOMs use EMAC VLAN interfaces backed by the same physical port or VLAN interface. The interfaces may share the same IP subnet on the upstream Layer 2 segment while using distinct MAC addresses.
Multiple VDOMs requiring access to the same upstream router.
Separate VDOMs needing independent Layer 3 interfaces toward a shared external network.
Environments where distinct MAC addresses are required for VIPs, IP pools or policies that do not use source NAT.
Three VDOMs share port1. Each VDOM has an untagged EMAC interface with a unique MAC address in the 192.168.50.0/28 subnet. The upstream Cisco Catalyst 3750X provides their gateway at 192.168.50.14 on routed interface GigabitEthernet1/0/23.
For this test, I used port1 on the FortiGate 70G and created three EMAC interfaces directly under it. I assigned one interface to each of my three VDOMs and left the VLAN ID unset. All three interfaces use addresses in the same subnet. Port1 connects to GigabitEthernet1/0/23 on the upstream 3750X, which serves as their gateway.
<!-- img-text:1 -->
GUI screenshot: New Interface
- Name: VDOM1-EMAC1
- Alias: (empty)
- Type: EMAC VLAN
- Interface: port1
- VLAN ID: 0
- Virtual domain: Lab-VDOM1
- Role: LAN
- (Address section begins below)
<!-- /img-text:1 -->
| Underlying interface | VDOM | EMAC VLAN interface | Example IP |
|---|---|---|---|
| port1 | Lab-VDOM1 | VDOM1-EMAC1 | 192.168.50.1/28 |
| port1 | Lab-VDOM2 | VDOM2-EMAC2 | 192.168.50.2/28 |
| port1 | Lab-VDOM3 | VDOM3-EMAC3 | 192.168.50.3/28 |
Inside PC: 192.168.26.10.
LAN gateway: 192.168.26.254 on Inside, the VLAN 26 subinterface of port2 in Lab-VDOM1.
Lab-VDOM1: VDOM1-EMAC1, 192.168.50.1/28, MAC prefix 4e3a.
Lab-VDOM2: VDOM2-EMAC2, 192.168.50.2/28, MAC prefix 523a.
Lab-VDOM3: VDOM3-EMAC3, 192.168.50.3/28, MAC prefix 563a. All three EMAC interfaces share port1.
Shared uplink: FortiGate port1 connects to Cisco GigabitEthernet1/0/23.
Upstream gateway: 192.168.50.14/28 on the Cisco routed port. This is a physical Layer 3 interface, not a switched virtual interface (SVI).
#### Connectivity and MAC Address Verification
From the PC behind Lab-VDOM1, ping the upstream gateway. The VDOM needs an Inside-to-EMAC firewall policy and a route to the destination; the return path must also work.
```
PC 192.168.26.10: ping 192.168.50.14
```
On the upstream switch, check the Address Resolution Protocol (ARP) table for three different MAC addresses learned through the same port.
```
3750X# show ip arp | sec 192.168.50
192.168.50.1   4e3a.02ce.beb8   Gi1/0/23
192.168.50.2   523a.02ce.beb8   Gi1/0/23
192.168.50.3   563a.02ce.beb8   Gi1/0/23
```
The lab screenshots show that diagnose hardware deviceinfo nic can display EMAC interface details on this build, including Current_HWaddr and Permanent_HWaddr. I also checked the MAC address in the GUI by opening the interface. Diagnostic availability and GUI placement can vary by FortiOS build.
These are the three untagged EMAC interfaces. All use the same subnet.
<!-- img-text:2 -->
GUI screenshot (FortiGate-70G, VDOM: Global): Network > Interfaces. The port1 group is highlighted with a red box and arrow.

| Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|
| LAB_Fortiweb-VLAN64 (port5) | Physical Interface | 100.64.0.254/255.255.255.0 | PING, HTTPS, SSH, HTTP |
| port1 | Physical Interface | 0.0.0.0/0.0.0.0 | PING |
| VDOM1-EMAC1 | EMAC VLAN | 192.168.50.1/255.255.255.240 | PING |
| VDOM2-EMAC2 | EMAC VLAN | 192.168.50.2/255.255.255.240 | PING |
| VDOM3-EMAC3 | EMAC VLAN | 192.168.50.3/255.255.255.240 | PING |
<!-- /img-text:2 -->
I created the Inside VLAN subinterface on port2 and assigned it to Lab-VDOM1. It provides the LAN gateway for my inside PC.
<!-- img-text:3 -->
GUI screenshot (FortiGate-70G, VDOM: Global): Network > Interfaces. The port2 / Inside rows are highlighted with a red box and arrow.

| Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|
| LAB_Fortiweb-VLAN64 (port5) | Physical Interface | 100.64.0.254/255.255.255.0 | PING, HTTPS, SSH, HTTP |
| port1 | Physical Interface | 0.0.0.0/0.0.0.0 | PING |
| VDOM1-EMAC1 | EMAC VLAN | 192.168.50.1/255.255.255.240 | PING |
| VDOM2-EMAC2 | EMAC VLAN | 192.168.50.2/255.255.255.240 | PING |
| VDOM3-EMAC3 | EMAC VLAN | 192.168.50.3/255.255.255.240 | PING |
| port2 | Physical Interface | 0.0.0.0/0.0.0.0 | PING |
| Inside | VLAN | 192.168.26.254/255.255.255.0 | PING |
| port3 | Physical Interface | 0.0.0.0/0.0.0.0 | PING |
<!-- /img-text:3 -->
Lab-VDOM1 contains both the EMAC uplink and the Inside LAN interface.
<!-- img-text:4 -->
GUI screenshot (FortiGate-70G, VDOM: Lab-VDOM1): Network > Interfaces

| Group | Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|---|
| Physical Interface (4) | port1 (greyed) | Physical Interface | 0.0.0.0/0.0.0.0 | |
| | VDOM1-EMAC1 | EMAC VLAN | 192.168.50.1/255.255.255.240 | PING |
| | port2 (greyed) | Physical Interface | 0.0.0.0/0.0.0.0 | |
| | Inside | VLAN | 192.168.26.254/255.255.255.0 | PING |
| Tunnel Interface (1) | NAT interface (naf.Lab-VDOM1) | Tunnel Interface | 0.0.0.0/0.0.0.0 | |
<!-- /img-text:4 -->
On the upstream 3750X, GigabitEthernet1/0/23 connects to FortiGate port1 and provides the gateway for the EMAC interfaces. From the switch, I successfully pinged each EMAC interface.
<!-- img-text:5 -->
Cisco switch CLI (GigabitEthernet1/0/23 row highlighted with a green box and red arrow):
```
3750X-UP#sho ip int brie
Interface              IP-Address      OK? Method Status                Protocol
Vlan1                  unassigned      YES NVRAM  up                    up
Vlan20                 192.168.20.254  YES manual up                    up
Vlan23                 10.23.10.254    YES manual up                    up
Vlan33                 10.33.10.254    YES manual up                    up
Vlan62                 10.62.7.199     YES manual up                    up
Vlan71                 10.71.10.5      YES manual up                    up
FastEthernet0          10.31.35.141    YES NVRAM  up                    up
GigabitEthernet1/0/1   unassigned      YES unset  up                    up
GigabitEthernet1/0/2   unassigned      YES unset  up                    up
GigabitEthernet1/0/3   unassigned      YES unset  down                  down
GigabitEthernet1/0/4   unassigned      YES unset  down                  down
GigabitEthernet1/0/5   unassigned      YES unset  up                    up
GigabitEthernet1/0/6   unassigned      YES unset  up                    up
GigabitEthernet1/0/7   unassigned      YES unset  down                  down
GigabitEthernet1/0/8   unassigned      YES unset  down                  down
---omitted--- (Gi1/0/9 to Gi1/0/22: unassigned, YES unset, mix of up/up and down/down)
GigabitEthernet1/0/23  192.168.50.14   YES manual up                    up
GigabitEthernet1/0/24  unassigned      YES unset  down                  down
GigabitEthernet1/1/1   unassigned      YES unset  down                  down
GigabitEthernet1/1/2   unassigned      YES unset  down                  down
GigabitEthernet1/1/3   unassigned      YES unset  down                  down
GigabitEthernet1/1/4   unassigned      YES unset  down                  down
Te1/1/1                unassigned      YES unset  up                    up
Te1/1/2                unassigned      YES unset  down                  down
Loopback127            unassigned      YES unset  up                    up
```
<!-- /img-text:5 -->
<!-- img-text:6 -->
```
3750X-UP(config)#do ping 192.168.50.1
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 192.168.50.1, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/2/9 ms
3750X-UP(config)#do ping 192.168.50.2
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 192.168.50.2, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/1/1 ms
3750X-UP(config)#do ping 192.168.50.3
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 192.168.50.3, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/4/9 ms
```
<!-- /img-text:6 -->
The switch ARP table confirms that each EMAC IP address resolves to a different MAC address.
<!-- img-text:7 -->
```
3750X-UP(config)#do sho ip ar | sec 192.168.50
Internet  192.168.50.1            0   4e3a.02ce.beb8  ARPA   GigabitEthernet1/0/23
Internet  192.168.50.2            0   523a.02ce.beb8  ARPA   GigabitEthernet1/0/23
Internet  192.168.50.3            0   563a.02ce.beb8  ARPA   GigabitEthernet1/0/23
Internet  192.168.50.14           -   28c7.cef5.85c5  ARPA   GigabitEthernet1/0/23
```
<!-- /img-text:7 -->
On the FortiGate, get system arp shows the IP-to-MAC mappings learned in the selected VDOM. This table contains neighbor entries; it does not list the FortiGate’s own interface MAC addresses.
```
get system arp
```
<!-- img-text:8 -->
```
FortiGate-70G # config vdom

FortiGate-70G (vdom) # edit Lab-VDOM1
current vf=Lab-VDOM1:1

FortiGate-70G (Lab-VDOM1) # get system arp
Address           Age(min)   Hardware Addr      Interface
192.168.50.2      4          02:00:00:00:00:02 VDOM1-EMAC1
192.168.50.3      4          02:00:00:00:00:03 VDOM1-EMAC1
192.168.50.14     4          02:00:00:00:00:04 VDOM1-EMAC1
192.168.26.10     0          02:00:00:00:00:01 Inside

FortiGate-70G (Lab-VDOM1) # end
```
<!-- /img-text:8 -->
The following command displays the VDOM3-EMAC3 interface details in the lab screenshot. Compare its Current_HWaddr with the corresponding entry in the upstream switch ARP table.
```
diagnose hardware deviceinfo nic VDOM3-EMAC3
```
<!-- img-text:9 -->
```
FortiGate-70G (global) # diagnose hardware deviceinfo nic VDOM3-EMAC3
Description             EMacvlan Ethernet driver v1.0
System_Device_Name      VDOM3-EMAC3
Lower_Device_Name       port1
Current_HWaddr          02:00:00:00:00:03
Permanent_HWaddr        02:00:00:00:00:03
State                   up
Link                    up
npudev_oid              3
macvlan_id              2
vlan_id                 0
learn_mac               no
mode                    4
```
<!-- /img-text:9 -->
<!-- img-text:10 -->
```
FortiGate-70G (global) # diagnose hardware deviceinfo nic VDOM1-EMAC1
Description             EMacvlan Ethernet driver v1.0
System_Device_Name      VDOM1-EMAC1
Lower_Device_Name       port1
Current_HWaddr          02:00:00:00:00:05
Permanent_HWaddr        02:00:00:00:00:05
State                   up
Link                    up
npudev_oid              3
macvlan_id              0
vlan_id                 0
learn_mac               no
mode                    4

FortiGate-70G (global) # diagnose hardware deviceinfo nic VDOM2-EMAC2
Description             EMacvlan Ethernet driver v1.0
System_Device_Name      VDOM2-EMAC2
Lower_Device_Name       port1
Current_HWaddr          02:00:00:00:00:02
Permanent_HWaddr        02:00:00:00:00:02
State                   up
Link                    up
npudev_oid              3
macvlan_id              1
vlan_id                 0
learn_mac               no
mode                    4
```
<!-- /img-text:10 -->
In this lab, port2 and its conventional VLAN subinterface, Inside, use the same MAC address.
<!-- img-text:11 -->
```
FortiGate-70G (global) # diagnose hardware deviceinfo nic port2
Description     :FortiASIC NP7LITE Adapter
Driver Name     :FortiASIC Unified NPU Driver
Name            :np7lite_0
pid             :3
oid             :4
vid             :5
macid           :4
eif_id          :2
promiscous      :0
mtu             :1500
netdev oid      :4
dev-flags       :1003
dev-promis      :0
Current_HWaddr   02:00:00:00:00:06
Permanent_HWaddr 02:00:00:00:00:06
```
<!-- /img-text:11 -->
Inside carries an 802.1Q VLAN tag and uses its parent interface’s MAC address.
<!-- img-text:12 -->
GUI screenshot (FortiGate-70G): Network > Interfaces > Edit Interface (Inside)
- Name: Inside; Type: VLAN; VLAN protocol: 802.1Q; Interface: port2; VLAN ID: 26; Virtual domain: Lab-VDOM1; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.26.254/255.255.255.0
- Create address object matching subnet: enabled (Name: Inside address, Destination: 192.168.26.0/24)
- Secondary IP address: disabled
- Administrative Access IPv4: PING checked (HTTPS, HTTP, SSH, SNMP, FMG-Access, FTM, RADIUS Accounting, Security Fabric Connection, Speed Test, SCIM unchecked)
- Right panel: Status: Up; MAC address: 02:00:00:00:00:06 (highlighted with red box and arrow)
<!-- /img-text:12 -->
My inside PC successfully pinged 192.168.50.14 on the switch. Lab-VDOM1 has a default route, 0.0.0.0/0, via 192.168.50.14 and a firewall policy allowing traffic from Inside to the EMAC uplink. Because the gateway address is on the directly connected EMAC subnet, that particular ping uses the connected route. A return route to the PC subnet is required on the switch if the policy does not apply SNAT.
<!-- img-text:13 -->
Windows Command Prompt (Administrator) on the inside PC:
```
Ping statistics for 192.168.50.14:
    Packets: Sent = 4, Received = 0, Lost = 4 (100% loss),

C:\Users\Administrator>ping 192.168.50.14

Pinging 192.168.50.14 with 32 bytes of data:
Reply from 192.168.50.14: bytes=32 time=2ms TTL=254
Reply from 192.168.50.14: bytes=32 time=1ms TTL=254
Reply from 192.168.50.14: bytes=32 time=7ms TTL=254

Ping statistics for 192.168.50.14:
    Packets: Sent = 3, Received = 3, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 1ms, Maximum = 7ms, Average = 3ms
Control-C
^C
C:\Users\Administrator>
```
<!-- /img-text:13 -->
### Example 2 Tagged EMAC Interfaces with Separate Subnets
Fortinet describes this use case as one in which a network requires a unique MAC address for each VLAN interface even though the VLAN interfaces share the same physical port. In that situation, an EMAC VLAN interface is used in a manner similar to a conventional VLAN interface.
In this example, each EMAC interface has a VLAN ID configured with set vlanid, so it carries 802.1Q-tagged traffic. The key difference is that each EMAC interface has its own MAC address. Conventional VLAN subinterfaces typically share the parent interface's MAC address.
#### Tagged Lab Topology
FortiGate 70G parent interface: port1.
Lab-VDOM1: VDOM1-EMAC50, VLAN 50, 192.168.50.1/28.
Lab-VDOM2: VDOM2-EMAC51, VLAN 51, 192.168.51.1/28.
Lab-VDOM3: VDOM3-EMAC52, VLAN 52, 192.168.52.1/28.
<!-- img-text:14 -->
GUI screenshot: New Interface
- Name: VDOM1-EMAC1 (as shown in the screenshot)
- Alias: (empty)
- Type: EMAC VLAN
- Interface: port1
- VLAN ID: 50
- Virtual domain: Lab-VDOM1
- Role: LAN
<!-- /img-text:14 -->
Uplink: 802.1Q trunk carrying VLANs 50, 51 and 52.
Cisco GigabitEthernet1/0/23 operates as a trunk. SVIs Vlan50, Vlan51 and Vlan52 provide the gateways at 192.168.50.14, 192.168.51.14 and 192.168.52.14, respectively.
Each VLAN is a separate Layer 2 broadcast domain with its own IP subnet and gateway. Inter-subnet communication still depends on routing and policy. Separate VLANs do not, by themselves, prevent the upstream switch from routing between these networks.
#### Tagged FortiGate Configuration
Select EMAC VLAN as the interface type, assign the correct VDOM, and use port1 as the parent.
```
config global
config system interface
    edit VDOM1-EMAC50
        set vdom Lab-VDOM1
        set type emac-vlan
        set vlanid 50
        set interface port1
        set ip 192.168.50.1 255.255.255.240
        set allowaccess ping
    next
    # EMAC51 -> vlanid 51, 192.168.51.1 ;  EMAC52 -> vlanid 52, 192.168.52.1
end
end
```
#### Switch Trunk and SVI Configuration
```
vlan 50
vlan 51
vlan 52
!
interface Vlan50
 ip address 192.168.50.14 255.255.255.240
 no shutdown
!  (repeat for Vlan51 -> .51.14 and Vlan52 -> .52.14)
!
interface GigabitEthernet1/0/23
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 50,51,52
```
The following screenshot shows the tagged EMAC interfaces on port1, each with its own VLAN and subnet.
<!-- img-text:15 -->
GUI screenshot (FortiGate-70G, VDOM: Global): Network > Interfaces, Physical Interface (14). The port1 group is highlighted with a red box and arrow.

| Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|
| a | Physical Interface | 0.0.0.0/0.0.0.0 | |
| b | Physical Interface | 0.0.0.0/0.0.0.0 | |
| LAB_Fortiweb-VLAN64 (port5) | Physical Interface | 100.64.0.254/255.255.255.0 | PING, HTTPS, SSH, HTTP |
| port1 | Physical Interface | 0.0.0.0/0.0.0.0 | PING |
| VDOM1-EMAC50 | EMAC VLAN | 192.168.50.1/255.255.255.240 | PING |
| VDOM2-EMAC51 | EMAC VLAN | 192.168.51.1/255.255.255.240 | PING |
| VDOM3-EMAC52 | EMAC VLAN | 192.168.52.1/255.255.255.240 | PING |
| port2 | Physical Interface | 0.0.0.0/0.0.0.0 | PING |
| Inside | VLAN | 192.168.26.254/255.255.255.0 | PING |
| port3 | Physical Interface | 0.0.0.0/0.0.0.0 | PING |
| port4 | Physical Interface | 0.0.0.0/0.0.0.0 | PING, HTTPS, SSH, HTTP |
<!-- /img-text:15 -->
Three tagged EMAC interfaces on port1, one VLAN and subnet per VDOM.
The next screenshot shows the interfaces assigned to Lab-VDOM1.
<!-- img-text:16 -->
GUI screenshot (FortiGate-70G, VDOM: Lab-VDOM1): Network > Interfaces

| Group | Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|---|
| Physical Interface (4) | port1 (greyed) | Physical Interface | 0.0.0.0/0.0.0.0 | |
| | VDOM1-EMAC50 | EMAC VLAN | 192.168.50.1/255.255.255.240 | PING |
| | port2 (greyed) | Physical Interface | 0.0.0.0/0.0.0.0 | |
| | Inside | VLAN | 192.168.26.254/255.255.255.0 | PING |
| Tunnel Interface (1) | NAT interface (naf.Lab-VDOM1) | Tunnel Interface | 0.0.0.0/0.0.0.0 | |
<!-- /img-text:16 -->
VDOM1's assigned interfaces in the tagged setup.
#### Tagged Connectivity Verification
From the inside PC I pinged 192.168.50.14, the VLAN 50 gateway on the switch, to confirm the tagged path works end to end:
<!-- img-text:17 -->
GUI screenshot: forward traffic log view (log source: Memory)

| Date/Time | Source | Device | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|---|
| 2026/10/07 04:17:43 | 192.168.26.10 | WIN-290PL8AONI2 | 192.168.50.14 | PING | Accept (240 B / 240 B) | Permit-Inside-ANY (1) |
<!-- /img-text:17 -->
Inside PC reaching its VLAN gateway on the switch.
From the switch, I pinged each VDOM interface and checked the ARP table. Each tagged EMAC interface still has its own MAC address. In this lab, conventional VLAN subinterfaces on the same parent would use the parent’s MAC address.
<!-- img-text:18 -->
```
3750X-UP(config)#do sho ip arp | sec 192.168.5
Internet  192.168.50.1            0   4e3a.02ce.beb8  ARPA   Vlan50
Internet  192.168.50.14           -   28c7.cef5.85c5  ARPA   Vlan50
Internet  192.168.51.1            5   523a.02ce.beb8  ARPA   Vlan51
Internet  192.168.51.14           -   28c7.cef5.85c7  ARPA   Vlan51
Internet  192.168.52.1            5   563a.02ce.beb8  ARPA   Vlan52
Internet  192.168.52.14           -   28c7.cef5.85c8  ARPA   Vlan52
3750X-UP(config)#
```
<!-- /img-text:18 -->
<!-- img-text:19 -->
```
3750X-UP(config)#do ping 192.168.50.1
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 192.168.50.1, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/1/1 ms
3750X-UP(config)#do ping 192.168.51.1
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 192.168.51.1, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/3/9 ms
3750X-UP(config)#do ping 192.168.52.1
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 192.168.52.1, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/3/9 ms
```
<!-- /img-text:19 -->
Each tagged EMAC interface still has a distinct MAC in the switch's ARP table.
I repeated the test from the inside PC to 192.168.50.14 on the switch to verify the VLAN 50 path.
<!-- img-text:20 -->
GUI screenshot: forward traffic log view (log source: Memory); appears identical to image 17.

| Date/Time | Source | Device | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|---|
| 2026/10/07 04:17:43 | 192.168.26.10 | WIN-290PL8AONI2 | 192.168.50.14 | PING | Accept (240 B / 240 B) | Permit-Inside-ANY (1) |
<!-- /img-text:20 -->
Both examples provide a distinct MAC address for each EMAC interface on a shared parent. Untagged interfaces share a Layer 2 segment and use their MAC identities within that segment. Tagged interfaces use VLAN IDs to select the correct VLAN, while retaining distinct MAC addresses. Conventional VLAN subinterfaces in this lab use the parent MAC. Neither arrangement replaces routing or firewall policy enforcement.
### Example 3 EMAC Interfaces over NPU VDOM Links
In this scenario, I connected VDOMs inside the FortiGate over the NPU VDOM link, npu0_vlink, using EMAC interfaces instead of conventional VLAN subinterfaces.
The reason for using EMAC on this link is to avoid overlapping MAC addresses. Fortinet describes NPU VDOM links as peer-to-peer connections.
Fortinet recommends EMAC interfaces for a shared NPU VDOM-link design involving more than two VDOMs, to avoid overlapping MAC addresses on conventional VLAN subinterfaces.
EMAC gives each logical interface its own MAC address and avoids the shared-MAC limitation in that design.
NPU stands for Network Processing Unit. FortiGate network processors accelerate eligible sessions by handling packet forwarding in hardware after session setup on the CPU. An NPU VDOM link provides an internal path between VDOMs that can support hardware acceleration. Actual offload depends on the model, session characteristics and configuration; a successful ping alone does not prove that a session was offloaded.
#### Tagged EMAC Interfaces over the VDOM Link
I first created tagged EMAC subinterfaces npu0_vlink0.50 and npu0_vlink0.53 on npu0_vlink0, plus a tagged EMAC interface on npu0_vlink1. Each link uses matching VLAN IDs at its opposite endpoints.
<!-- img-text:21 -->
GUI screenshot (FortiGate-70G, VDOM: Global): Network > Interfaces, NPU VDOM links. The npu0_vlink0/npu0_vlink1 subtree is highlighted with a red box.

| Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|
| npu3_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu2_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu1_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu0_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu0_vlink1 | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| npu0_vlink1.50 | EMAC VLAN | 192.168.50.2/255.255.255.240 | PING |
| npu0_vlink0 | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| npu0_vlink0.50 | EMAC VLAN | 192.168.50.1/255.255.255.240 | PING |
<!-- /img-text:21 -->
<!-- img-text:22 -->
GUI screenshot: Network > Interfaces > Edit Interface (npu0_vlink1.50); red arrows point at Name, Virtual domain and IP/Netmask.
- Name: npu0_vlink1.50; Type: EMAC VLAN; Interface: npu0_vlink1; VLAN ID: 50
- Virtual domain: Lab-VDOM2; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.50.2/255.255.255.240
- Create address object matching subnet: off; Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
<!-- /img-text:22 -->
<!-- img-text:23 -->
GUI screenshot: Network > Interfaces > Edit Interface (npu0_vlink0.50); Type is boxed in red, red arrows point at Interface and IP/Netmask.
- Name: npu0_vlink0.50; Type: EMAC VLAN; Interface: npu0_vlink0; VLAN ID: 50
- Virtual domain: Lab-VDOM1; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.50.1/255.255.255.240
- Create address object matching subnet: off; Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
- Network > Security mode: off; Traffic Shaping > Outbound shaping profile: off
<!-- /img-text:23 -->
Tagged EMAC interfaces on the NPU link establish communication between VDOM1 and VDOM2.
The FortiGate rejected a second tagged subinterface with the same VLAN ID on npu0_vlink0. The combination of VLAN ID and underlying interface must be unique, including across VDOMs. The same VLAN ID can be used on the opposite endpoint, npu0_vlink1, because it is a different underlying interface.
<!-- img-text:24 -->
GUI screenshot: Network > Interfaces > New Interface
- Name: npu0_vlink0.51; Type: EMAC VLAN; Interface: npu0_vlink0
- VLAN ID: 50 (field outlined in red), with error text: "VLAN ID used by another VLAN switch"
- VRF ID: 0; Virtual domain: root; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.50.3/28
- Administrative Access IPv4: PING checked (others unchecked)
<!-- /img-text:24 -->
The FortiGate refuses a second sub-interface on npu0_vlink0 with a VLAN ID that's already in use.
To create a separate link between VDOM1 and VDOM3, I used a different VLAN ID and configured the corresponding interface at the opposite endpoint.
<!-- img-text:25 -->
GUI screenshot: Network > Interfaces > New Interface; red arrows point at Name, Type, Interface and IP/Netmask, VLAN ID boxed in red.
- Name: npu0_vlink0.51; Type: EMAC VLAN; Interface: npu0_vlink0; VLAN ID: 51
- Virtual domain: Lab-VDOM1; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.51.1/28
- Create address object matching subnet: off; Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
<!-- /img-text:25 -->
<!-- img-text:26 -->
GUI screenshot: Network > Interfaces > New Interface; red arrows point at Name, Type, Interface and IP/Netmask, VLAN ID and Virtual domain boxed in red.
- Name: npu0_vlink1.51; Type: EMAC VLAN; Interface: npu0_vlink1; VLAN ID: 51
- Virtual domain: Lab-VDOM3; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.51.2/28
- Create address object matching subnet: off; Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
<!-- /img-text:26 -->
<!-- img-text:27 -->
GUI screenshot (FortiGate-70G, VDOM: Lab-VDOM1): Network > Interfaces

| Group | Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|---|
| NPU VDOM Link Interface (3) | npu0_vlink0 (greyed) | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| | npu0_vlink0.51 | EMAC VLAN | 192.168.51.1/255.255.255.240 | PING |
| | npu0_vlink0.50 | EMAC VLAN | 192.168.50.1/255.255.255.240 | PING |
| Physical Interface (2) | port2 (greyed) | Physical Interface | 0.0.0.0/0.0.0.0 | |
| | Inside | VLAN | 192.168.26.254/255.255.255.0 | PING |
| Tunnel Interface (1) | NAT interface (naf.Lab-VDOM1) | Tunnel Interface | 0.0.0.0/0.0.0.0 | |
<!-- /img-text:27 -->
A second VDOM-link, this time between VDOM1 and VDOM3, on a different VLAN.
With both links configured, I could ping the VDOM2 and VDOM3 interlink addresses from Lab-VDOM1.
<!-- img-text:28 -->
GUI CLI Console (1):
```
FortiGate-70G # config vdom

FortiGate-70G (vdom) # edit Lab-VDOM1
current vf=Lab-VDOM1:1

FortiGate-70G (Lab-VDOM1) # execute ping 192.168.50.2
PING 192.168.50.2 (192.168.50.2): 56 data bytes
64 bytes from 192.168.50.2: icmp_seq=0 ttl=255 time=0.1 ms
64 bytes from 192.168.50.2: icmp_seq=1 ttl=255 time=0.0 ms
64 bytes from 192.168.50.2: icmp_seq=2 ttl=255 time=0.0 ms
^C
--- 192.168.50.2 ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 0.0/0.0/0.1 ms

FortiGate-70G (Lab-VDOM1) # execute ping 192.168.51.2
PING 192.168.51.2 (192.168.51.2): 56 data bytes
64 bytes from 192.168.51.2: icmp_seq=0 ttl=255 time=0.1 ms
64 bytes from 192.168.51.2: icmp_seq=1 ttl=255 time=0.0 ms
64 bytes from 192.168.51.2: icmp_seq=2 ttl=255 time=0.1 ms
64 bytes from 192.168.51.2: icmp_seq=3 ttl=255 time=0.1 ms
64 bytes from 192.168.51.2: icmp_seq=4 ttl=255 time=0.0 ms

--- 192.168.51.2 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 0.0/0.0/0.1 ms

FortiGate-70G (Lab-VDOM1) #
```
<!-- /img-text:28 -->
<!-- img-text:29 -->
GUI screenshot (FortiGate-70G, VDOM: Lab-VDOM2): Network > Interfaces

| Group | Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|---|
| NPU VDOM Link Interface (2) | npu0_vlink1 (greyed) | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| | npu0_vlink1.50 | EMAC VLAN | 192.168.50.2/255.255.255.240 | PING |
| Tunnel Interface (1) | NAT interface (naf.Lab-VDOM2) | Tunnel Interface | 0.0.0.0/0.0.0.0 | |
<!-- /img-text:29 -->
<!-- img-text:30 -->
GUI screenshot (FortiGate-70G, VDOM: Lab-VDOM3): Network > Interfaces

| Group | Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|---|
| NPU VDOM Link Interface (2) | npu0_vlink1 (greyed) | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| | npu0_vlink1.51 | EMAC VLAN | 192.168.51.2/255.255.255.240 | PING |
| Physical Interface (2) | port2 (greyed) | Physical Interface | 0.0.0.0/0.0.0.0 | |
| | Inside-VLAN27 | VLAN | 192.168.27.254/255.255.255.0 | PING |
| Tunnel Interface (1) | NAT interface (naf.Lab-VDOM3) | Tunnel Interface | 0.0.0.0/0.0.0.0 | |
<!-- /img-text:30 -->
Lab-VDOM1 pinging both the VDOM2 and VDOM3 interlink addresses.
#### End to End Routing Test
I then pinged a PC inside VDOM3. VDOM1 needs a route to the PC subnet through the VDOM3 address at the far end of the link, and VDOM3 needs a return route toward VDOM1. The participating VDOMs also need firewall policies that permit the transit traffic.
<!-- img-text:31 -->
GUI screenshot (FortiGate-70G, VDOM: Lab-VDOM1): Network > Static Routes

| Destination | Gateway IP | Interface | Status | Comments |
|---|---|---|---|---|
| 192.168.27.0/24 | 192.168.51.2 | npu1_vlink0.51 (as shown; other screenshots name this interface npu0_vlink0.51) | Enabled | |
<!-- /img-text:31 -->
<!-- img-text:32 -->
GUI screenshot (FortiGate-70G, VDOM: Lab-VDOM3): Network > Static Routes

| Destination | Gateway IP | Interface | Status | Comments |
|---|---|---|---|---|
| 192.168.26.0/24 | 192.168.51.1 | npu1_vlink1.51 (as shown; other screenshots name this interface npu0_vlink1.51) | Enabled | |
<!-- /img-text:32 -->
<!-- img-text:33 -->
Windows Command Prompt (Administrator) on VM "Windows-inside_FV":
```
   Connection-specific DNS Suffix  . :
   Link-local IPv6 Address . . . . . : fe80::cc40:18fe:874:a471%11
   IPv4 Address. . . . . . . . . . . : 192.168.26.10
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.26.254

C:\Users\Administrator>ping 192.168.27.10

Pinging 192.168.27.10 with 32 bytes of data:
Reply from 192.168.27.10: bytes=32 time<1ms TTL=126
Reply from 192.168.27.10: bytes=32 time=3ms TTL=126

Ping statistics for 192.168.27.10:
    Packets: Sent = 2, Received = 2, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 3ms, Average = 1ms
Control-C
```
<!-- /img-text:33 -->
Routing across the VDOM-link — each side points its next hop at the other end of the link.
#### Untagged EMAC Interfaces over the VDOM Link
I next tested the NPU VDOM link with untagged EMAC interfaces by leaving the VLAN ID unset.
<!-- img-text:34 -->
GUI screenshot: Network > Interfaces > New Interface; red arrows point at Type, Virtual domain and IP/Netmask, Interface and VLAN ID boxed in red.
- Name: npu0_vlink50.1; Type: EMAC VLAN; Interface: npu0_vlink0; VLAN ID: 0
- Virtual domain: Lab-VDOM1; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.50.1/28
- Create address object matching subnet: off; Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
<!-- /img-text:34 -->
<!-- img-text:35 -->
GUI screenshot: Network > Interfaces > New Interface; red arrows point at Type, Interface and IP/Netmask, VLAN ID and Virtual domain boxed in red.
- Name: npu0_vlink50.2; Type: EMAC VLAN; Interface: npu0_vlink1; VLAN ID: 0
- Virtual domain: Lab-VDOM2; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.50.2/28
- Create address object matching subnet: off; Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
<!-- /img-text:35 -->
<!-- img-text:36 -->
GUI screenshot: Network > Interfaces > New Interface; red arrows point at Interface, Virtual domain and IP/Netmask, Type and VLAN ID boxed in red.
- Name: npu0_vlink50.3; Type: EMAC VLAN; Interface: npu0_vlink0; VLAN ID: 0
- Virtual domain: Lab-VDOM3; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.50.3/28
- Create address object matching subnet: off; Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
<!-- /img-text:36 -->
<!-- img-text:37 -->
GUI screenshot (FortiGate 70G): Network > Interfaces, NPU VDOM links. The EMAC VLAN rows under npu0_vlink1/npu0_vlink0 are highlighted with a red box.

| Name | Type | IP/Netmask | Administrative access |
|---|---|---|---|
| npu4_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu3_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu2_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu1_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu0_vlink | NPU VDOM Link | 0.0.0.0/0.0.0.0 | |
| npu0_vlink1 | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| npu0_vlink50.2 | EMAC VLAN | 192.168.50.2/255.255.255.240 | PING |
| npu0_vlink0 | NPU VDOM Link Interface | 0.0.0.0/0.0.0.0 | |
| npu0_vlink50.3 | EMAC VLAN | 192.168.50.3/255.255.255.240 | PING |
| npu0_vlink50.1 | EMAC VLAN | 192.168.50.1/255.255.255.240 | PING |
<!-- /img-text:37 -->
Creating untagged EMAC sub-interfaces on the NPU VDOM-link.
The untagged EMAC interfaces can share the same IP subnet, provided each uses a distinct IP address. Their unique MAC addresses identify the interfaces on the shared Layer 2 segment; they do not create separate broadcast domains or automatically isolate the VDOMs.
<!-- img-text:38 -->
GUI CLI Console (1), VDOM: Lab-VDOM1:
```
FortiGate-70G # config vdom

FortiGate-70G (vdom) # edit Lab-VDOM1
current vf=Lab-VDOM1:1

FortiGate-70G (Lab-VDOM1) # execute ping 192.168.50.2
PING 192.168.50.2 (192.168.50.2): 56 data bytes
64 bytes from 192.168.50.2: icmp_seq=0 ttl=255 time=0.2 ms
64 bytes from 192.168.50.2: icmp_seq=1 ttl=255 time=0.1 ms
64 bytes from 192.168.50.2: icmp_seq=2 ttl=255 time=0.0 ms
64 bytes from 192.168.50.2: icmp_seq=3 ttl=255 time=0.1 ms
^C
--- 192.168.50.2 ping statistics ---
4 packets transmitted, 4 packets received, 0% packet loss
round-trip min/avg/max = 0.0/0.1/0.2 ms

FortiGate-70G (Lab-VDOM1) # execute ping 192.168.50.3
PING 192.168.50.3 (192.168.50.3): 56 data bytes
64 bytes from 192.168.50.3: icmp_seq=0 ttl=255 time=0.1 ms
64 bytes from 192.168.50.3: icmp_seq=1 ttl=255 time=0.0 ms
64 bytes from 192.168.50.3: icmp_seq=2 ttl=255 time=0.0 ms
64 bytes from 192.168.50.3: icmp_seq=3 ttl=255 time=0.0 ms
64 bytes from 192.168.50.3: icmp_seq=4 ttl=255 time=0.0 ms

--- 192.168.50.3 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 0.0/0.0/0.1 ms

FortiGate-70G (Lab-VDOM1) #
```
<!-- /img-text:38 -->
Untagged EMAC sub-interfaces sharing one subnet range on the vlink.
EMAC supports a shared NPU VDOM-link design involving more than two VDOMs without the overlapping MAC addresses associated with conventional VLAN subinterfaces. In my tagged design, separate VDOM pairs use different VLANs, with matching tags across each link and a unique VLAN ID and parent-interface pair. In the untagged design, the interfaces share a subnet and retain distinct MAC identities. Routing and firewall policies control communication in both cases.

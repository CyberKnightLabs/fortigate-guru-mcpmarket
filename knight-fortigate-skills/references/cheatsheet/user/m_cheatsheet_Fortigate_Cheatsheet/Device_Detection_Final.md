---
topic: "Device_Detection_Final"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Device_Detection_Final

FortiGate Device Detection and IP Ban Lab Notes
## How Device Detection Works
Device detection passively identifies devices from interface traffic without an endpoint agent. Enable it separately on each interface.
Records can include MAC and IP addresses, OS, hostname, username, endpoint tags, interface and last-seen time. Available fields depend on observed traffic and integrations. Active scanning is not available in FortiOS 7.0 and later.
The identification daemon is cid (Client Identification) in FortiOS 7.2 and later; older releases used src-vis.
Use detection on directly connected LAN and DMZ networks. WAN traffic may not expose enough information to identify remote devices. It is not recommended to enable this feature on 'Wi-Fi' or 'Guest-WIFI' interfaces that serve numerous clients, as the database size will grow exponentially.
## Enable Detection on the Inside Interface
<!-- img-text:1 -->
GUI screenshot: Network > Interfaces > Edit Interface (Inside).
- Name: Inside; Type: VLAN; VLAN protocol: 802.1Q; Interface: port2; VLAN ID: 26; VRF ID: 0; Virtual domain: Lab-VDOM1; Role: LAN
- Addressing mode: Manual; IP/Netmask: 192.168.26.254/255.255.255.0
- Create address object matching subnet: enabled (Name: Inside address, Destination: 192.168.26.0/24); Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
- DHCP Server: off
- Network > Device detection: enabled (highlighted with a red box and arrow)
<!-- /img-text:1 -->
I enabled detection on Inside, where my source PC connects. In Network > Interfaces, edit Inside and enable Device detection, or use:
<!-- img-text:2 -->
GUI screenshot: Network > Interfaces > New Interface with Role set to WAN.
- Type: VLAN; VLAN protocol: 802.1Q; Interface: empty; VLAN ID: 0; VRF ID: 0; Virtual domain: Lab-VDOM1; Role: WAN
- Estimated bandwidth: 0 kbps Upstream, 0 kbps Downstream
- Addressing mode: Manual; IP/Netmask: 0.0.0.0/0.0.0.0; Secondary IP address: off
- Administrative Access IPv4: all unchecked
- Traffic Shaping: Outbound shaping profile off, Outbound bandwidth off
- No Network / Device detection section is visible.
<!-- /img-text:2 -->
```
config system interface
    edit Inside
        set device-identification enable
    next
end
```
In multi-VDOM mode, run the configuration where Inside is visible.
As you can see the device detection doesn’t appear when I select WAN for the role.
## Find the Asset Inventory
Menu names vary by release and dashboard template. FortiOS 7.4 combined the Device Inventory widget and Asset Identity Center. In this lab, I used:
Security Fabric > Asset Identity Center.
Dashboard > Asset Inventory Monitor.
Asset groups records by device; Identity groups them by user. I selected Lab-VDOM1 to view the PC on Inside. The VDOM and time filter affect the displayed records.
<!-- img-text:3 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Security Fabric > Asset Identity Center, view Asset, time filter 1 week.

| Device | Software OS | IP Address | User | FortiClient User | Vulnerabilities | Status | Endpoint Tags |
|---|---|---|---|---|---|---|---|
| WIN-290PL8AONI2 | Windows | 192.168.26.10 | | | 0 | Offline | |
<!-- /img-text:3 -->
Figure 1. The source Windows PC appears in Asset Identity Center with address 192.168.26.10.
<!-- img-text:4 -->
GUI screenshot (FortiGate-70G, browser URL https://10.71.10.82/system/dashboard/67?vdom=Lab-VDOM1): VDOM Lab-VDOM1 > Dashboard > Asset Inventory Monitor, "Assets" view, Asset tab, time filter 1 week.

| Device | Software OS | IP Address | User | FortiClient User | Vulnerabilities | Status | Endpoint Tags |
|---|---|---|---|---|---|---|---|
| WIN-290PL8AONI2 | Windows | 192.168.26.10 | | | 0 | Offline | |
<!-- /img-text:4 -->
Figure 2. The same PC appears in Dashboard > Asset Inventory Monitor.
Use diagnose user device list to inspect learned MAC addresses, attributes, interfaces and last-seen data. It can also show each attribute’s source, such as ARP or DHCP, and confidence.
## Read the Asset Details
My PC appears as 192.168.26.10 on Inside, with MAC 02:00:00:00:00:01 and hardware vendor VMware. Asset Details also shows last-seen time, status and available actions.
Online and Offline reflect observed activity, not permission to communicate. An idle host may appear Offline, while a banned host may still appear Online. The retention timer controls how long inactive records remain.
This endpoint has FortiView, Vulnerabilities and Logs tabs. Available tabs depend on the endpoint and connection type.
### FortiView
FortiView groups traffic by application, destination and policy using the selected source and time range. An empty tab does not necessarily mean detection failed. With FortiGate and now selected, this lab view shows current session information.
### Why Applications Was Empty
Applications was empty even though Destinations showed 192.168.27.10 as ICMP/8 and Policies showed Permit-Inside-ANY (1), from Inside to npu0_vlink50.1. FortiGate was seeing the ping; its application view was excluding the unscanned traffic.
<!-- img-text:5 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Dashboard > Asset Inventory Monitor > Asset Details - WIN-290PL8AONI2.
- MAC Address: 02:00:00:00:00:01; IP Address: 192.168.26.10; Interface: Inside; Last Seen: 2026/10/12 02:31:21; Status: offline; Hardware: VMware
- Buttons: Create, Quarantine
- Tab FortiView > Applications (selected), From: WIN-290PL8AONI2, FortiGate, now
- Columns: Application, Category, Risk, Bytes, Sessions, Bandwidth
- Result: "No results"
<!-- /img-text:5 -->
Figure 3. Before the change, Applications shows no results.
<!-- img-text:6 -->
GUI screenshot (FortiGate-70G): Asset Details - WIN-290PL8AONI2 (same details as above: MAC 02:00:00:00:00:01, IP 192.168.26.10, Interface Inside, Status offline), tab FortiView > Destinations, From: WIN-290PL8AONI2, FortiGate, now.

| Destination Address | Application | Bytes | Sessions | Bandwidth |
|---|---|---|---|---|
| 192.168.27.10 | ICMP/8 | 7.74 kB | 1 | 464 bps |
<!-- /img-text:6 -->
Figure 4. Destinations already shows ICMP/8 traffic to the PC in VDOM3.
<!-- img-text:7 -->
GUI screenshot (FortiGate-70G): Asset Details - WIN-290PL8AONI2 (MAC 02:00:00:00:00:01, IP 192.168.26.10, Interface Inside, Last Seen 2026/10/12 02:31:21, Status offline), tab FortiView > Policies, From: WIN-290PL8AONI2, FortiGate, now.

| Policy | Policy Type | Source Interface | Destination Interface | Bytes | Sessions | Bandwidth |
|---|---|---|---|---|---|---|
| Permit-Inside-ANY (1) | Firewall | Inside | npu0_vlink50.1 | 8.94 kB | 1 | 480 bps |
<!-- /img-text:7 -->
Figure 5. Policies already shows the session through Permit-Inside-ANY (1).
### Display Unscanned Applications
I enabled the following setting and refreshed Applications while the ping was running:
```
config log gui-display
    set fortiview-unscanned-apps enable
end
```
FortiGate already saw the ping in Destinations and Policies, but Applications hid it because Application Control had not classified it. This command makes that traffic visible.
Unscanned traffic is hidden from FortiView application charts by default. This command makes it visible; it does not enable Application Control, inspect packets or allow blocked traffic. Traffic can appear under a basic protocol label rather than a detected application name.
<!-- img-text:8 -->
GUI screenshot (FortiGate-70G): Asset Details - WIN-290PL8AONI2 (MAC 02:00:00:00:00:01, IP 192.168.26.10, Interface Inside, Last Seen 2026/10/12 02:31:21, Status offline, Hardware VMware), tab FortiView > Applications, From: WIN-290PL8AONI2, FortiGate, now.

| Application | Category | Risk | Bytes | Sessions | Bandwidth |
|---|---|---|---|---|---|
| ICMP/8 | | | 20.1 kB | 1 | 464 bps |
<!-- /img-text:8 -->
.
Figure 6. After enabling unscanned applications, the ping appears as ICMP/8.
To hide unscanned entries again, use set fortiview-unscanned-apps disable under the same configuration section. This reverses the display change only.
### Vulnerabilities
Device detection identifies endpoints; it does not scan them for vulnerabilities. The Vulnerabilities tab receives information from FortiClient and IoT/OT services.
FortiClient vulnerability data comes through Endpoint Management Server (EMS). It requires endpoint scanning and reporting plus EMS integration with FortiGate. “Not a FortiClient endpoint” means this PC is not represented as a managed endpoint in that view.
IoT (Internet of Things) and OT (operational technology) vulnerability data require supported identification and the applicable FortiGuard service. The 7.6.6 guide lists an Attack Surface Security Rating license, LAN detection and an application control policy among the IoT view requirements.
Zero displayed vulnerabilities does not prove the PC is safe; the relevant reporting sources may be absent. Basic detection needs no agent, while vulnerability reporting needs the appropriate integration.
FortiClient reports to EMS, which shares endpoint information with FortiGate. Direct FortiClient registration to FortiGate was removed in 6.2.
### Logs
Logs shows Forward Traffic and applicable Zero Trust Network Access (ZTNA) traffic. My records include pings to 192.168.27.10 and TCP/8089 sessions, with source, destination, result and policy. The port alone does not identify an application.
<!-- img-text:9 -->
GUI screenshot: Asset Details - WIN-290PL8AONI2 (MAC 02:00:00:00:00:01, IP 192.168.26.10, Interface Inside, Last Seen 2026/10/11 23:51:16, Status offline), tab Logs > Forward Traffic, source Memory.

| Date/Time | Source | Device | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|---|
| 2026/10/08 11:46:04 | 192.168.26.10 | WIN-290PL8AONI2 | 192.168.27.10 | PING | Accept (240 B / 120 B) | Permit-Inside-ANY (1) |
| 2026/10/08 11:18:47 | 192.168.26.10 | WIN-290PL8AONI2 | 192.168.27.10 | PING | Accept (120 B / 120 B) | Permit-Inside-ANY (1) |
| 2026/10/07 05:37:20 | 192.168.26.10 | WIN-290PL8AONI2 | 192.168.27.10 | PING | Accept (480 B / 240 B) | Permit-Inside-ANY (1) |
| 2026/10/07 04:32:35 | 192.168.26.10 | WIN-290PL8AONI2 | 10.71.10.63 | tcp/8089 | Accept (156 B / 0 B) | Permit-Inside-ANY (1) |
| 2026/10/07 04:32:10 | 192.168.26.10 | WIN-290PL8AONI2 | 10.71.10.63 | tcp/8089 | Accept (156 B / 0 B) | Permit-Inside-ANY (1) |
| 2026/10/07 04:31:53 | 192.168.26.10 | WIN-290PL8AONI2 | 10.71.10.201 | tcp/8089 | Accept (156 B / 0 B) | Permit-Inside-ANY (1) |
| 2026/10/07 04:31:43 | 192.168.26.10 | WIN-290PL8AONI2 | 10.71.10.63 | tcp/8089 | Accept (156 B / 0 B) | Permit-Inside-ANY (1) |
| 2026/10/07 04:31:18 | 192.168.26.10 | WIN-290PL8AONI2 | 10.71.10.63 | tcp/8089 | Accept (156 B / 0 B) | Permit-Inside-ANY (1) |
| ---omitted--- | | | | | | |
<!-- /img-text:9 -->
Figure 7. Asset Details > Logs shows accepted PING traffic from 192.168.26.10 to 192.168.27.10 before the later ban test.
## Create Firewall Objects from an Asset
Create provides shortcuts for making a firewall address or starting a policy from the selected asset.
An address can match an IP or MAC. MAC-based source matching can follow an IP change when FortiGate sees the endpoint’s MAC.
Review the source object, interfaces, destination, services and action before saving a policy created from the asset.
MAC matching is suitable for directly connected clients. Across a routed hop, FortiGate normally sees the router’s MAC rather than the remote endpoint’s.
<!-- img-text:10 -->
GUI screenshot: Asset Details - WIN-290PL8AONI2 (MAC 02:00:00:00:00:01, IP 192.168.26.10, Interface Inside, Last Seen 2026/10/11 23:51:16, Status offline). The Create menu is open with entries "Firewall Address" and "Firewall Policy" (each with a submenu arrow). Vulnerabilities tab, FortiClient sub-tab (IoT/OT also shown), message: "Not a FortiClient endpoint."
<!-- /img-text:10 -->
Figure 8. The Create menu offers Firewall Address and Firewall Policy actions.
## Host Quarantine and IP Bans
Quarantine Host and Ban IP use different target identities and enforcement mechanisms.
<!-- img-text:11 -->
GUI screenshot: Asset Details - WIN-290PL8AONI2 (MAC 02:00:00:00:00:01, IP 192.168.26.10, Interface Inside, Last Seen 2026/10/11 23:51:16, Status offline). The Quarantine menu is open with entries "Quarantine Host" and "Ban IP". Vulnerabilities > FortiClient view shows "Not a FortiClient endpoint."
<!-- /img-text:11 -->
Figure 9. Quarantine Host and Ban IP are separate actions in Asset Details.
### Quarantine Host
Quarantine Host targets the learned MAC identity, which can remain the same when the IP changes. Enforcement depends on the supported access infrastructure.
Fortinet documents host quarantine through managed FortiSwitch or FortiAP infrastructure. FortiSwitch can use a quarantine VLAN or redirection. Inspect entries under config user quarantine and release them through the GUI or configuration. This lab tests Ban IP.
### Ban IP
Ban IP blocks a source address through the banned-IP list, even if its firewall policy would allow traffic. The ban ends at expiry or manual removal. A new IP may no longer match the ban. IPS and DoS protection can also create entries.
Use these commands in the traffic’s VDOM on FortiOS 7.2 and later. The add example bans the address for 60 seconds; my GUI ban duration is not shown.
```
diagnose user banned-ip list
diagnose user banned-ip add src4 192.168.26.10 60 admin
diagnose user banned-ip delete src4 192.168.26.10
```
FortiOS 7.0 and earlier use diagnose user quarantine for IP bans. This operational command is separate from MAC-based config user quarantine.
A MAC quarantine and an IP ban are separate controls. Online status and vulnerability counts do not indicate whether an IP ban is active.
## IP Ban Test between VDOM1 and VDOM3
Before pinging 192.168.27.10 in Lab-VDOM3, I banned 192.168.26.10, my source PC in Lab-VDOM1. I banned the source address, not the destination.
### Denied Traffic from the Banned Source
Forward Traffic shows the ping from 192.168.26.10 to 192.168.27.10 as Deny, and the source tooltip shows Banned. Permit-Inside-ANY (1) is still listed, but the IP ban blocks forwarding despite that policy. Older accepted entries predate this test.
<!-- img-text:12 -->
GUI screenshot (FortiGate-70G, v7.6.6, browser URL https://10.71.10.82/log/view/traffic/forward?vdom=Lab-VDOM1): VDOM Lab-VDOM1 > Log & Report > Forward Traffic, source Memory, 1 - 199 / 199 entries. Device column shows WIN-290PL8AONI2 with a red ban icon.

| Date/Time | Source | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|
| 2026/10/12 02:20:50 | 192.168.26.10 | 192.168.27.10 | PING | Deny | Permit-Inside-ANY (1) |
| 2026/10/12 02:20:45 | 192.168.26.10 | [hidden by tooltip] | [hidden by tooltip] | Deny | Permit-Inside-ANY (1) |
| 2026/10/08 11:46:04 | 192.168.26.10 | [hidden by tooltip] | [hidden by tooltip] | Accept (240 B / 120 B) | Permit-Inside-ANY (1) |
| ---omitted--- | | | | | |
| 2026/10/07 04:30:00 | 192.168.26.10 | 10.71.10.63 | tcp/8089 | Accept (156 B / 0 B) | Permit-Inside-ANY (1) |
| 2026/10/07 04:28:43 | 192.168.26.10 | 10.71.10.201 | tcp/8089 | Accept (156 B / 0 B) | Permit-Inside-ANY (1) |
| 2026/10/07 04:27:25 | 192.168.26.10 | 10.71.10.63 | tcp/8089 | Accept (156 B / 0 B) | Permit-Inside-ANY (1) |

Source tooltip for 192.168.26.10, badge "Banned": Detected Device WIN-290PL8AONI2; Status Offline; Hostname WIN-290PL8AONI2; Last Seen 2026/10/12 01:51:20; MAC Address 02:00:00:00:00:01; IP Address 192.168.26.10; Interface Inside; Hardware VMware; OS Windows / 10/11/2016; FortiGate FortiGate-70G. Buttons: Asset Details, Create, Quarantine.
<!-- /img-text:12 -->
Figure 10. The banned source PC attempts to ping the VDOM3 PC; the latest traffic result is Deny.
### An Online Asset Can Still Be Banned
The source PC is Online in Asset Inventory Monitor while its ban indicator remains visible. Recent observation does not mean traffic is allowed. The earlier Offline tooltip reflects a different observation time.
<!-- img-text:13 -->
GUI screenshot (FortiGate-70G): VDOM Lab-VDOM1 > Dashboard > Asset Inventory Monitor, "Assets", Asset tab, time filter Latest.

| Device | Software OS | IP Address | User | FortiClient User | Vulnerabilities | Status | Endpoint Tags |
|---|---|---|---|---|---|---|---|
| WIN-290PL8AONI2 (red ban icon, highlighted) | Windows | 192.168.26.10 | | | 0 | Online | |
<!-- /img-text:13 -->
Figure 11. The source asset is Online while its IP ban indicator remains visible.
### Remove the IP Ban
Open Asset Details for 192.168.26.10 and choose Quarantine > Remove IP Ban. This releases the IP ban without deleting the asset or changing its firewall policy.
<!-- img-text:14 -->
GUI screenshot (FortiGate-70G, v7.6.6, browser URL https://10.71.10.82/system/dashboard/67?vdom=Lab-VDOM1): Dashboard > Asset Inventory Monitor > Asset Details - WIN-290PL8AONI2 (device name shown with red ban icon).
- MAC Address: 02:00:00:00:00:01; IP Address: 192.168.26.10; Interface: Inside; Last Seen: 2026/10/12 02:21:15; Status: online; Hardware: VMware
- Buttons: Create, Quarantine, Packet capture. Quarantine menu open with "Quarantine Host" and "Remove IP Ban".
- FortiView > Applications, From: WIN-290PL8AONI2, FortiGate Cloud, 1 hour: "No results"
<!-- /img-text:14 -->
Figure 12. Asset Details exposes Remove IP Ban for the banned address.
The screenshot shows the removal option, After removing the ban, repeat the ping and check a new log entry. Routes, a return path and firewall policies must still allow it.
## Clear or Disable the Device Database
Clearing the device database removes learned records, not IP bans.
To clear the learned device records:
```
diagnose user device clear
```
Enabled detection learns devices again from new traffic. To stop detection on Inside:
```
config system interface
    edit Inside
        set device-identification disable
    next
end
```
Inactive records expire after 28 days by default. The per-VDOM setting accepts 1–365 days:
```
config system settings
    set discovered-device-timeout 28
end
```
Managed FortiSwitches can still supply records. Fortinet’s cleanup procedure disables network-monitoring under config switch-controller network-monitor-settings and sets update-user-device to lldp under config switch-controller global. LLDP updates remain possible. These managed-switch settings were not used in this standalone lab.

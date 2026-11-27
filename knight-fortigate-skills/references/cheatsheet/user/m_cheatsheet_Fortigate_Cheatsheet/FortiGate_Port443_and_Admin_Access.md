---
topic: "FortiGate-Port443-and-Admin-Access"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate-Port443-and-Admin-Access

The Admin GUI and IPsec Fight Over Port 443
Why the WAN management page stops loading after you bring up an IPsec VPN, how to fix it, and how to reach and lock down management on the WAN
Lab notes — FortiWiFi-40F, FortiOS 7.6.8.
The symptom
Once the IPsec dialup VPN was running on the WAN, I could ping the public IP but the admin GUI would not open on it over HTTPS — the browser just hung and returned nothing. The VPN itself worked fine the whole time. Moving the admin port to 8443 got the GUI back, which is the clue: something else was already holding 443.
Why it happens
On FortiOS 7.6.1 and later, the IKE-over-TCP port (ike-tcp-port) defaults to 443 — the same port the admin GUI uses (admin-sport, also 443). When a tunnel's local gateway is on the WAN and its Transport is set to Auto, the FortiGate opens an IKE-over-TCP listener on that interface. In Fortinet's own words: traffic arriving on TCP 443 on that interface is handled by the IKE daemon, not the HTTPS daemon. So the VPN process answers on 443 and the GUI gets nothing.
Nothing stops you from having both services set to 443 at the same time — and that is the whole problem. Set Transport to UDP and no TCP listener opens, so 443 stays free for the GUI.
<!-- img-text:1 -->
GUI screenshot: browser at https://203.0.113.14/login ("Not secure") showing the FortiGate admin login page with Username and Password fields and a Login button.
<!-- /img-text:1 -->
With the two services on different ports, the admin GUI opens normally on the WAN public IP over 443.
The fix
Keep the two services on different ports.
```
config vdom
  edit Lab-VDOM1
    config system settings
        set ike-tcp-port 8443
    end
  end
```
<!-- img-text:2 -->
GUI screenshot (FortiWiFi-40F, VDOM: Global): System > Settings (System Settings).
- Host name: FortiWiFi-40F
- System Time: Current system time 2026/11/14 07:00:07; Time zone (UTC-8:00) US/Pacific; Set Time NTP; Select server FortiGuard; Sync interval 60 Minutes (1 - 1440); Setup device as local NTP server: on; Listen on Interfaces: fortilink
- Administration Settings: HTTP port 80; Redirect to HTTPS: on; HTTPS port: 8443 (being edited)
- Warning: "Changing the administrator HTTPS port number will require you to login again."
- HTTPS server certificate: Fortinet_GUI_Server (partly visible)
<!-- /img-text:2 -->
Global > System > Settings — where the IKE TCP port lives.
Changing this drops the current tunnels and they reconnect. The other option is to leave IKE on 443 and move the GUI with set admin-sport under config system global. Either way the two stop fighting and you can leave Transport on Auto. Since 7.6.3 the FortiGate also warns you when you put HTTPS admin on 443 on an interface that has an IPsec tunnel.
In short: it is a port clash between ike-tcp-port (443 by default) and admin-sport (443), not the Transport mode by itself. Transport = Auto only turns the IKE-over-TCP listener on. Put the two ports on different numbers and the GUI and the VPN run side by side with no trouble.
Reaching management on the WAN
To test from the public side I first turned on HTTPS administrative access on the WAN interface — without it the box does not listen for the GUI on that interface at all.
<!-- img-text:3 -->
GUI screenshot (FortiWiFi-40F, VDOM: Lab-VDOM1): Network > Interfaces > Edit Interface.
- Name: wan; Type: Physical Interface; VRF ID: 0; Virtual domain: Lab-VDOM1; Role: WAN
- Estimated bandwidth: 0 kbps Upstream, 0 kbps Downstream
- Addressing mode: Manual; IP/Netmask: 203.0.113.14/255.255.255.240; Secondary IP address: off
- Administrative Access (IPv4): HTTPS checked, PING checked; HTTP, FMG-Access, SSH, SNMP, FTM, RADIUS Accounting, Security Fabric Connection, Speed Test, SCIM unchecked
- Receive LLDP: Enable; Transmit LLDP: Enable
- Status: Up; MAC address: 02:00:00:00:00:07
<!-- /img-text:3 -->
HTTPS admin access enabled on the wan interface.
That alone opens the GUI to the whole internet, so I wrote a local-in policy to allow only my trusted management addresses and deny everything else.
<!-- img-text:4 -->
GUI screenshot (FortiWiFi-40F): Policy & Objects > Local-In Policy > Edit Local-In Policy (policy 4 selected in the list behind).
- Incoming interface: wan
- Source: trusted-MGMT-Pazh, Trusted-MGMT-Canada, Trusted-Canada-Inside-Range, user1-Home, trsuted-mgmt-pazh-Mokhaberat; Negate source: off
- Destination: all; Negate destination: off
- Schedule: always
- Service: HTTPS, PING, Admin-Access-8443; Negate service: off
- Action: ACCEPT
- Log allowed traffic: Custom
- Comments: empty (0/1023)
- Enable this policy: on
<!-- /img-text:4 -->
The local-in policy — allow my trusted management sources, deny the rest.
<!-- img-text:5 -->
GUI screenshot: browser at https://203.0.113.14:8443/login ("Not secure") showing the FortiGate admin login page with Username and Password fields and a Login button.
<!-- /img-text:5 -->
With that in place, management loads on the public IP.
And note the Transport is still on Auto here — because the IKE TCP port was moved off 443 (Part 1), Auto no longer clashes with the GUI.
<!-- img-text:6 -->
GUI screenshot (FortiWiFi-40F): VPN > VPN Tunnels > Edit VPN Tunnel > Tunnel Settings > Network.
- Name: IPSec-RA
- IP version: IPv4; Remote gateway: Dialup user; Interface: wan
- Local gateway: enabled, Primary IP, 203.0.113.14
- Mode config: enabled, IPv4; Assign client IP: Range, 10.228.28.1-10.228.28.10; IPv4 subnet mask 255.255.255.255
- DNS: Use System DNS; IPv4 split tunnel: enabled, user1-Inside-Range
- Transport: Auto
- Use Fortinet encapsulation: off
- NAT traversal: Enable
- Dead peer detection: enabled, On Demand
<!-- /img-text:6 -->
Transport is on Auto, and the GUI still works — the port fix is what makes that possible.
Two ways to lock down admin access — and the difference
There are two separate controls for who can manage the box, and they work at different layers. This is the part worth getting straight.
<!-- img-text:7 -->
GUI screenshot (FortiWiFi-40F): System > Administrators > Edit Administrator.
- Username: user1 (Change Password button)
- Type: Local User (options: Local User / Match a user on a remote server group / Match all users in a remote server group / Use public key infrastructure (PKI) group)
- Comments: empty (0/255)
- Administrator profile: super_admin
- Force Password Change: off
- Two-factor Authentication: off
- Restrict login to trusted hosts: on
  - Trusted Host 1: 10.230.30.0/24
  - Trusted Host 2: 10.71.10.0/24
  - Trusted Host 3: 203.0.113.38/32
  - Trusted Host 4: 203.0.113.20/32
  - Trusted Host 5: 203.0.113.22/30
  - Trusted Host 6: 10.133.33.0/24
- Restrict admin to guest account provisioning only: off
<!-- /img-text:7 -->
Admin access can also be restricted per account.
<!-- img-text:8 -->
GUI screenshot (FortiWiFi-40F): System > Administrators > Edit Administrator.
- Username: admin (greyed out; Change Password button)
- Type: Local User
- Comments: empty (0/255)
- Force Password Change: off
- Two-factor Authentication: off
- Restrict login to trusted hosts: on
  - Trusted Host 1: 10.71.10.0/24
  - Trusted Host 2: 10.230.30.0/24
  - Trusted Host 3: 10.133.33.0/24
<!-- /img-text:8 -->
Global > System > Administrators — add trusted hosts, and set them on every admin account.
Trusted hosts (on the admin account)
Global > System > Administrators > edit the admin > Restrict login to trusted hosts. This limits which source addresses that admin may log in from, and you must set it on every admin account — an account left at 0.0.0.0/0 is still open from anywhere. But it only controls authentication, not traffic. The management service still answers everyone, so the login page still loads from any source; a non-trusted host simply cannot log in as that admin. It stops the login, not the connection.
Local-in policy
A local-in policy filters traffic to the FortiGate itself, per interface and service. A denied source is dropped before it reaches the management service, so the login page does not even load — the connection just times out. It stops the connection, not just the login.
The difference in one line: a trusted host decides who can log in as this admin (the page still loads for anyone); a local-in policy decides who can reach the box at all (the page never loads for a blocked source). Use the local-in policy to keep unwanted traffic off the WAN entirely, and trusted hosts to pin each admin account to its own source.

---
topic: "FSSO-Final"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FSSO-Final

FortiGate FSSO
Concepts and lab practice • FortiOS 7.6.6
## 1  Why use FSSO
FSSO — Fortinet Single Sign-On — exists so the user never has to log in twice. They already signed in to the Windows domain this morning; FSSO takes that existing login and quietly tells the FortiGate about it. From that point on, any traffic coming from that user's IP is treated as coming from that authenticated user, and the firewall policies decide what they're allowed to do.
It helps to think of it as passive identification. Nothing prompts the user, nothing intercepts their browser like a captive portal does. Something on the network simply notices the domain login and builds a mapping: this IP belongs to this user, who is in these groups. That mapping is the whole product. Everything else in FSSO is just plumbing to detect the login and get that line to the FortiGate accurately.
One thing worth saying up front, because it trips people up: learning a user does not grant them anything. FSSO only supplies the identity. If t2 logs in at 192.168.26.10, the FortiGate now knows traffic from .10 is t2 — but t2 still only gets through if a firewall policy with t2's group actually allows it. Identity and permission are two separate steps.
2 The components and their roles
In this lab, the domain controller is 10.62.7.21, the domain-joined client PC is 192.168.26.10, and the first Collector Agent runs on a separate domain-joined Windows server at 10.71.10.32.
Each component has a different job:
Domain Controller (DC): Authenticates users against Active Directory. When a user signs in to the domain, the DC processes the authentication.
Collector Agent: A Fortinet Windows service that collects login information, either from DC Agents or by polling the DCs directly. It resolves workstation names to IP addresses when needed, retrieves users’ group membership, applies the configured filters and sends the resulting user-to-IP mappings to FortiGate.
DC Agent: A small program installed on a domain controller. It detects login activity through LSASS (Local Security Authority Subsystem Service), the Windows process responsible for security and authentication. It forwards the login information to the Collector Agent—not directly to FortiGate.
FortiGate: Connects to the Collector Agent and receives usernames, IP addresses and group membership. It uses this information to match traffic against user-based firewall policies and policy routes in the relevant VDOM.
The Collector Agent prepares and maintains the identity information; FortiGate uses it to apply the configured access and routing rules. The DC Agent is needed only when using DC Agent mode. With Collector polling, the Collector obtains the login information itself.
3 Ways to collect domain logins
DC Agent mode
Install a DC Agent on each domain controller that can authenticate the users you want to monitor. The agent detects login activity through LSASS and reports it to the Collector Agent.
Because it does not read the Windows Security event log, this method does not depend on logon auditing or particular event IDs being enabled. It avoids the risk of missing logins because the required audit events were not recorded.
By default, the DC Agent sends login information and keepalives over UDP 8002. Secure communication uses TLS over TCP 8003 when configured on both agents.
This method requires software installation and maintenance on the DCs. Installing or upgrading the DC Agent can require a reboot, so include it in the DC maintenance plan.
Collector Agent polling
The Collector queries the domain controllers at regular intervals. No DC Agent is required, but the Windows server running the Collector Agent is still needed.
The available polling methods obtain login information differently:
WinSec: Reads authentication events from the DC’s Windows Security log.
WMI: Reads Security events through Windows Management Instrumentation.
NetAPI: Queries the DC’s active network sessions rather than its event log. Brief sessions can disappear between polls and therefore go undetected.
WinSec and WMI require the appropriate Windows auditing and permission to read events remotely. NetAPI does not rely on those audit events, although it still needs permission to query sessions.
After detecting a login, the Collector identifies the user’s computer and its IP address. If the login information contains only the computer name, such as TEST1, the Collector queries DNS to find its IP address—for example, 192.168.26.10. It then retrieves the user’s AD group membership and sends the username, IP address and groups to FortiGate. FortiGate uses this information to associate traffic from that IP address with the logged-in user.
Collector polling removes the need for an agent on the DC.
FortiGate agentless polling
FortiGate polls the DC’s Security event logs directly through the Poll Active Directory Server connector. Neither a Windows Collector Agent nor a DC Agent is required.
This reduces the number of components to install, but the built-in poller has fewer capabilities:
It supports a smaller set of authentication events.
It does not perform workstation logoff checks or track workstation IP changes.
It does not provide the Collector Agent’s dead-entry timer for removing unverified entries.
Polling consumes FortiGate resources and can miss events under heavy login activity.
These limitations matter because detecting a login is only part of the process. FortiGate also needs accurate information when users log off or their IP addresses change. Consider both the login volume and these maintenance limitations before choosing agentless polling.
Other FSSO sources
FSSO can also obtain identities through other components and authentication sources:
FortiAuthenticator: A separate authentication platform that can collect login information and provide it to FortiGate. It can also create FSSO sessions from supported portal logins, including SAML authentication, and through its API.
RADIUS Accounting and syslog: A Collector Agent or FortiAuthenticator can process supported accounting messages or logs containing usernames and client IP addresses. These are useful for VPN users because a VPN connection does not necessarily produce the domain login activity detected by DC Agents or polling.
Terminal Server Agent (TS Agent): Used where multiple users share one server IP, such as Terminal Server or Citrix. It assigns source-port ranges to users so FortiGate can distinguish their traffic.
SSO Mobility Agent (FSSOMA): Runs on the endpoint and reports user identity and IP information to FortiAuthenticator, not to a Windows Collector Agent. It supports scenarios involving roaming endpoints and supported Microsoft Entra ID or hybrid-joined devices.
Collector Agent configuration
This first test uses Collector Agent polling only; no DC Agent is installed. The Collector is a domain-joined Windows Server 2019 host at 10.71.10.32. It reads authentication events from the DC at 10.62.7.21 to identify users on the client PC at 192.168.26.10.
1  Download and install the Collector
Download the FSSO package from the Fortinet support portal. For this FortiGate-70G lab running FortiOS 7.6.6, I used FSSO_Setup_5.0.0328_x64.exe. Run the installer as an administrator on the Collector server and accept the license agreement.
<!-- img-text:1 -->
GUI screenshot (Windows installer): Fortinet SSO Collector Agent v5.0.0328 Setup
- Heading: "Resuming the Fortinet SSO Collector Agent v5.0.0328 Setup Wizard"
- Text: "The Setup Wizard will complete the installation of Fortinet SSO Collector Agent v5.0.0328 on your computer. Click Install to continue or Cancel to exit the Setup Wizard."
- Buttons: Back (disabled), Install, Cancel
<!-- /img-text:1 -->
Collector Agent build 5.0.0328 installer.
<!-- img-text:2 -->
GUI screenshot (Windows installer): Fortinet SSO Collector Agent v5.0.0328 Setup > End-User License Agreement
- Subtitle: "Please read the following license agreement carefully"
- License text heading: "Fortinet Product License Agreement / EULA and Warranty Terms", "Trademarks and Copyright Statement"
- Checkbox: "I accept the terms in the License Agreement" (checked)
- Buttons: Print, Back, Next, Cancel
<!-- /img-text:2 -->
Accept the license agreement and continue.
2  Set the account that runs the service
I used the AD account forti@example.com and added it to the local Administrators group on the Collector server. This provided the local privileges used for this installation; it did not make the account an administrator on the domain controller.
The installer’s account field sets the identity under which the Collector Windows service runs. Enter the domain account and password here. The initial .\Administrator entry shown below is a local account; the final account used in this lab was forti@example.com.
<!-- img-text:3 -->
GUI screenshot (Windows installer): Fortinet Single Sign On Agent
- Header: "The user account on which you want to launch the service" / "Please input the user account's name and password. This must be an administrator user."
- Text: "User name must be in form DomainName\UserName. If you want to use local user account, please enter .\UserName."
- User Name: .\Administrator
- Password: (empty)
- Buttons: Back, Next, Cancel
<!-- /img-text:3 -->
Initial account screen before replacing the local Administrator entry.
<!-- img-text:4 -->
GUI screenshot (Windows): Administrators Properties > General
- Group: Administrators
- Description: "Administrators have complete and unrestricted access to the computer/domain"
- Members:
  - Administrator
  - EXAMPLE\Domain Admins
  - EXAMPLE\forti
<!-- /img-text:4 -->
EXAMPLE\forti added to Administrators on the Collector server.
<!-- img-text:5 -->
GUI screenshot (Windows installer): Fortinet Single Sign On Agent
- Header: "The user account on which you want to launch the service" / "Please input the user account's name and password. This must be an administrator user."
- Text: "User name must be in form DomainName\UserName. If you want to use local user account, please enter .\UserName."
- User Name: orti@example.com (field scrolled; first character cut off)
- Password: <REDACTED> (masked)
- Buttons: Back, Next, Cancel
<!-- /img-text:5 -->
The domain service account entered in the installer
3  Choose installation options
Enable Monitor user logon events and send the information to FortiGate. Leave Serve NTLM authentication requests from FortiGate unchecked for this test. Select Standard directory access mode; the monitored AD groups will be represented as DOMAIN\Group.
<!-- img-text:6 -->
GUI screenshot (Windows installer): Fortinet Single Sign On Agent > Install Options
- Text: "Fortinet Single Sign On Agent could be set up to monitor user logon events and/or serving NTLM authentication requests from Fortigates. Select the proper options below."
- [x] Monitor User logon events and send the information to FortiGate.
- [ ] Serve NTLM authentication requests coming from FortiGate.
- "Please select the access method of Windows Directory"
  - (selected) Standard(e.g domain\user) - "Select this option for easy setup, works for most situations"
  - Advanced(e.g. CN=user,OU=Sales,DC=domain,DC=com) - "Select this option if you setup LDAP access to Windows AD to retrieve user/group information from FortiGate"
- Buttons: Back, Next, Cancel
<!-- /img-text:6 -->
Monitor logon events with Standard directory access mode.
Complete the installation. Leave Launch DC Agent Install Wizard unchecked because this test uses polling rather than a DC Agent.
<!-- img-text:7 -->
GUI screenshot (Windows installer): Fortinet Single Sign On Agent
- Heading: "Completed the Fortinet SSO Collector Agent v5.0.0328 Setup Wizard"
- Text: "Click the Finish button to exit the Setup Wizard."
- [ ] Launch DC Agent Install Wizard (unchecked)
- Buttons: Back (disabled), Finish, Cancel (disabled)
<!-- /img-text:7 -->
Finish without launching the DC Agent installation wizard.
To verify the service account afterward, open services.msc on 10.71.10.32. Open Fortinet Single Sign-On Collector Agent > Properties > Log On and confirm that This account is forti@example.com. The service uses this account for remote polling—not the account used to open the configuration utility. Restart the service after changing its logon credentials or group membership.
<!-- img-text:8 -->
GUI screenshot (Windows services.msc): Fortinet Single Sign On Agent Service Properties (Local Computer) > Log On
- Log on as:
  - Local System account (not selected); "Allow service to interact with desktop" (unchecked, disabled)
  - (selected) This account: forti@example.com
  - Password: <REDACTED> (masked)
  - Confirm password: <REDACTED> (masked)
- Buttons: OK, Cancel, Apply
<!-- /img-text:8 -->
4  Select the domain and WMI polling
Open C:\Program Files (x86)\Fortinet\FSAE, right-click FSAEConfig and select Run as administrator. Confirm that the Collector Agent status is RUNNING.
<!-- img-text:9 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration
- [x] Monitoring user logon events; [ ] Support NTLM authentication
- Collector Agent Status: RUNNING
- Listening ports: FortiGate: 8000; FortiGate SSL: 8001; DC Agent: 8002; [ ] Enable SSL; DCAgent SSL: 8003; Preshared key: (empty)
- Logging: Log level: Warning; Log file size limit(MB): 10; [ ] Log logon events in separate logs; buttons View Log, View Logon Events (disabled)
- Authentication: [x] Require authenticated connection from FortiGate; Password: <REDACTED> (masked)
- Timers:
  - Workstation verify interval (minutes): 5
  - Dead entry timeout interval (minutes): 480
  - IP address change verify interval (seconds): 60
  - [ ] Cache user group lookup result; Cache expire in (minutes): 60 (disabled); Clear Group Cache (disabled)
- Common Tasks: Show Service Status, Show Monitored DCs, Show Logon Users, Select Domains To Monitor, Set Directory Access Information, Set Group Filters, Set Ignore User List, Sync Configuration With Other Agents, Export Configuration
- Bottom buttons: Advanced Settings, Save&close, Apply, Default, Help
<!-- /img-text:9 -->
Collector Agent configuration utility.
Click Select Domains To Monitor, select example.com and click OK.
<!-- img-text:10 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Select Domains To Monitor > Domain Filter
- "Select the domain(s) you want to monitor:"
- [x] EXAMPLE:example.com
- Buttons: Setting... (disabled), OK, Cancel
- Red arrows point to the domain entry and the OK button; Select Domains To Monitor is highlighted with a red box.
<!-- /img-text:10 -->
Select the AD domain to monitor.
Open Show Monitored DCs > Select DCs to Monitor. Select Polling Mode, choose Check Windows Security Event Logs using WMI and select the DC at 10.62.7.21. Click OK and Apply. Direct Security log polling initially returned no users in this lab, so I switched to WMI. WMI still needs permission to read the DC’s Security log.
<!-- img-text:11 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Show Monitored DCs (DC Agent Status) > Select DC to Monitor > Select Domain Controllers for Monitoring User Logon Event
- Working Mode:
  - DC Agent Mode (Need to install an agent on Domain Controller) (not selected)
  - (selected) Polling Mode (Polling logon sessions from Domain Controller)
    - Poll logon sessions using Windows NetAPI
    - Check Windows Security Event Logs
    - (selected) Check Windows Security Event Logs using WMI
- Domain controller monitored by this collector agent: [x] EXAMPLE/AD.example.com
- [ ] Disable RDP Override
- Buttons: Uncheck All, OK, Cancel
- Background DC Agent Status window shows Active DC Agents: IP Address 10.62.7.21, time partially visible "[UNREADABLE]/20 05:18:30"
<!-- /img-text:11 -->
The lab uses Security event log polling through WMI.
5  Give the service account access on the DC
The connection is from Collector 10.71.10.32 to DC 10.62.7.21, using forti@example.com. Windows checks this account’s permissions on the DC before allowing WMI access and Security event queries. Local administrator membership on the Collector does not grant these remote permissions.
<!-- img-text:12 -->
GUI screenshot (Windows): Active Directory Users and Computers > example.com > Builtin > Event Log Readers Properties > Members
| Name | Active Directory Domain Services Folder |
|---|---|
| forti | example.com/Users |
| svc_fsso | example.com/Service_Accounts |
- Buttons: Add..., Remove, OK, Cancel, Apply (disabled)
<!-- /img-text:12 -->
Security log access: on the DC, open Active Directory Users and Computers > Builtin > Event Log Readers > Properties > Members. Add forti. This grants event-log reading rights under the standard Windows configuration; existing policy restrictions can still affect access.
WMI access: on the DC, run wmimgmt.msc. Right-click WMI Control (Local) > Properties > Security. Expand Root, select CIMV2, then click the Security button at the bottom. Do not select the child namespace named Security.
<!-- img-text:13 -->
GUI screenshot (Windows wmimgmt.msc): WMI Control (Local) Properties > Security > Root > CIMV2 > Security for ROOT\CIMV2
- Namespace tree: Root > AccessLogging, Appv, CIMV2 (mdm, ms_409, power, Security > MicrosoftTpm, TerminalServices), Cli, DEFAULT, directory, Hardware, Interop, InventoryLogging, Microsoft
- Group or user names: Authenticated Users (selected), LOCAL SERVICE, NETWORK SERVICE, Administrators (EXAMPLE\Administrators)
- Permissions for Authenticated Users (Allow): Execute Methods (checked, greyed), Full Write (unchecked), Partial Write (unchecked), Provider Write (checked, greyed), Enable Account (checked, greyed); Deny all unchecked
- Text: "For special permissions or advanced settings, click Advanced."
- Buttons: Add..., Remove, Advanced, OK, Cancel, Apply (disabled)
<!-- /img-text:13 -->
Open permissions for ROOT\CIMV2 on the DC.
Add forti@example.com and allow Enable Account and Remote Enable. Click Apply and OK. Enable Account allows access to the namespace; Remote Enable allows access from another computer. The screenshot confirms these two permissions for forti.
<!-- img-text:14 -->
GUI screenshot (Windows): Security for ROOT\CIMV2 > Security
- Group or user names: Authenticated Users, forti (forti@example.com) (selected), LOCAL SERVICE, NETWORK SERVICE, Administrators (EXAMPLE\Administrators)
- Permissions for forti:
| Permission | Allow | Deny |
|---|---|---|
| Enable Account | checked | unchecked |
| Remote Enable | checked | unchecked |
| Read Security | unchecked | unchecked |
| Edit Security | unchecked | unchecked |
| Special permissions | unchecked (greyed) | unchecked (greyed) |
- Buttons: Add..., Remove, Advanced, OK, Cancel, Apply
<!-- /img-text:14 -->
The WMI permissions granted to forti in this lab.
The forti service account also needed permission to launch and activate DCOM remotely on the domain controller.
On 10.62.7.21, sign in as an administrator:
Press Win + R, enter dcomcnfg, and press Enter.
Expand Component Services → Computers.
Right-click My Computer → Properties → COM Security.
Under Launch and Activation Permissions, click Edit Limits.
Add EXAMPLE\forti and allow Remote Launch and Remote Activation.
Click OK to save.
After applying these permissions, I repeated the WBEMTest connection from the Collector server using forti@example.com and its password. The connection succeeded.
<!-- img-text:15 -->
GUI screenshot (Windows dcomcnfg): Component Services > Computers > My Computer > My Computer Properties > COM Security > Launch and Activation Permission > Security Limits
- Group or user names: Everyone, ALL APPLICATION PACKAGES, Account Unknown(S-1-15-3-1024-2405443489-874036122[cut off]), forti (forti@example.com) (selected), Administrators (EXAMPLE\Administrators)
- Permissions for forti:
| Permission | Allow | Deny |
|---|---|---|
| Local Launch | checked | unchecked |
| Remote Launch | checked | unchecked |
| Local Activation | unchecked | unchecked |
| Remote Activation | checked | unchecked |
- Buttons: Add..., Remove, OK, Cancel
<!-- /img-text:15 -->
6  Test WMI using the same account
Run wbemtest on the Collector server, not on the DC. Click Connect and enter the namespace \\AD.example.com\root\cimv2. Enter forti@example.com and its password explicitly, then click Connect. Use the DC’s hostname so the test follows the domain authentication path.
After granting WMI access and entering the forti credentials, the connection succeeded. The enabled Query and enumeration buttons show that WBEMTest connected to ROOT\CIMV2.
<!-- img-text:16 -->
GUI screenshot (Windows): Windows Management Instrumentation Tester (wbemtest)
- Namespace: \\AD.example.com\root\cimv2
- Buttons: Connect..., Exit
- IWbemServices buttons (enabled): Enum Classes..., Enum Instances..., Open Namespace..., Edit Context..., Create Class..., Create Instance..., Query..., Create Refresher..., Open Class..., Open Instance..., Notification Query..., Delete Class..., Delete Instance..., Execute Method...
- Method Invocation Options: Asynchronous, Synchronous, (selected) Semisynchronous; [ ] Use NextAsync (enum. only); [ ] Enable All Privileges; [ ] Use Amended Qualifiers; [ ] Direct Access on Read Operations
- Batch Count (enum. only): 10; Timeout (msec., -1 for infinite): 5000
<!-- /img-text:16 -->
Successful connection to the DC’s WMI namespace.
7  Select directory mode and group filters
Click Set Directory Access Information and keep Standard for this lab. Advanced uses LDAP distinguished names and supports nested groups and individual-user filtering, but changing it is not required to fix WMI polling permissions.
<!-- img-text:17 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Set Directory Access Information
- AD access mode: Standard
- Text: "In Standard mode, user group is shown in format "mydomain\mygroup"." / "Standard mode works for most situations."
- Buttons: Advanced Setting... (disabled), OK, Cancel
- Background: Collector Agent Status: RUNNING; FortiGate: 8000, FortiGate SSL: 8001, DC Agent: 8002
<!-- /img-text:17 -->
Standard directory access mode used in this configuration.
Click Set Group Filters > Add. The filter controls which users’ identities the Collector sends to a connecting FortiGate; it does not grant those users network access.
<!-- img-text:18 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Set Group Filters > FortiGate Filter List
- Text: "Specify monitoring groups of FortiGates. Users logon/logoff activities will only be sent to the FortiGate if the users belongs to its monitored groups. If a default filter is defined, it will be used when no matching FortiGate filter is found."
- Columns: FortiGate SN | Description | Monitored groups (list empty)
- Buttons: Add..., Edit..., Remove, OK, Cancel
- Red arrow points to Add...; Set Group Filters is highlighted with a red box.
<!-- /img-text:18 -->
Add a group filter on the Collector.
8  Choose the monitored AD group
Select Default filter, then click Advanced to browse AD groups. The Default filter is used for FortiGates without a matching serial-number-specific filter. The Advanced button here opens group selection; it does not change the directory access mode to Advanced.
<!-- img-text:19 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Set Group Filters > Add > FortiGate Group Filter
- [x] Default filter (highlighted with red box)
- FortiGate Serial Number: Default (greyed)
- Description: Default filter (greyed)
- Monitor the following groups: (empty)
- Text: "Enter the group names then click "Add" or click "Advanced..." to select from the directory."
- Buttons: Add, Advanced... (red arrow points here), Remove, OK, Cancel
<!-- /img-text:19 -->
Create the Default filter and open the group browser.
Select the lab group FSSO-GROUP and click Add selected user groups. Confirm the filter with OK, then Apply the Collector settings.
<!-- img-text:20 -->
GUI screenshot (Windows): FortiGate Group Filter > Advanced... > Select User Groups
- Text: "Checkmark the groups you want to monitor, then click "Add"."
- Group list (partial): Enterprise Admins, Enterprise Key Admins, Enterprise Read-only Domain Controllers, Event Log Readers, [x] fsso-group (selected), Group Policy Creator Owners, Guests, Hyper-V Administrators, IIS_IUSRS, Incoming Forest Trust Builders, Key Admins, Network Configuration Operators, Performance Log Users, Performance Monitor Users, Pre-Windows 2000 Compatible Access, Print Operators, Protected Users
- Buttons: Add selected user groups, Cancel
<!-- /img-text:20 -->
Select the AD group whose users should be sent to FortiGate.
9  Save and verify the Collector
Keep Require authenticated connection from FortiGate enabled and set its password. This is the shared secret for the FortiGate-to-Collector connection. It is separate from the password of forti@example.com and is not used to read the DC’s logs. The FortiGate connector will use this shared secret in the next configuration section.
<!-- img-text:21 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration
- [x] Monitoring user logon events; [ ] Support NTLM authentication; Collector Agent Status: RUNNING
- Listening ports: FortiGate: 8000; FortiGate SSL: 8001; DC Agent: 8002; [ ] Enable SSL; DCAgent SSL: 8003; Preshared key: (empty)
- Logging: Log level: Warning (red box); Log file size limit(MB): 10
- Authentication: [x] Require authenticated connection from FortiGate (red box); Password: <REDACTED> (masked, red box)
- Timers: Workstation verify interval (minutes): 5; Dead entry timeout interval (minutes): 480; IP address change verify interval (seconds): 60; [ ] Cache user group lookup result; Cache expire in (minutes): 60
- Buttons: Advanced Settings, Save&close, Apply, Default, Help
<!-- /img-text:21 -->
Collector connection password and normal Warning log level.
Apply the settings and ensure the Collector service is running.
Verify that the DC is being monitored
On the Collector Agent, click Show Monitored DCs and confirm that 10.62.7.21 appears. Click Refresh Now and check that the received time updates. In this screenshot, the last received entry contains KEEPALIVE/Polling, confirming that the DC is being monitored in polling mode. The window title DC Agent Status does not mean that a DC Agent is installed.
<!-- img-text:22 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Show Monitored DCs > DC Agent Status
- Active DC Agents: 1
| IP Address | # Logon Events | Last Logon Event Received | Received at |
|---|---|---|---|
| 10.62.7.21 | 2195 | AD.example.com/KEEPALIVE/Polling | 2026/10/20 06:53:00 |
- Buttons: Select DC to Monitor..., Refresh Now, Close
<!-- /img-text:22 -->
The Collector is monitoring DC 10.62.7.21 in polling mode.
Sign out of the domain-joined test PC and sign in again as t2. On the Collector, open Show Logon Users and confirm the username, client IP 192.168.26.10 and expected AD group.
<!-- img-text:23 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Show Logon Users > Logon users list
- Currently logon users: 2
| IP address | Workstation | Domain\user | Status | Group | Time | Type |
|---|---|---|---|---|---|---|
| 10.71.10.32 | WIN-UF-2 | NETWORKINGWIT... (truncated) | OK | NETWORKING... (truncated) | 2026/10/18 11:41:33 | EventLog |
| 192.168.26.10 | 192.168.26.10 | NETWORKINGWIT... (truncated) | OK | NETWORKING... (truncated) | 2026/10/18 11:40:12 | EventLog |
<!-- /img-text:23 -->
The client appears with status OK and type EventLog after the permissions and credential checks.
EventLog identifies Security-event collection, which includes this WMI polling setup. Seeing the DC in Show Monitored DCs confirms monitoring activity; seeing the expected user in Show Logon Users confirms that the login was collected and processed.
For polling to work, the Collector needs DNS resolution and network access to AD. WMI/DCOM requires TCP 135 and the permitted dynamic RPC ports, along with the directory and Windows services used by the configuration. Allow the required connections through Windows Firewall and network policies; a successful ping alone does not verify them.
Connect FortiGate to the Collector Agent
In the FortiGate GUI, select Lab-VDOM1 and go to Security Fabric > External Connectors > Create New. Under Endpoint/Identity, select FSSO Agent on Windows AD.
<!-- img-text:24 -->
GUI screenshot (FortiGate-70G): Security Fabric > External Connectors > Create New (New External Connector)
- Endpoint/Identity: FSSO Agent on Windows AD (highlighted with red box and arrow, selected), Poll Active Directory Server, RADIUS Single Sign-On Agent, Exchange Server
- External Feeds: FortiGuard Category, IP Address, Domain Name, MAC Address, Malware Hash
- Generic Object Importer: Generic Address
- Button: Return
<!-- /img-text:24 -->
Choose FSSO Agent on Windows AD for the Windows Collector deployment.
Enter a connector name, such as Fsso-Collector, and set Primary FSSO agent to 10.71.10.32. Enter the password configured under Require authenticated connection from FortiGate on the Collector. This is the connector’s shared secret, not the password of forti@example.com.
```
Set User group source to Collector Agent. In this setup, the Collector supplies the groups selected by its group filter; FortiGate does not need a separate LDAP configuration just to retrieve this group list. Save the connector and use Apply & Refresh if shown.
```
<!-- img-text:25 -->
GUI screenshot (FortiGate): Security Fabric > External Connectors > FSSO Agent on Windows AD > Connector Settings
- Name: Fsso-Collector
- Primary FSSO agent: 10.71.10.32 - password <REDACTED> (masked)
- FSSO agent: 10.71.10.215 - password <REDACTED> (masked)
- Trusted SSL certificate: disabled
- User group source: Collector Agent (selected) / Local
- Users/Groups: 1, View
<!-- /img-text:25 -->
Connector settings. The screenshot also includes the second Collector, 10.71.10.215, added for redundancy; it is not required for the initial connection.
Check the groups received by FortiGate
Once the connector is connected, click View beside Users/Groups. Confirm that EXAMPLE/FSSO-GROUP is listed. The screenshot also shows FSSO-PBR-Group, the FortiGate user group that references this AD group.
<!-- img-text:26 -->
GUI screenshot (FortiGate): External Connector > Users/Groups > View > Collector Agent Group Filters
| AD Group | User Groups | Ref. |
|---|---|---|
| EXAMPLE/FSSO-GROUP | FSSO-PBR-Group | |
<!-- /img-text:26 -->
The AD group received from the Collector and its associated FortiGate user group.
The group list confirms that the filter information is available. It does not, by itself, prove that a particular user is logged in. The user’s IP-to-username mapping must also reach FortiGate before traffic can match that user’s FSSO group.
How the login reaches a firewall policy
1. The user t2 signs in to the domain from 192.168.26.10, and the DC authenticates the user.
2. In this lab, the Collector reads the DC’s Security events through WMI using its service account. In DC Agent mode, a DC Agent would report the login to the Collector instead.
3. The Collector determines the client IP and group membership, applies its filters and sends the relevant login information to FortiGate.
4. When the PC sends traffic through Lab-VDOM1, FortiGate associates 192.168.26.10 with t2. A firewall policy requiring t2’s group can match if its other conditions also match.
If the user mapping is missing, the FSSO group condition will not match. Another policy may still allow the traffic, so review the policy order before concluding that an unidentified user will be blocked.
Keep the user information accurate
Client IP address and NAT
The IP learned through FSSO must match the source IP FortiGate sees when evaluating the client’s traffic. NAT between the client and AD can cause a mismatch, depending on how the address is obtained. In this lab, the PC reaches AD without NAT and should be identified as 192.168.26.10. Keep workstation DNS records current because the Collector may resolve workstation names to obtain or update their addresses.
Workstation verification and stale entries
The Collector periodically checks workstation IP addresses through DNS and can use WMI to confirm who is still logged in. If a successful workstation check finds no user or a different user, the old entry is removed. FSSO uses these checks and timers rather than Windows logoff events for cleanup.
Not Verified means the workstation check could not complete; it does not mean that the user entered an incorrect password. The entry can remain until the configured dead-entry timeout, normally 480 minutes. FortiGate agentless polling lacks these Collector maintenance functions.
Permission to read events on the DC does not automatically grant permission to verify a client workstation. Check the service account’s access on the workstation separately. Add service accounts to the Collector’s Ignore User List where appropriate so their background logins do not replace the actual user’s identity.
Security events used by polling
For WinSec or WMI polling, confirm that the DC records successful authentication events and that the Collector service account can read them. Domain Users membership alone does not guarantee remote Security-log access.
4768 — A Kerberos ticket-granting ticket was requested. Check the result for success.
4769 — A Kerberos service ticket was requested; used alongside 4768.
4776 — Account credentials were validated, commonly through NTLM.
4624 — A logon succeeded. Logon type 3 means network access, not an interactive desktop sign-in.
Collector event set 0 includes 672, 680, 4768 and 4776. Set 1 adds 673 and 4769; set 2 also includes 4624. The 600-series IDs apply to older Windows versions. These event sets control Security-event polling; they do not apply to DC Agent mode.
10 FSSO with Policy Routing
To use an FSSO group in a policy route, first create a FortiGate user group that references the required AD group received from the Collector Agent.
In the relevant VDOM, go to User & Authentication > User Groups and create the group.
<!-- img-text:27 -->
GUI screenshot (FortiGate-70G): User & Authentication > User Groups > Create new (New User Group)
- Name: FSSO-PBR-Group (red box)
- Type: Fortinet Single Sign-On (FSSO) selected (options: Firewall, Fortinet Single Sign-On (FSSO), RADIUS Single Sign-On (RSSO), Guest)
- Members: + (empty)
<!-- /img-text:27 -->
<!-- img-text:28 -->
GUI screenshot (FortiGate-70G): User & Authentication > User Groups > Edit User Group
- Name: FSSO-PBR-Group
- Type: Fortinet Single Sign-On (FSSO)
- Members: EXAMPLE/FSSO-GR (truncated in field; red box)
<!-- /img-text:28 -->
Then open the CLI in the same VDOM and configure the policy route to match that group.
<!-- img-text:29 -->
```
FortiGate-70G (Lab-VDOM1) # config router policy

FortiGate-70G (policy) # edit 2

FortiGate-70G (2) # show
config router policy
    edit 2
        set input-device "Inside"
        set gateway 192.168.50.2
        set output-device "npu0_vlink50.1"
        set groups "FSSO-PBR-Group"
    next
end
```
<!-- /img-text:29 -->
This policy route sends traffic entering the Inside interface from users in FSSO-PBR-Group to 192.168.50.2, the next-hop address on the root VDOM’s side of the NPU VDOM link.
Confirm by going to forward traffic and check the outgoing interface.
<!-- img-text:30 -->
GUI screenshot (FortiGate): Network > Policy Routes
| Seq.# | Incoming Interface | Outgoing Interface | Source | Destination | Hit Count |
|---|---|---|---|---|---|
| 1 | Inside | npu0_vlink50.1 | | | 33,996 |
| 2 | Inside | npu0_vlink50.1 | | | 10,663 |
<!-- /img-text:30 -->
<!-- img-text:31 -->
GUI screenshot (FortiGate): Log & Report > Forward Traffic
| Date/Time | Source | Device | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|---|
| 2026/10/20 04:47:40 | T2 (192.168.26.10) | TEST1 | 203.0.113.4 (images-na.ssl-images-amazon.com) | Amazon.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 04:47:40 | T2 (192.168.26.10) | TEST1 | 203.0.113.4 (images-na.ssl-images-amazon.com) | Amazon.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 04:47:39 | T2 (192.168.26.10) | TEST1 | 10.71.10.63 | SSL_TLSv1.2 | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 04:47:35 | T2 (192.168.26.10) | TEST1 | 10.71.10.63 | SSL_TLSv1.2 | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 04:47:31 | T2 (192.168.26.10) | TEST1 | 10.71.10.201 | SSL_TLSv1.2 | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 04:47:30 | T2 (192.168.26.10) | TEST1 | 203.0.113.5 (go.microsoft.com) | Microsoft.Portal | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 04:47:30 | T2 (192.168.26.10) | TEST1 | 203.0.113.5 (go.microsoft.com) | Microsoft.Portal | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
<!-- /img-text:31 -->
Traffic is matching the correct Policy routing and firewall policy.
Part 2  DC Agent configuration
We now switch from Collector polling to DC Agent mode. The DC Agent runs on the domain controller and reports domain logins to the Collector. FortiGate continues to receive user information from the Collector through the existing FSSO connector.
1  Install and configure the DC Agent
On DC 10.62.7.21, run DCAgent_Setup_5.0.0328_x64.exe as an administrator and complete the installation. Restart the DC to load the agent. In a domain with several DCs, install it on each DC that authenticates the monitored users.
Open the DC Agent Configuration Utility. Add 10.71.10.32:8002 to the Collector Agent List. The screenshot also includes 10.71.10.215:8002, the second Collector used in the redundancy test below. The DC Agent sends login information and keepalives to both Collectors over UDP 8002. Confirm reachability and click Save Configuration and Exit.
<!-- img-text:32 -->
GUI screenshot (Windows): DC Agent Configuration Utility
- [ ] Do not resolve workstation name
- [ ] Do not send keep alive packet
- [ ] Enable logging; Log file: C:\Program Files\Fortinet\FSAE\dcagentlog.txt (greyed)
- [ ] Secure Communication; Preshared key: (empty)
- Ignore user list: (empty)
- Domain DNS suffix list: (empty)
- Collector Agent List: 10.71.10.32:8002, 10.71.10.215:8002
- Buttons: Add, Remove, Modify, Save Configuration and Exit, Exit
<!-- /img-text:32 -->
DC Agent destinations for the two Collectors. Secure Communication is disabled in this lab.
2  Change the Collector to DC Agent mode
On the Collector, open Select Domains To Monitor. Select DC Agent Mode, keep the domain controller selected, and save the settings. The Collector now receives reports from the DC Agent instead of polling the Security log.
<!-- img-text:33 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Select Domain Controllers for Monitoring User Logon Event
- Working Mode: (selected) DC Agent Mode (Need to install an agent on Domain Controller) (red box and arrow); Polling Mode (Polling logon sessions from Domain Controller) not selected, its sub-options greyed
- Domain controller monitored by this collector agent: [x] EXAMPLE/AD.example.com
- [ ] Disable RDP Override
- Buttons: Uncheck All, OK, Cancel
- Background DC Agent Status: 10.62.7.21, time partially visible "[UNREADABLE]/20 08:06:18"
<!-- /img-text:33 -->
Select DC Agent Mode on the Collector.
3  Verify DC Agent reporting
On the Collector, click Show Monitored DCs. Confirm that 10.62.7.21 appears and that the received time updates. The KEEPALIVE/5.0.0328 entry identifies reports from the installed DC Agent.
<!-- img-text:34 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Show Monitored DCs > DC Agent Status
- Active DC Agents: 1
| IP Address | # Logon Events | Last Logon Event Received | Received at |
|---|---|---|---|
| 10.62.7.21 | 8989 | AD/KEEPALIVE/5.0.0328 | 2026/10/20 08:06:18 |
- Buttons: Select DC to Monitor..., Refresh Now, Close
<!-- /img-text:34 -->
The Collector receives DC Agent keepalives from 10.62.7.21.
On the client at 192.168.26.10, sign out and sign in again with a domain test account. Open Show Logon Users on the Collector and check the username, IP address and groups. The Type column should show DC-Agent.
<!-- img-text:35 -->
GUI screenshot (Windows): Fortinet Single Sign On Agent Configuration > Show Logon Users > Logon users list
- Currently logon users: 2
| IP address | Workstation | Domain\user | Status | Group | Time | Type |
|---|---|---|---|---|---|---|
| 10.71.10.32 | WIN-UF-2 | NETWORKINGWIT... (truncated) | OK | NETWORKING... (truncated) | 2026/10/20 08:08:35 | DC-Agent |
| 192.168.26.10 | TEST1 | NETWORKINGWIT... (truncated) | Not Veri... (truncated) | NETWORKING... (truncated) | 2026/10/20 07:47:11 | DC-Agent |
- Details of selected entry:
  - IP Address: 192.168.26.10
  - Workstation: TEST1
  - User: EXAMPLE\T2
  - Group: EXAMPLE/FSSO-GROUP+EXAMPLE/DOMAIN USERS+EXAMPLE/USERS
  - Status: Not Verified
  - Time: 2026/10/20 07:47:11
  - Type: DC-Agent
  - Port Range: (empty)
- Bottom: No Filter; buttons Test Workstation, Clear User Cache, Refresh Now, Close
<!-- /img-text:35 -->
The Collector has learned t2 at 192.168.26.10 through the DC Agent.
4  Prepare the second Collector
For redundancy, install FSSO_Setup_5.0.0328_x64.exe on the second domain-joined Windows server, 10.71.10.215, using the earlier Collector installation steps. Configure the same monitored domain, group filters and relevant settings.
Each Collector maintains its own login database. Both must receive reports continuously, which is why both addresses were added to the DC Agent. Adding a second Collector only on FortiGate would not keep its user information up to date.
<!-- img-text:36 -->
GUI screenshot (Windows, second Collector): Fortinet Single Sign On Agent Configuration > Select Domain Controllers for Monitoring User Logon Event
- Working Mode: (selected) DC Agent Mode (Need to install an agent on Domain Controller); Polling Mode (Polling logon sessions from Domain Controller) not selected, its sub-options greyed
- Domain controller monitored by this collector agent: [x] EXAMPLE/AD.example.com
- [ ] Disable RDP Override
- Buttons: Uncheck All, OK, Cancel
- Background DC Agent Status: 10.62.7.21, time partially visible "[UNREADABLE]/20 08:16:18"
<!-- /img-text:36 -->
The second Collector also uses DC Agent Mode and monitors the same DC.
<!-- img-text:37 -->
GUI screenshot (Windows, second Collector): Fortinet Single Sign On Agent Configuration > Show Monitored DCs > DC Agent Status
- Active DC Agents: 1
| IP Address | # Logon Events | Last Logon Event Received | Received at |
|---|---|---|---|
| 10.62.7.21 | 83 | AD/KEEPALIVE/5.0.0328 | 2026/10/20 08:16:18 |
- Buttons: Select DC to Monitor..., Refresh Now, Close
<!-- /img-text:37 -->
```
Show Monitored DCs confirms reports reaching the second Collector.
```
<!-- img-text:38 -->
GUI screenshot (Windows, second Collector): Fortinet Single Sign On Agent Configuration > Show Logon Users > Logon users list
- Currently logon users: 2
| IP address | Workstation | Domain\user | Status | Group | Time | Type |
|---|---|---|---|---|---|---|
| 192.168.26.10 | TEST1 | NETWORKINGWIT... (truncated) | Not Veri... (truncated) | NETWORKING... (truncated) | 2026/10/20 07:47:14 | DC-Agent |
| 10.71.10.215 | COLLECTOR-2 | NETWORKINGWIT... (truncated) | OK | NETWORKING... (truncated) | 2026/10/20 08:14:53 | DC-Agent |
- Details of selected entry:
  - IP Address: 192.168.26.10
  - Workstation: TEST1
  - User: EXAMPLE\T2
  - Group: EXAMPLE/FSSO-GROUP+EXAMPLE/DOMAIN USERS+EXAMPLE/USERS
  - Status: Not Verified
  - Time: 2026/10/20 07:47:14
  - Type: DC-Agent
  - Port Range: (empty)
- Bottom: No Filter; buttons Test Workstation, Clear User Cache, Refresh Now, Close
<!-- /img-text:38 -->
```
Show Logon Users confirms that the second Collector also knows t2 at 192.168.26.10.
```
5  Configure and test Collector failover
On the second Collector, enable Require authenticated connection from FortiGate and set its connection password. Enter that same password beside this Collector’s address on FortiGate. This shared secret is separate from the Windows service account password.
<!-- img-text:39 -->
GUI screenshot (Windows, second Collector): Fortinet Single Sign On Agent Configuration
- [x] Monitoring user logon events; [ ] Support NTLM authentication; Collector Agent Status: RUNNING
- Listening ports: FortiGate: 8000; FortiGate SSL: 8001; DC Agent: 8002; [ ] Enable SSL; DCAgent SSL: 8003; Preshared key: (empty)
- Logging: Log level: Warning; Log file size limit(MB): 10
- Authentication (red box): [x] Require authenticated connection from FortiGate; Password: <REDACTED> (masked)
- Timers: Workstation verify interval (minutes): 5; Dead entry timeout interval (minutes): 480; IP address change verify interval (seconds): 60; [ ] Cache user group lookup result; Cache expire in (minutes): 60
- Buttons: Advanced Settings, Save&close, Apply, Default, Help
<!-- /img-text:39 -->
Configure the shared secret for the FortiGate connection.
In Lab-VDOM1, edit the existing FSSO Agent on Windows AD connector. Keep 10.71.10.32 as the primary address, click + and add 10.71.10.215 with its password. Keep User group source set to Collector Agent.
<!-- img-text:40 -->
GUI screenshot (FortiGate): Security Fabric > External Connectors > Edit External Connector (FSSO Agent on Windows AD) > Connector Settings
- Name: Fsso-Collector
- Primary FSSO agent: 10.71.10.32 - password <REDACTED> (masked)
- FSSO agent: 10.71.10.215 - password <REDACTED> (masked)
- Trusted SSL certificate: disabled
- User group source: Collector Agent (selected) / Local
- Users/Groups: 1, View
<!-- /img-text:40 -->
Both Collector addresses are configured in one FortiGate connector.
A connector supports up to five Collectors and uses one at a time; it does not load-balance between them. To test failover, stop the FSSO Collector service on 10.71.10.32, or disconnect that server’s NIC. FortiGate should connect to 10.71.10.215.
```
diagnose debug authd fsso server-status
```
Run the command in Lab-VDOM1 and confirm that the connected address changes to 10.71.10.215. Test a fresh client login, then restore the first Collector. FortiGate normally stays with the working secondary until that connection fails. This protects against a Collector failure; the lab still has only one DC.
Part 3  FortiGate agentless polling
In this method, FortiGate reads login events directly from DC 10.62.7.21 over SMB and uses LDAP to look up the user’s AD groups. No Collector or DC Agent is required in this path. The resulting user and IP mapping can still be used in firewall policies and policy routes.
Fortinet documents Kerberos events 4768 and 4769 for agentless polling. Do not assume it provides the same event coverage as Collector polling. It also places polling work on FortiGate and lacks the Collector’s workstation and dead-entry checks. These limits matter in busy domains and when users log off or change IP addresses.
1  Prepare the account and network access
Two permissions are involved: reading the AD directory through LDAP and reading the DC’s Security log for polling. A successful LDAP connection proves the directory connection works; it does not prove that Security-log access is allowed.
The final lab configuration below shows forti in Domain Users and Event Log Readers. On the DC, use Active Directory Users and Computers > Builtin > Event Log Readers > Members to add the account if required. Domain Admin membership is not needed just to read the log; effective access also depends on any Windows policies restricting remote access.
<!-- img-text:41 -->
GUI screenshot (Windows): Active Directory Users and Computers > forti Properties > Member Of
| Name | Active Directory Domain Services Folder |
|---|---|
| Domain Users | example.com/Users |
| Event Log Readers | example.com/Builtin |
- Primary group: Domain Users
- Text: "There is no need to change Primary group unless you have Macintosh clients or POSIX-compliant applications."
- Buttons: Add..., Remove, Set Primary Group (disabled), OK, Cancel, Apply (disabled), Help (disabled)
<!-- /img-text:41 -->
The final forti account membership includes Event Log Readers.
Allow FortiGate to reach the DC on TCP 445 for polling and TCP 636 for the LDAPS connection used here. Keep DNS resolution and system time correct, and enable successful Kerberos authentication auditing on the DC. The client must authenticate against the DC; an offline sign-in using cached credentials does not create a new event there.
The learned client IP must match the traffic source FortiGate evaluates. In this lab, the client reaches AD without NAT and appears as 192.168.26.10. Before validating agentless results, disconnect the old Collector connector or stop both Collectors so they cannot supply the test identity.
2  Configure the LDAP connection
In Lab-VDOM1, go to User & Authentication > LDAP Servers. Create or reuse example-AD and test the connection. The screenshot shows the working LDAPS configuration.
<!-- img-text:42 -->
GUI screenshot (FortiGate): User & Authentication > LDAP Servers > Edit LDAP Server
- Notice: "Changing the LDAP server will reset the current username and password."
- Name: example-AD
- Server IP/Name: 10.62.7.21
- Server Port: 636
- Common Name Identifier: sAMAccountName
- Distinguished Name: DC=example,DC=com (Browse)
- Exchange server: disabled
- Bind Type: Regular (options: Simple, Anonymous, Regular)
- Username: forti@example.com
- Password: <REDACTED> (masked)
- Secure Connection: enabled
- Protocol: LDAPS (options: STARTTLS, LDAPS)
- Certificate: enabled, CA_Cert_1
- Server identity check: disabled
- Connection status: Successful
- Buttons: Test Connectivity, Test User Credentials
<!-- /img-text:42 -->
LDAPS connection to the DC using forti@example.com.
Name — example-AD is the local label selected later in the polling connector.
Server IP/Name and Port — 10.62.7.21 and 636 in this lab. LDAP normally uses 389; LDAPS uses 636. Global Catalog ports are 3268, or 3269 with TLS, when a forest-wide directory search is needed.
Common Name Identifier — sAMAccountName lets FortiGate search AD using the account’s short login name.
Distinguished Name — DC=example,DC=com sets the search base to this domain. Browse can populate it.
Bind Type — Select Regular so FortiGate connects using the service account forti@example.com and searches AD for users and their groups. Simple authenticates directly with the end user’s credentials without searching the directory’s subfolders. Anonymous connects without credentials.
Username and Password — forti@example.com and its password. This account needs directory read access.
Secure Connection and Protocol — LDAPS starts TLS on port 636. STARTTLS upgrades an LDAP connection, normally on port 389.
Certificate — CA_Cert_1 is the issuing CA trusted for the DC’s certificate. Server identity check is off in the screenshot; when enabled, the configured server name or IP must match the certificate’s identity.
Exchange server — leave disabled; Exchange integration is not needed for this lab.
Test Connectivity checks the LDAP connection and bind. Test User Credentials checks a specified user’s credentials. Successful here does not confirm event-log polling permissions.
<!-- img-text:43 -->
GUI screenshot (FortiGate): User & Authentication > LDAP Servers > Edit LDAP Server > Test User Credentials
- Username: forti
- Password: <REDACTED> (masked)
- Connection status: Successful
- User credentials: Successful
<!-- /img-text:43 -->
3  Create the polling connector
Go to Security Fabric > External Connectors > Create New > Poll Active Directory Server in Lab-VDOM1.
<!-- img-text:44 -->
GUI screenshot (FortiGate): Security Fabric > External Connectors > Create New > Poll Active Directory Server (New External Connector)
- Connector Settings (all empty in this screenshot): Server IP/Name, User, Password, LDAP server (drop-down)
- Enable polling: enabled
<!-- /img-text:44 -->
Create the connector that lets FortiGate poll the DC directly.
Server IP/Name: 10.62.7.21. User: forti@example.com. Password: the forti account password. Select example-AD as the LDAP server and leave Enable polling on.
The User field supplies the credentials used to read Security events. The LDAP server object supplies the directory connection for group lookups. The lab uses UPN format; DOMAIN\user is also a valid format when the correct NetBIOS domain name is supplied.
4  Select the AD group
Click Edit beside Users/Groups. Open Groups, select fsso-group, right-click and choose Add Selected. Check the Selected tab, click OK and save the connector. Highlighting a row alone does not add it.
<!-- img-text:45 -->
GUI screenshot (FortiGate-70G, v7.6.6, VDOM: Lab-VDOM1): Security Fabric > External Connectors > New External Connector (Poll Active Directory Server) > Users/Groups
- Browser URL: https://10.71.10.82/ng/external-connector/edit?vdom=Lab-VDOM1
- Left pane: Show subtree enabled; tree root DC=example,DC=com
- Custom LDAP filter: (objectClass=*) (Apply)
- Tabs: Users, Groups (selected), Organizational Units, Custom, Selected; button Add All Results
- Groups list (ID = Name): Enterprise Key Admins, Enterprise Read-only Domain Controllers, Event Log Readers, fsso-group (highlighted), Group Policy Creator Owners, Guests, Hyper-V Administrators, IIS_IUSRS, Incoming Forest Trust Builders, Key Admins, Network Configuration Operators, Performance Log Users, Performance Monitor Users, Pre-Windows 2000 Compatible Access, Print Operators, Protected Users, RAS and IAS Servers, RDS Endpoint Servers, RDS Management Servers, RDS Remote Access Servers, Read-only Domain Controllers (cut off)
- Footer: 60% 49
- Background connector: Users/Groups 0
- Buttons: OK, Cancel
<!-- /img-text:45 -->
Select fsso-group for this group-based test.
In this lab, the original filter contained the individual DNs of t1, t2 and t3, and no users were learned. Replacing that selection with fsso-group and generating a fresh domain login resolved the issue. Use the AD group here and confirm that the test users belong to it.
5  Verify the polling connection
After saving, the Active Directory Connector should show connected. This confirms the connection is up; verify the learned user separately.
<!-- img-text:46 -->
GUI screenshot (FortiGate-70G): Security Fabric > External Connectors
- Endpoint/Identity: Active Directory Connector, 10.62.7.21, enabled, status up (green arrow)
- Buttons: Create New, Edit, Delete
<!-- /img-text:46 -->
The agentless connector is online against DC 10.62.7.21.
Run the following command in Lab-VDOM1. The excerpt records the earlier test before the group filter was corrected.
```
diagnose debug fsso-polling detail

AD Server Status(connected):
ID=1, name(10.62.7.21), ip=10.62.7.21, source(security),
       users(IPv4:0, IPv6:0), username=forti@example.com
read log eof=1, latest logon timestamp: Tue Oct 20 06:04:55 2026
polling frequency: every 10 second(s), success(27), fail(0)
Group Filter: CN=t1,...+CN=t2,...+CN=t3,...
```
Connected and success(27), fail(0) show successful polling. source(security) identifies the log being read, and eof=1 means the poller has reached its end. The zero user count means no user mapping was learned at that point; it does not mean polling failed.
The Group Filter line records the individual-user selection used in that unsuccessful test. After choosing fsso-group, check that the filter shows its group DN and generate a new login.
Check the learned identities
```
diagnose debug authd fsso list
diagnose firewall auth list
```
The first command lists FSSO login mappings. The second shows firewall authentication entries. The attempted command diagnose debug fsso-polling user-list was rejected on this build; use the commands above.
If polling is connected but the user list is empty, check the selected group, user membership, successful login events on the DC and LDAP lookup status. A green connector alone does not verify all of these.
6  Confirm the client identity
Sign out of the domain-joined client at 192.168.26.10 and sign in again as t1 while the DC is reachable. Use a full sign-out and sign-in for this test; a lock and unlock may not generate the required new authentication event.
Open Dashboard > Users & Devices > Firewall Users and inspect the username, IP address, group and authentication method. Use Show all FSSO Logons if needed.
<!-- img-text:47 -->
GUI screenshot (FortiGate, VDOM: Lab-VDOM1): Dashboard > Users & Devices > Firewall Users
- Method widget: Fortinet Single Sign... 1 (1 Total)
- User Group widget: CN=fsso-group,CN... 1 (1 Total)
- Buttons: Deauthenticate, Show all FSSO Logons; view Firewall (selected) / Proxy
| User Name | IP Address | User Group | Duration | Traffic Volume | Method |
|---|---|---|---|---|---|
| t1 | 192.168.26.10 | CN=fsso-group,CN=Users,DC=example,DC=com | 17s | 1.01 KiB | Fortinet Single Sign-On |
<!-- /img-text:47 -->
t1 is associated with 192.168.26.10 and fsso-group through FSSO.
Repeat the test with t2. Confirm that the mapping changes to the new user at the same client address.
<!-- img-text:48 -->
GUI screenshot (FortiGate, VDOM: Lab-VDOM1): Dashboard > Users & Devices > Firewall Users
- Method widget: Fortinet Single Sign... 1 (1 Total)
- User Group widget: CN=fsso-group,CN... 1 (1 Total)
- Buttons: Deauthenticate, Show all FSSO Logons; view Firewall (selected) / Proxy
| User Name | IP Address | User Group | Duration | Traffic Volume | Method |
|---|---|---|---|---|---|
| t2 | 192.168.26.10 | CN=fsso-group,CN=Users,DC=example,DC=com | 14s | 24.22 KiB | Fortinet Single Sign-On |
<!-- /img-text:48 -->
After the next domain login, the client is identified as t2.
Agentless polling does not perform the Collector’s workstation or dead-entry checks. Logging off Windows therefore does not guarantee immediate removal of the mapping. Do not apply the Collector’s 480-minute dead-entry timer to this method.
7  Create the FortiGate group for policy routing
Go to User & Authentication > User Groups > Create New. Name the group FSSO-PBR, select Fortinet Single Sign-On (FSSO), and add the fsso-group entry received through the local polling connector.
<!-- img-text:49 -->
GUI screenshot (FortiGate): User & Authentication > User Groups > Create New (New User Group)
- Name: FSSO-PBR
- Type: Fortinet Single Sign-On (FSSO) selected (options: Firewall, Fortinet Single Sign-On (FSSO), RADIUS Single Sign-On (RSSO), Guest)
- Members: CN=fsso-group,CN=Users,DC=ne (truncated in field)
- Side panel: API Preview, Edit in CLI, Relevant Documentation, Video Tutorials, Join the Discussion
<!-- /img-text:49 -->
FSSO-PBR references the AD group learned through agentless polling.
8  Apply the group to the policy route
FortiOS 7.6.3 introduced user and group matching in policy routes. In Lab-VDOM1, the second rule matches FSSO-PBR and sends traffic entering Inside through npu0_vlink50.1 to 192.168.50.2 on the root VDOM.
<!-- img-text:50 -->
```
FortiGate-70G (vdom) # edit Lab-VDOM1
current vf=Lab-VDOM1:1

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

FortiGate-70G (1) # next

FortiGate-70G (policy) # edit 2
new entry '2' added

FortiGate-70G (2) # set input-device "Inside"

FortiGate-70G (2) # set gateway 192.168.50.2

FortiGate-70G (2) # set output-device "npu0_vlink50.1"

FortiGate-70G (2) # set groups
*name    Group name.
CaptivePortal-Group     group
FSSO-PBR        group
SSO_Guest_Users group
group2  group

FortiGate-70G (2) # set groups FSSO-PBR

FortiGate-70G (2) # next

FortiGate-70G (policy) # end
```
<!-- /img-text:50 -->
Policy route 2 uses FSSO-PBR. The earlier captive portal rule remains a separate entry.
The policy route selects the path; firewall policies must still allow it. In this lab, Lab-VDOM1 permits traffic into the VDOM link, and the root VDOM permits Internet access and applies SNAT to its WAN address, 10.71.10.82.
Generate new traffic from the client and inspect Log & Report > Forward Traffic. Check the username, matched firewall policy and outgoing interface. The screenshot shows t3 at 192.168.26.10 accepted by permit-Inside-PC-To-Root-VDOM.
<!-- img-text:51 -->
GUI screenshot (FortiGate-70G, VDOM: Lab-VDOM1): Log & Report > Forward Traffic
- Filter: Application Name !== DNS, RDP,; log source: Memory
| Date/Time | Source | Device | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|---|
| 2026/10/20 06:21:39 | t3 (192.168.26.10) | TEST1 | 10.71.10.63 | SSL_TLSv1.2 | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:34 | t3 (192.168.26.10) | TEST1 | 10.71.10.63 | SSL_TLSv1.2 | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:31 | t3 (192.168.26.10) | TEST1 | 203.0.113.6 (www.google.com) | Google.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:31 | t3 (192.168.26.10) | TEST1 | 203.0.113.6 (www.google.com) | Google.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:31 | t3 (192.168.26.10) | TEST1 | 203.0.113.6 (www.google.com) | Google.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 203.0.113.7 (usersync.samplicio.us) | HTTP.BROWSER_Chrome | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 203.0.113.8 (dpm.demdex.net) | HTTP.BROWSER_Chrome | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 203.0.113.9 (ads.samba.tv) | HTTP.BROWSER_Chrome | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 203.0.113.10 (loadus.exelator.com) | HTTP.BROWSER_Chrome | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 203.0.113.11 (images-na.ssl-images-amazon.com) | Amazon.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 10.71.10.63 | SSL_TLSv1.2 | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 203.0.113.12 (fls-na.amazon.com) | Amazon.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 203.0.113.13 (cookie-matching.mediarithmics.com) | HTTP.BROWSER_Chrome | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
| 2026/10/20 06:21:29 | t3 (192.168.26.10) | TEST1 | 203.0.113.12 (fls-na.amazon.com) | Amazon.Services | Accept (UTM Allowed) | permit-Inside-PC-To-Root-VDOM (2) |
<!-- /img-text:51 -->
The forward-traffic log identifies t3 and shows the policy permitting traffic toward the root VDOM.

---
topic: "FortiGate-Captive-Portal-Final"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate-Captive-Portal-Final

FortiGate Captive Portal
1. What a captive portal is
A captive portal is a web login page that FortiGate uses to authenticate users before allowing access to the Internet or internal services.
The FortiGate intercepts the first web request from an unauthenticated client and redirects it to a login page; once the user authenticates against a user group, their session is tagged with that user and their traffic is allowed per the firewall policies.
Key fact to keep in mind throughout: the portal only intercepts HTTP/HTTPS to show the login page. It does not, by itself, block other protocols — what happens to non-web traffic (DNS, ping, etc.) is decided by your firewall policy, not by the portal.
2. Two ways to deploy it
FortiGate can require authentication on the client-facing interface or through a firewall policy. The difference is where you apply the login requirement.
Interface-based captive portal
Enable captive portal on the interface connected to the clients. Users must authenticate before their traffic can pass through that interface, except for traffic covered by configured exemptions. After login, firewall policies still determine what they can access.
Go to Network → Interfaces, edit the client-facing interface, and enable Security mode → Captive Portal. The interface role must be LAN or Undefined.
Under Authentication portal, select Local to host the login page on FortiGate, or External to use a portal hosted on another server, such as FortiAuthenticator. An external portal can provide a separate guest login or registration page, while FortiGate continues to control network access.
Under User access, choose:
Restricted to Groups: Users enter a username and password. They must authenticate successfully and belong to one of the selected user groups.
Allow all: For the built-in portal, users see a terms-of-use page and must accept it to continue, without entering a username and password. This does not mean unrestricted Internet access—firewall policies still determine which traffic is allowed.
Configure any exemptions and choose whether users return to their original website or a specific URL afterward.
Here I chose the original website but if your company needs to redirect to a specific website you can just type the url by choosing a specific url.
<!-- img-text:1 -->
GUI screenshot: Network > Interfaces > Edit Interface
- Role: LAN
- Address > Addressing mode: Manual (options Manual / IPAM / DHCP / PPPoE)
- IP/Netmask: 192.168.26.254/255.255.255.0
- Create address object matching subnet: enabled; Name: Inside address; Destination: 192.168.26.0/24
- Secondary IP address: disabled
- Administrative Access IPv4: PING checked; HTTPS, HTTP (greyed), FMG-Access, SSH, SNMP, FTM, RADIUS Accounting, Security Fabric Connection, Speed Test, SCIM unchecked
<!-- /img-text:1 -->
<!-- img-text:2 -->
GUI screenshot: Network > Interfaces > Edit Interface (red arrow points at the Security mode toggle)
- Security mode: enabled, Captive Portal
- Authentication portal: Local (other option: External)
- User access: Restricted to Groups (other option: Allow all)
- User groups: CaptivePortal-Group, group2
- Redirect after Captive Portal: Original Request (other option: Specific URL)
- Network Exemptions table (ID, Source address, Destination address, Service): "No results"
<!-- /img-text:2 -->
Policy-based captive portal
With this method, you do not need to enable captive portal on the interface. Instead, add a user or group to the source criteria of a firewall policy.
For example, an Inside-to-Internet policy can allow web access only to members of portal-grp. When an unauthenticated user tries to browse the Internet and authentication is required by that policy, FortiGate displays the captive portal login page. After login, the user must belong to the permitted group, and the traffic must meet the policy’s other conditions.
In Policy & Objects → Firewall Policy, configure the interfaces, source address, destination, services and schedule, then add portal-grp under Source.
Example allowing authenticated web browsing with interface-based SNAT:
```
config firewall policy
    edit 0
        set name "Authenticated-Web-Access"
        set srcintf "<inside-if>"
        set dstintf "<internet-if>"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "HTTP" "HTTPS"
        set groups "portal-grp"
        set nat enable
    next
end
```
Replace the interface names and use an existing user group. A disclaimer is optional; it is not required to display the login page.
Two points matter when using this method:
DNS must work before login create a separate DNS policy above the authentication policy, without a user or group requirement.
A lower policy can allow access without login. By default, FortiGate can continue checking policies when the user is unauthenticated. If a lower policy permits the same traffic without authentication, the user may get access without seeing the portal.
To force authentication when traffic reaches a matching user-based policy, configure:
```
config user setting
    set auth-on-demand always
end
```
This setting affects authentication behavior throughout the current VDOM, so review the other user-based policies before changing it.
3. Identity (what the portal checks logins against)
When a user enters their username and password on the captive portal, FortiGate checks those credentials against a local account or a configured authentication server, such as LDAP or RADIUS. The selected user group determines who is allowed to authenticate.
<!-- img-text:3 -->
GUI screenshot: User & Authentication > User Definition > Create New > Users/Groups Creation Wizard
- Steps: 1 User Type, 2 Login Credentials, 3 Contact Info, 4 Extra Info
- User Type list: Local User (selected), Remote RADIUS User, Remote TACACS+ User, Remote LDAP User, FSSO, FortiNAC User, SAML User
<!-- /img-text:3 -->
For this lab, I created a local user on FortiGate and added it to a Firewall user group. This account is separate from the account used to log in to the client PC; the usernames do not need to match.
navigate to Users & Authentication and click create new:
<!-- img-text:4 -->
GUI screenshot: Users/Groups Creation Wizard, step 2 Login Credentials
- Username: test3
- Password: <REDACTED> (masked in the screenshot)
<!-- /img-text:4 -->
<!-- img-text:5 -->
GUI screenshot: Users/Groups Creation Wizard, step 4 Extra Info
- User Account Status: Enabled (other option: Disabled)
- User Group: toggle disabled
<!-- /img-text:5 -->
<!-- img-text:6 -->
GUI screenshot: Users/Groups Creation Wizard, step 3 Contact Info
- Two-factor Authentication: toggle disabled
<!-- /img-text:6 -->
```
Click ok and create the local user.
Then navigate to user groups
```
<!-- img-text:7 -->
GUI screenshot: User & Authentication > User Groups > New User Group
- Name: (empty)
- Type: Firewall (selected); other options: Fortinet Single Sign-On (FSSO), RADIUS Single Sign-On (RSSO), Guest
- Members: (empty, + to add)
<!-- /img-text:7 -->
<!-- img-text:8 -->
GUI screenshot: User & Authentication > User Groups > Edit User Group
- Name: CaptivePortal-Group
- Type: Firewall
- Members: user1, test1
<!-- /img-text:8 -->
To check the group configuration, run:
```
get user group
```
For centrally managed accounts, configure LDAP or RADIUS and reference the required remote users or groups. FSSO works differently: it learns the user’s identity, IP address and group membership from an existing network login, allowing access through the appropriate policies without asking the user to enter their credentials again.
4. Authentication settings (config user setting)
<!-- img-text:9 -->
GUI screenshot (FortiGate-70G): User & Authentication > Authentication Settings
- Authentication scheme: toggle disabled
- Captive portal type: FQDN (other option: IP)
- Captive portal: toggle disabled
- User Authentication Options > Authentication timeout: 5 minutes
- Protocol support: HTTP, HTTPS, FTP, TELNET all checked
- HTTP redirect: enabled
- Certificate: enabled, Captive_Portal
<!-- /img-text:9 -->
This is where the portal certificate, HTTPS behaviour, and timeouts live. The GUI page is User & Authentication > Authentication Settings; a few keys (notably auth-ca-cert) are CLI-only.
Go to User & Authentication → Authentication Settings in the VDOM where the captive portal is configured.
For this lab:
Certificate: Select Captive_Portal. FortiGate presents this certificate when the browser opens the HTTPS login page.
HTTP redirect: Enable it so users are sent to the HTTPS login page even when they initially browse to an HTTP website.
Authentication timeout: Leave it at 5 minutes. With the default idle timeout, users must authenticate again after five minutes without traffic that refreshes their authentication timer. This is not a fixed five-minute browsing limit.
Protocol support: Select the protocols that can trigger an authentication challenge. These checkboxes do not replace firewall policies or define which services users may access.
The corresponding CLI configuration is:
```
config user setting
    set auth-cert "Captive_Portal"
    set auth-ca-cert "Captive_Inspection_CA"
    set auth-secure-http enable
    set auth-timeout-type idle-timeout
    set auth-timeout 5
end
```
The auth-ca-cert setting is configured through the CLI. It selects the signing CA FortiGate uses when intercepting an unauthenticated client’s initial HTTPS request to send a login redirect. This CA must have its private key on FortiGate, and the client must trust its certificate chain. Selecting it here does not enable ongoing deep inspection after login.
Portal hostname
Configure the hostname that clients will use to reach the login page:
```
config firewall auth-portal
    set portal-addr "captive.example.com"
end
```
The hostname must match the portal certificate’s SAN and resolve on the client to 192.168.26.254. In this lab, the client’s hosts file provides that mapping.
The default authentication ports are HTTP 1000 and HTTPS 1003. They are controlled by auth-http-port and auth-https-port under config system global.
This setting applies within the current VDOM. Its effect on policy matching is explained in the policy-based configuration section.
Optional keepalive page and logout
Keepalive is disabled by default. Enabling it displays a page with a Logout button after authentication. While that page remains active, its keepalive requests can prevent the user’s authentication from expiring due to inactivity.
With VDOMs enabled, configure this from the top-level CLI:
```
config global
    config system global
        set auth-keepalive enable
    end
end
```
This is a global setting, so it is not limited to VDOM1.
## 5 Certificates for the portal and the initial HTTPS request
A browser must complete the TLS handshake before FortiGate can redirect an HTTPS request. If an unauthenticated user opens an HTTPS website, FortiGate may present a replacement certificate for that website. The browser shows a warning if it does not trust the issuer or the certificate does not match the hostname. The certificate used for this initial connection has a different role from the certificate used by the login page.
auth-cert selects the portal’s server certificate when auth-ca-cert is not configured. In this lab, Captive_Portal is issued for captive.example.com using the Microsoft CA Web Server template. When auth-ca-cert is configured, it takes priority and can also generate the certificate presented by the portal. The browser screenshot in section 7 shows this behaviour.
auth-ca-cert identifies a signing CA certificate and its private key on FortiGate. FortiGate uses it to generate a replacement certificate for the HTTPS website requested before login. In this lab, Captive_Inspection_CA is issued using the Subordinate Certification Authority template. Importing the root CA’s public certificate alone cannot provide this signing function.
### 5.1 Create and sign the portal certificate
In the VDOM that runs the portal, open System > Certificates. If the menu is hidden, enable certificate visibility from the global context:
```
config global
    config system global
        set gui-certificates enable
    end
end
```
Open Certificates in the portal VDOM.
<!-- img-text:10 -->
GUI screenshot (FortiGate-70G): left menu System expanded (Replacement Messages, Feature Visibility, Certificates); red arrow points at System > Certificates.
<!-- /img-text:10 -->
Select Generate CSR. Use Captive_Portal as the certificate name, select Domain Name, and enter captive.example.com. Add the same hostname as a DNS SAN. Use RSA, 2048 bits, and File Based enrollment for this lab. Enter the organisation details if required by your CA.
Start a certificate signing request from the Certificates page.
<!-- img-text:11 -->
GUI screenshot (FortiGate-70G, v7.6.6): System > Certificates, VDOM: Lab-VDOM1, browser URL https://10.71.10.82/ng/system/certificate?vdom=Lab-VDOM1
- Create/Import menu opened (highlighted): Certificate, Generate CSR (red arrow), CA Certificate, Remote Certificate, CRL
- Certificate list includes:

| Name | Subject | Issuer | Expires |
|---|---|---|---|
| Captive_Inspection_CA | CN = ssl-inspection.example.com | Lab-CA | 2028/10/14 01:58:25 |
| Captive_Portal | CN = captive.example.com | Lab-CA | 2028/10/13 00:57:13 |
| Fortinet_Factory, Fortinet_Factory_Backup, Fortinet_GUI_Server, Fortinet_SSL, Fortinet_SSL_DSA1024/DSA2048/ECDSA256/ECDSA384/ECDSA521/ED448/ED25519/RSA1024/RSA2048/RSA4096 | C = US, ST = California, L = Sunnyvale, O = Fortinet ... | Fortinet | various |
<!-- /img-text:11 -->
Portal CSR: the hostname and DNS SAN identify the login page.
<!-- img-text:12 -->
GUI screenshot: System > Certificates > Generate Certificate Signing Request
- Certificate Name: Captive_Portal
- Subject Information > ID Type: Domain Name (options Host IP / Domain Name / E-Mail); Domain Name: captive.example.com
- Optional Information: Organization Unit, Organization, Locality(City), State / Province, E-Mail empty; Country / Region toggle disabled
- Subject Alternative Name: DNS:captive.example.com
- Password for private key: <REDACTED> (masked)
- Key Type: RSA; Key Size: 2048 Bit
- Enrollment Method: File Based (other option: Online SCEP)
<!-- /img-text:12 -->
Click OK and download the CSR. FortiGate keeps the matching private key; only the CSR goes to the Microsoft CA.
On the Microsoft CA web enrollment page, submit the CSR as an advanced certificate request. Select the Web Server template, submit the request, and download the issued certificate, in Base-64 format.
Submit the portal CSR using the Web Server template.
<!-- img-text:13 -->
Web screenshot: Microsoft Active Directory Certificate Services -- Lab-CA, page "Submit a Certificate Request or Renewal Request"
- Saved Request: base-64-encoded CSR pasted (ends with "-----END CERTIFICATE REQUEST-----"; CSR body not transcribed); red arrow
- Certificate Template: Web Server (highlighted with red box and arrow)
- Additional Attributes: empty
- Button: Submit >
<!-- /img-text:13 -->
Back on FortiGate, choose Create/Import > Certificate, then Import Certificate > Local Certificate. Upload the signed certificate. FortiGate matches it to the pending CSR and the private key already stored on the device; there is no need to import that private key again.
Open the certificate import wizard.
<!-- img-text:14 -->
GUI screenshot (FortiGate-70G): System > Certificates, VDOM: Lab-VDOM1. Create/Import menu opened; red arrow points at "Certificate". Captive_Portal (CN = captive.example.com, Issuer Lab-CA, Expires 2028/10/13 00:57:13) visible at the bottom of the list.
<!-- /img-text:14 -->
Choose the option to import an existing certificate.
<!-- img-text:15 -->
GUI screenshot: Create Certificate wizard, step 1 Choose Method (steps: Choose Method, Certificate Details, Create Certificate, Review)
- Automatically Provision Certificate: "Use Let's Encrypt and the ACME protocol to automate certificate creation and maintenance. You will need to enable DDNS or purchase a domain." (button Use Let's Encrypt, greyed)
- Generate New Certificate: "FortiGate can generate a certificate using our self-signed CA: Fortinet_CA_SSL" / "Using a server certificate from a trusted CA is strongly recommended." (button Generate Certificate)
- Import Certificate: "Import an existing certificate via file upload." Red arrow points at the Import Certificate button.
<!-- /img-text:15 -->
Upload the certificate issued by the Microsoft CA.
<!-- img-text:16 -->
GUI screenshot: Create Certificate wizard, step 2 Certificate Details > Import Certificate
- Type: Local Certificate (other options: PKCS #12 Certificate, Certificate)
- Certificate file: Captive-Cert-Webserver.cer (1.95 KiB)
<!-- /img-text:16 -->
The import wizard confirms that the certificate was imported.
<!-- img-text:17 -->
GUI screenshot (FortiGate-70G): System > Certificates, VDOM: Lab-VDOM1, Create Certificate wizard step 4 Review > Import Certificate: "Certificate has been imported." Captive_Portal now appears under Local Certificate in the background list.
<!-- /img-text:17 -->
The signed portal certificate appears in the certificate list.
<!-- img-text:18 -->
GUI screenshot (FortiGate-70G): System > Certificates, VDOM: Lab-VDOM1. Group "Local Certificate" (17) highlighted with red box; red arrow points at the new row:

| Name | Subject | Issuer | Expires |
|---|---|---|---|
| Captive_Portal | CN = captive.example.com | Lab-CA | 2028/10/13 00:57:13 |
<!-- /img-text:18 -->
Open the certificate details. Check the issuer, validity dates, and DNS SAN. The SAN must contain captive.example.com, which is the name clients will use to reach the portal.
Check the portal certificate details.
<!-- img-text:19 -->
GUI screenshot: Certificate Details for Captive_Portal
- Version: 3
- Subject CN: captive.example.com
- Issuer CN: Lab-CA
- Valid From: 2026/10/14 00:57:13 (UTC-8:00) US/Pacific; Valid To: 2028/10/13 00:57:13 (UTC-8:00) US/Pacific
- X509v3 Key Usage (warning icon): Digital Signature, Key Encipherment
- X509v3 Subject Alternative Name: DNS:captive.example.com
- X509v3 CRL Distribution Points: URI:ldap:///CN=Lab-CA,CN=CA,CN=CDP,CN=Public%20Key%20Services,CN=Services,CN=Configuration,DC=example,DC=com?certificateRevocationList?base?objectClass=cRLDistributionPoint
- Authority Information Access: CA Issuers - URI:ldap:///CN=Lab-CA,CN=AIA,CN=Public%20Key%20Services,CN=Services,CN=Configuration,DC=example,DC=com? (cut off)
- Serial number, SHA256 fingerprint and key identifiers are shown (not transcribed)
<!-- /img-text:19 -->
### 5.2 Create and sign the CA certificate for HTTPS redirection
Generate a second CSR for Captive_Inspection_CA. Use a distinct subject name, such as ssl-inspection.example.com. A DNS SAN is not needed for this CA certificate: its job is to sign certificates, rather than identify a website. Keep RSA, 2048 bits, and File Based enrollment. The Microsoft CA template determines whether the issued certificate is a CA.
Create a separate CSR for the signing CA.
<!-- img-text:20 -->
GUI screenshot (FortiGate-70G): System > Certificates > Generate Certificate Signing Request
- Certificate Name: Captive_Inspection_CA
- ID Type: Domain Name; Domain Name: ssl-inspection.example.com[m] (text cut off in field)
- Optional Information fields empty, including Subject Alternative Name; Country / Region toggle disabled
- Password for private key: <REDACTED> (masked)
- Key Type: RSA; Key Size: 2048 Bit
- Enrollment Method: File Based
<!-- /img-text:20 -->
Click OK and download this CSR. Submit it to the Microsoft CA using the Subordinate Certification Authority template. If the request is pending, an authorised CA administrator must issue it from Certification Authority > Pending Requests. Download the issued certificate.
Use the Subordinate Certification Authority template for this CSR.
<!-- img-text:21 -->
Web screenshot: Microsoft Active Directory Certificate Services -- Lab-CA, "Submit a Certificate Request or Renewal Request"
- Saved Request: base-64-encoded CSR pasted (ends with "-----END CERTIFICATE REQUEST-----"; CSR body not transcribed); red arrow
- Certificate Template: Subordinate Certification Authority (red box and arrow)
- Button: Submit >
<!-- /img-text:21 -->
Import the signed certificate as a Local Certificate so it is paired with the private key from its pending CSR. Do not import this certificate only as a trusted CA certificate; FortiGate needs its private key to sign replacement certificates.
Import the signed subordinate CA certificate as a Local Certificate.
<!-- img-text:22 -->
GUI screenshot: Create Certificate wizard, step 2 Certificate Details > Import Certificate
- Type: Local Certificate
- Certificate file: Inspection-CA.cer (1.89 KiB)
<!-- /img-text:22 -->
The subordinate CA certificate is now available on FortiGate.
<!-- img-text:23 -->
GUI screenshot (FortiGate-70G): System > Certificates, VDOM: Lab-VDOM1. Local CA Certificate (2): Fortinet_CA_SSL, Fortinet_CA_Untrusted. Local Certificate (17) list ends with:

| Name | Subject | Issuer | Expires | Status |
|---|---|---|---|---|
| Captive_Portal | CN = captive.example.com | Lab-CA | 2028/10/13 00:57:13 | Valid |
| Captive_Inspection_CA | CN = ssl-inspection.example.com | Lab-CA | 2028/10/14 01:58:25 | Valid |

Red box and arrow highlight Captive_Inspection_CA.
<!-- /img-text:23 -->
Check that Basic Constraints identifies the certificate as a CA (CA:TRUE) and that Key Usage includes Certificate Signing. The Microsoft CA template normally also includes CRL Signing.
Verify the subordinate CA certificate and its signing permissions.
<!-- img-text:24 -->
GUI screenshot: Certificate Details for the subordinate CA (Captive_Inspection_CA)
- Version: 3
- Subject CN: ssl-inspection.example.com (red box)
- Issuer CN: Lab-CA (red box)
- Valid From: 2026/10/14 01:48:25 (UTC-8:00) US/Pacific; Valid To: 2028/10/14 01:58:25 (UTC-8:00) US/Pacific
- X509v3 Basic Constraints (warning icon): CA:TRUE (red box)
- X509v3 Key Usage (warning icon): Digital Signature, Certificate Sign, CRL Sign ("Certificate Sign" in red box)
- X509v3 CRL Distribution Points: URI:ldap:///CN=Lab-CA,CN=CA,CN=CDP,CN=Public%20Key%20Services,CN=Services,CN=Configuration,DC=example,DC=com?certificateRevocationList?base?objectClass=cRLDistributionPoint
- Serial number, SHA256 fingerprint and key identifiers are shown (not transcribed)
<!-- /img-text:24 -->
### 5.3 Import the trust chain and configure the portal name
Import the root CA’s public certificate through Create/Import > CA Certificate. Import any intermediate CA certificates needed for the chain as well. These certificates provide trust and chain information; they do not give FortiGate the root CA’s private key.
Choose CA Certificate to import the root CA.
<!-- img-text:25 -->
GUI screenshot (FortiGate-70G): System > Certificates, VDOM: Lab-VDOM1. Create/Import menu opened; "CA Certificate" highlighted with red box and arrow. Captive_Portal and Captive_Inspection_CA (both issuer Lab-CA, Valid) at the bottom of the list.
<!-- /img-text:25 -->
Select File and upload the root CA certificate.
<!-- img-text:26 -->
GUI screenshot: Import CA Certificate
- Type: File (other option: Online SCEP), red arrow
- Upload: Root-CA-example.cer (red box)
<!-- /img-text:26 -->
The root CA appears in the CA certificate list.
<!-- img-text:27 -->
GUI screenshot (FortiGate-70G): System > Certificates, VDOM: Lab-VDOM1. Group "Remote CA Certificate" (5) highlighted:

| Name | Subject | Issuer | Expires | Status |
|---|---|---|---|---|
| Fortinet_Wifi_CA | C = US, O = DigiCert Inc, CN = DigiCert Global G2 TLS RSA SHA256 20... | DigiCert Inc | 2031/03/29 16:59:59 | Valid |
| Fortinet_CA | C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate A... | Fortinet | 2056/05/27 13:27:39 | Valid |
| Fortinet_Sub_CA | C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate A... | Fortinet | 2056/05/27 13:48:33 | Valid |
| Fortinet_CA_Backup | C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate A... | Fortinet | 2038/01/19 14:34:39 | Valid |
| CA_Cert_1 | DC = com, DC = example, CN = Lab-CA | Lab-CA | 2035/08/26 19:34:27 | Valid |

Red box and arrow highlight CA_Cert_1.
<!-- /img-text:27 -->
Check that the imported root CA is the expected issuer.
<!-- img-text:28 -->
GUI screenshot: Certificate Details for CA_Cert_1
- Version: 3
- Subject CN: Lab-CA
- Issuer: obscured by a tooltip ("certificate is embedded in the hardware at the factory and is unique to this unit.") [UNREADABLE]
- Valid From: 2025/08/26 19:24:28 (UTC-8:00) US/Pacific; Valid To: 2035/08/26 19:34:27 (UTC-8:00) US/Pacific
- X509v3 Key Usage: Digital Signature, Certificate Sign, CRL Sign
- X509v3 Basic Constraints (warning icon): CA:TRUE
- 1.3.6.1.4.1.311.21.1: Microsoft specific extension: ...
- Serial number, SHA256 fingerprint and subject key identifier are shown (not transcribed)
<!-- /img-text:28 -->
Every client must also trust the root CA. Domain-joined clients can receive it through Group Policy. On a non-domain client, import it into the appropriate trusted root store; some browsers use a separate certificate store.
Create a DNS A record for captive.example.com pointing to 192.168.26.254, the FortiGate interface facing the client. A hosts-file entry works for this lab, but only on the client where it is configured.
In the portal VDOM, select the certificates and portal hostname:
```
config user setting
    set auth-cert "Captive_Portal"
    set auth-ca-cert "Captive_Inspection_CA"
    set auth-secure-http enable
end
config firewall auth-portal
    set portal-addr "captive.example.com"
end
```
auth-secure-http redirects HTTP authentication to HTTPS. The default HTTPS authentication port is 1003; the portal hostname must resolve correctly and its certificate must be trusted.
auth-ca-cert is used for authentication-related HTTPS interception. It does not enable ongoing SSL deep inspection of users’ internet traffic. After login, a new connection normally receives the website’s own certificate unless the matching firewall policy also applies deep inspection. To test without the signing CA, use unset auth-ca-cert under config user setting, then log out and start a fresh connection. HTTP-triggered login can still use the trusted HTTPS portal, but an initial HTTPS request may show a warning or fail.
### 5.4 Keep HTTPS interception separate from deep inspection
For reliable testing, start with an explicit HTTP address such as http://example.com. A trusted portal certificate alone cannot fix a certificate error for a different website requested before login. HSTS prevents bypassing certificate errors, and some clients impose additional TLS restrictions.
If you also want FortiGate to decrypt traffic after login, create a deep-inspection profile under Security Profiles > SSL/SSH Inspection. Select a signing CA trusted by the clients, save the profile, and apply it to the intended firewall policy. The same subordinate CA can serve this role, but the profile must be configured separately.
Configure a separate SSL deep-inspection profile for traffic after login.
<!-- img-text:29 -->
GUI screenshot: Security Profiles > SSL/SSH Inspection > Edit SSL/SSH Inspection Profile
- Name: partly cut off at the top (appears to be For-CaptivePortal-Inspection)
- Enable SSL inspection of: Multiple Clients Connecting to Multiple Servers (red box); other option: Protecting SSL Server
- Inspection method: Full SSL Inspection (red box); other option: SSL Certificate Inspection
- CA certificate (warning icon): Captive_Inspection_CA (red box)
- Malicious certificates: Block; Untrusted SSL certificates: Allow; Server certificate SNI check: Enable
- Enforce SSL cipher compliance, Enforce SSL negotiation compliance, RPC over HTTPS, MAPI over HTTPS: disabled
- Protocol Port Mapping: Inspect all ports disabled; HTTPS 443, SMTPS 465, POP3S 995, IMAPS 993, FTPS 990 enabled; DNS over TLS 853 disabled
<!-- /img-text:29 -->
Apply the SSL/SSH inspection profile to the intended firewall policy.
<!-- img-text:30 -->
GUI screenshot: Policy & Objects > Firewall Policy > Edit Policy
- Firewall/Network Options: NAT enabled; IP pool configuration: Use Outgoing Interface Address; Source port translation: When port conflicts; Protocol options: default
- Security Profiles: AntiVirus, Web filter, DNS filter, IPS, File filter disabled
- Application control: enabled, g-default (red box)
- SSL inspection (warning icon): For-CaptivePortal-Inspection (red box and arrow)
- Decrypted traffic mirror: disabled
- Logging Options > Log allowed traffic: enabled, All sessions
<!-- /img-text:30 -->
With that profile applied, inspected websites can show certificates issued by your inspection CA even after authentication. That behaviour comes from the firewall policy’s inspection profile, not from the captive portal setting alone.
## 6 Test the login and redirection
Before testing, log the client out of the portal and start a fresh browser connection. Confirm that captive.example.com resolves to 192.168.26.254.
The portal hostname resolves to the client-facing FortiGate address.
<!-- img-text:31 -->
```
C:\Users\Administrator>ping captive.example.com

Pinging captive.example.com [192.168.26.254] with 32 bytes of data:
Reply from 192.168.26.254: bytes=32 time<1ms TTL=255
Reply from 192.168.26.254: bytes=32 time<1ms TTL=255
Reply from 192.168.26.254: bytes=32 time<1ms TTL=255
Reply from 192.168.26.254: bytes=32 time<1ms TTL=255

Ping statistics for 192.168.26.254:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms
```
<!-- /img-text:31 -->
1. Open an HTTP website, for example https://cisco.com. The client resolves the hostname and sends the request through FortiGate.
2. FortiGate detects that authentication is required and directs the browser to the captive portal login page. Depending on the FortiOS version and flow, this can be an HTTP redirect or an HTML page containing redirection logic. For HTTPS, TLS must succeed before an HTTP redirect can be delivered.
3. The browser resolves captive.example.com, connects to the portal, and displays the login form.
The browser displays the captive portal login page.
<!-- img-text:32 -->
Browser screenshot (Chrome): tab "Firewall Authentication", URL captive.example.com:1003/fgtauth?0202018fbe0fb0f6
- Fortinet banner
- "Authentication Required"
- "Please enter your username and password to continue."
- Fields: Username, Password; button: Continue
<!-- /img-text:32 -->
4. Check the portal certificate, then enter a username and password belonging to an allowed group.
Here the portal certificate is issued by ssl-inspection.example.com because auth-ca-cert takes priority over auth-cert.
<!-- img-text:33 -->
Browser screenshot: URL captive.example.com:1003/fgtauth?020d088cb71c936a, Certificate Viewer: captive.example.com (General tab)
- Issued To: Common Name (CN) captive.example.com (red box); Organisation (O) Fortinet Ltd.; Organisational Unit (OU) <Not part of certificate>
- Issued By: Common Name (CN) ssl-inspection.example.com (red box); Organisation (O) <Not part of certificate>; Organisational Unit (OU) <Not part of certificate>
- Validity Period: Issued On Wednesday, 14 October 2026 at 02:09:28; Expires On Thursday, 14 October 2027 at 02:09:33
- SHA-256 fingerprints for certificate and public key are shown (not transcribed)
<!-- /img-text:33 -->
5. After successful authentication, FortiGate associates the client IP address with the authenticated user. With Original Request selected, the browser returns to the requested website. Firewall policies still determine which traffic the user may access.
To see the authenticated user, add the Firewall Users monitor to the dashboard. Depending on the dashboard layout, it may already be available under Dashboard > Assets & Identities. Disable Show all FSSO Logons when you want to focus on directly authenticated firewall users.
Add the Firewall Users monitor to the dashboard.
<!-- img-text:34 -->
GUI screenshot: Dashboard > Add Monitor, section "User & Authentication"
- Tiles: Assets ("Monitor connected assets."), Assets - FortiClient, Firewall Users ("Monitor logged in users.", red box and arrow), FortiGuard Quota, Identities, Matched Devices, Top Admin Logins
- Other tiles visible above: FortiSandbox Files, Quarantine, Top Endpoint Vulnerabilities, Top Failed Authentication
<!-- /img-text:34 -->
The monitor shows the authenticated user, client IP address, and session details.
<!-- img-text:35 -->
GUI screenshot (FortiGate-70G): Dashboard > Firewall User Monitor, VDOM: Lab-VDOM1, view Firewall (other option: Proxy); button "Show all FSSO Logons"; Deauthenticate button greyed
- Charts: Method Firewall 1 total; User Group group2 1 total

| User Name | IP Address | User Group | Duration | Traffic Volume | Method |
|---|---|---|---|---|---|
| test2 | 192.168.26.10 | group2 | 3m 55s | 4.73 MiB | Firewall |

Red arrows point at each column value.
<!-- /img-text:35 -->
Select the user and choose Deauthenticate to remove the authentication entry. This is useful when repeating the login test. The user identity can also appear in traffic logs when logging is enabled on the matching policy.
Check the user identity and matching policy in the traffic log.
<!-- img-text:36 -->
GUI screenshot: Log & Report > Forward Traffic log (source: Memory), filter "Application Name !== DNS"; 1 - 500 / 4,617+ entries

| Date/Time | Source | Device | Destination | Application Name |
|---|---|---|---|---|
| 2026/10/16 04:16:50 | test2 (192.168.26.10) | WIN-290PL8AONI2 | 203.0.113.16 (www.cisco.com) | HTTP.BROWSER_Chrome |
| 2026/10/16 04:16:50 | test2 (192.168.26.10) | WIN-290PL8AONI2 | 203.0.113.17 (clientservices.googleapis.... | Google.Services |
| 2026/10/16 04:16:50 | test2 (192.168.26.10) | WIN-290PL8AONI2 | 203.0.113.18 (analytics.twitter.com) | Twitter |
| 2026/10/16 04:16:50 | test2 (192.168.26.10) | WIN-290PL8AONI2 | 8.8.4.4 (dns.google) | DNS.Over.HTTPS |
| 2026/10/16 04:16:50 | test2 (192.168.26.10) | WIN-290PL8AONI2 | 203.0.113.19 (mozilla-ohttp.fastly-edge.c... | HTTP.BROWSER_Chrome |
| ---omitted--- | | | | |
| 2026/10/16 04:16:48 | test2 (192.168.26.10) | WIN-290PL8AONI2 | 10.71.10.63 | SSL_TLSv1.2 |
| 2026/10/16 04:16:47 | 10.133.33.1 | | 10.71.10.216 | RDP |
| 2026/10/16 04:16:43 | test2 (192.168.26.10) | WIN-290PL8AONI2 | 10.71.10.201 | SSL_TLSv1.2 |

Log Details panel for the selected entry (203.0.113.19):
- General: Absolute Date/Time 2026-10-16; Last Access Time 04:16:50; Duration 373; Session ID 5938576; VDOM Lab-VDOM1; NAT Translation snat
- Source: Source 192.168.26.10; Source NAT IP 10.71.10.216; Source Port 59096; Source NAT Port 59096; Source Country/Region Reserved; Primary Source Mac 02:00:00:00:00:01; Device WIN-290PL8AONI2; Source Interface Inside; Source Host Name WIN-290PL8AONI2; OS Name Windows; User test2
- Destination: Destination 203.0.113.19; Destination Port 443; Destination Country/Region United States; Destination Interface port4
<!-- /img-text:36 -->
Operating systems also test connectivity using built-in HTTP probe URLs, such as Microsoft’s msftconnecttest service. These unencrypted probes can help the client discover the portal without first intercepting an HTTPS connection. Detection depends on the client and the network’s pre-login access rules.
## 7 Portal pages and customisation
Fortinet supports authentication pages, disclaimer pages, and combinations of the two. Wireless deployments also offer options such as email collection, depending on the SSID traffic mode and FortiOS version. A disclaimer asks the user to accept terms; it does not verify a username and password. Email collection records an address and does not, by itself, verify the user’s identity.
To customise the built-in pages, open System > Replacement Messages and edit the relevant authentication or disclaimer message. Preserve the required form fields and replacement tags in the existing template, including %%QUESTION%% and %%FAILED_MESSAGE%% where present. The login-failure and declined-disclaimer pages can be customised separately. Test both a successful and a failed login after changing the page.
## 8 Captive portal on a wireless SSID
For a FortiAP deployment, configure the portal on the SSID under WiFi & Switch Controller > SSIDs. Select the appropriate captive portal security option, portal type, and permitted user groups. External portals and social-login integrations require their own supported configuration. Available options depend on the SSID’s traffic mode and software version.
An open SSID with a captive portal lets a client associate before logging in, but pre-login access is controlled by the portal, exemptions, and firewall policies. The portal does not itself encrypt the wireless connection. Do not assume every captive portal SSID must be open; supported wireless security combinations vary.
## 9 Captive Portal API and DHCP option 114
The CAPPORT standards provide another way for compatible clients to discover a captive portal. RFC 8910 defines DHCP option 114, which advertises the URL of a Captive Portal API endpoint. The API defined in RFC 8908 tells the client whether it is captive and can provide the login-page URL. The DHCP option therefore points to the API, not simply to the login page.
This can reduce reliance on intercepting a client’s first web request, but it requires a compatible client, an accessible API, and valid HTTPS certificates. It is not a universal workaround for HSTS. Check explicit support in the documentation for the exact FortiOS release before using it; the configuration shown in this lab uses conventional captive portal redirection.
## 10 Monitoring and troubleshooting
### 10.1 Check or remove an authenticated user
Use the Firewall Users monitor to view users or select Deauthenticate. From the CLI, the following command lists firewall authentication entries, including the client IP, username, groups, and timers:
```
diagnose firewall auth list
```
To remove entries for one user, apply the filter before clearing authentication, then remove the filter:
```
diagnose firewall auth filter clear
diagnose firewall auth filter user <username>
diagnose firewall auth clear
diagnose firewall auth filter clear
```
Authentication entries and traffic sessions are separate. Existing traffic sessions may affect a repeat test after logout. If needed, clear only the test client’s sessions; this interrupts that client’s active connections:
```
diagnose sys session filter clear
diagnose sys session filter src <client-ip>
diagnose sys session clear
diagnose sys session filter clear
```
The default authentication timeout is five minutes, with idle timeout as the default timeout type. It is not the lifetime of every TCP or UDP session. Authentication activity, keepalive settings, timeout type, and any group-specific settings can affect when login is required again. [13]
### 10.2 If the browser does not show the login page
Check whether the client is already authenticated, whether it is exempt, and which policy handles its traffic. Also verify DNS resolution, the portal hostname, certificate trust, and the interface or policy that should require authentication.
For policy-based authentication, a later policy without a user requirement can allow the traffic without a login under the default implicit behaviour. If you want the matching authentication policy to require login instead, configure auth-on-demand always in the relevant VDOM. Check policy order and required pre-login access before changing this setting. It does not correct an unrelated DNS or certificate problem. [6]
```
config user setting
    set auth-on-demand always
end
```
### 10.3 Capture authentication and policy debug output
Run a short authentication debug while reproducing the problem, then stop it:
```
diagnose debug reset
diagnose debug console timestamp enable
diagnose debug application authd 255
diagnose debug enable
# Reproduce the login attempt.
diagnose debug disable
diagnose debug reset
```
To trace a fresh flow from the test client, use the following filter. Protocol 17 is UDP, useful for ordinary DNS requests; use 6 for TCP, including HTTP, HTTPS, or DNS over TCP. Existing offloaded sessions may not appear in flow debug.
```
diagnose debug reset
diagnose debug flow filter clear
diagnose debug flow filter addr <client-ip>
diagnose debug flow filter proto 17
diagnose debug flow show function-name enable
diagnose debug flow trace start 20
diagnose debug enable
# Generate the test traffic.
diagnose debug flow trace stop
diagnose debug disable
diagnose debug reset
```

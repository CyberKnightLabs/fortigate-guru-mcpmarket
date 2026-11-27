---
topic: "FortiGate-ACME-LetsEncrypt"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate-ACME-LetsEncrypt

ACME / Let's Encrypt on the FortiGate
Issuing a browser-trusted certificate with the TLS-ALPN-01 challenge — and the port 443 trap that forces the HTTP-01 fallback
Lab notes — FortiWiFi-40F, FortiOS 7.6.8, VDOM Lab-VDOM1, public IP 203.0.113.14.
1. What ACME gives you, and the points that matter
ACME is the protocol the FortiGate uses to pull a free, publicly-trusted certificate from Let's Encrypt and then renew it on its own. No CSR to hand-build, no file to paste back in, and — because Let's Encrypt is a public CA that every browser and OS already trusts — no certificate warning for anyone who hits the box. The cert is valid for about 90 days and the FortiGate renews it automatically before it expires.
Four things are worth fixing in your head before you touch it:
The challenge type is not something you pick. Let's Encrypt has to prove you control the name, and FortiOS supports two ways to answer that: TLS-ALPN-01 on TCP 443 and HTTP-01 on TCP 80. There is no field for it on the cert object and nothing for it under config system acme. FortiOS decides on its own: by default it uses TLS-ALPN-01, and only if 443 is already busy does it fall back to HTTP-01 on 80.
So you steer the challenge by freeing a port, not by setting a flag. Want TLS-ALPN-01? Make sure nothing is holding 443 on the ACME interface. That single fact is the whole story of this lab.
ACME certificates are global-only. They live in the Global VDOM, and the interface that answers the challenge must sit in the management VDOM. On a multi-VDOM box this bites you early, as it did here.
The prerequisites are simple but hard requirements. A public IP on the ACME interface, a public FQDN that resolves to that IP, outbound HTTPS so the box can reach Let's Encrypt, and the challenge port reachable inbound from the internet. Miss any one and validation fails.
2. Prerequisites in this lab
The public IP sits on wan in Lab-VDOM1 — 203.0.113.14. That is the address the name has to point at and the interface that will answer the challenge.
<!-- img-text:1 -->
GUI screenshot (FortiWiFi-40F): VDOM Lab-VDOM1 > Network > Interfaces > Edit Interface (wan).
- Name: wan; Type: Physical Interface; VRF ID: 0; Virtual domain: Lab-VDOM1; Role: WAN
- Estimated bandwidth: 0 kbps Upstream, 0 kbps Downstream
- Addressing mode: Manual; IP/Netmask: 203.0.113.14/255.255.255.240; Secondary IP address: off
- Administrative Access IPv4: PING checked (others unchecked)
- Receive LLDP: Enable; Transmit LLDP: Enable
- Side panel: Status Up; MAC address 02:00:00:00:00:07
<!-- /img-text:1 -->
wan in Lab-VDOM1 with the public IP 203.0.113.14 — the ACME interface.
The name is ac.example.com, a real domain pointed at 203.0.113.14. If you don't own a domain you can use FortiGuard DDNS instead — and note where it actually lives, because it is not on the interface: it is under Network > DNS > Dynamic DNS, and it only appears when the box is set to use FortiGuard DNS servers.
<!-- img-text:2 -->
GUI screenshot (FortiWiFi-40F, v7.6.8): VDOM Global > Network > DNS (DNS Settings).
- DNS servers: Use FortiGuard Servers (selected) / Specify
- Primary DNS server: 96.45.45.45 (20 ms); Secondary DNS server: 203.0.113.15 (90 ms)
- Local domain name: empty
- DNS Protocols: DNS (UDP/53) off; TLS (TCP/853) on; HTTPS (TCP/443) off
- SSL certificate: Fortinet_Factory; Server hostname: globalsdns.fortinet.net
- Dynamic DNS table (Domain, Interface, Public IP): "No results"
- Setup guides links: DNS Local Domain List, Using FortiGate as a DNS Server, FortiGuard DDNS
<!-- /img-text:2 -->
Dynamic DNS lives under Network > DNS, not on the interface edit — and only shows with FortiGuard DNS selected.
The multi-VDOM gotcha
First attempt to set the ACME interface, wan wasn't in the list — only the root-VDOM interfaces showed up. That is the global/management-VDOM rule biting: ACME is global, and it can only offer interfaces that belong to the management VDOM. Here wan is in Lab-VDOM1, which wasn't the management VDOM yet.
<!-- img-text:3 -->
GUI screenshot (FortiWiFi-40F): System > Settings (System Settings), with the ACME interface "Select Entries" pane open.
- Set Time: NTP; Select server: FortiGuard; Sync interval: 60; Setup device as local NTP server: enabled, Listen on Interfaces: fortilink
- Administration Settings: HTTP port 80; Redirect to HTTPS enabled; HTTPS port 8443; HTTPS server certificate Fortinet_GUI_Server; SSH port 22; Telnet port 23; Idle timeout 400; ACME interface: empty
- SCIM Settings: HTTP port 44558; HTTPS port 44559; Server certificate Fortinet_Factory
- Select Entries list: internal, l2t.root, lan1, lan2, lan3, NAT interface (naf.root), npu0_vlink0, npu0_vlink1, wqt.root, fortilink, lan, GuestWiFi (guestwifi). No "wan" entry.
<!-- /img-text:3 -->
ACME interface picker with no wan — because wan lives in Lab-VDOM1, which wasn't the management VDOM.
After making Lab-VDOM1 the management VDOM, wan showed up and could be selected. In the same screen you can see the admin GUI is on HTTPS port 8443 — it was moved off 443 earlier, which matters in a minute.
<!-- img-text:4 -->
GUI screenshot (FortiWiFi-40F): System > Settings (System Settings).
- Host name: FortiWiFi-40F
- Current system time: 2026/11/15 02:08:51; Time zone: (UTC-8:00) US/Pacific
- Set Time: NTP; Select server: FortiGuard; Sync interval: 60; Setup device as local NTP server: enabled, Listen on Interfaces: fortilink
- Administration Settings: HTTP port 80; Redirect to HTTPS enabled; HTTPS port 8443; HTTPS server certificate Fortinet_GUI_Server; SSH port 22; Telnet port 23; Idle timeout 400
- ACME interface: wan
<!-- /img-text:4 -->
Once Lab-VDOM1 is the management VDOM, wan is selectable as the ACME interface. Admin HTTPS is on 8443.
3. Creating the certificate from the GUI
System > Certificates > Create/Import > Certificate, then Use Let's Encrypt.
<!-- img-text:5 -->
GUI screenshot (FortiWiFi-40F): VDOM Global > System > Certificates > Create Certificate, step 1 "Choose Method" (steps: Choose Method, Certificate Details, Create Certificate, Review).
- Automatically Provision Certificate: "Use Let's Encrypt and the ACME protocol to automate certificate creation and maintenance. You will need to enable DDNS or purchase a domain." Button: Use Let's Encrypt
- Generate New Certificate: "FortiGate can generate a certificate using our self-signed CA: Fortinet_CA_SSL Using a server certificate from a trusted CA is strongly recommended." Button: Generate Certificate
- Import Certificate: "Import an existing certificate via file upload." Button: Import Certificate
<!-- /img-text:5 -->
Create Certificate > Use Let's Encrypt — the automatic ACME path.
Fill in a certificate name, the host FQDN, and a contact email. The wizard never asks which challenge to use — and that's expected, not a bug. The challenge type isn't a GUI choice; FortiOS decides it from whether 443 is free, as covered above.
<!-- img-text:6 -->
GUI screenshot (FortiWiFi-40F): VDOM Global > System > Certificates > Create Certificate, step 2 "Certificate Details", Automatically Provision Certificate.
- Notice: "This certificate will be automatically provisioned using the ACME protocol with the Let's Encrypt service. It's the easiest way to install a trusted certificate on your FortiGate. For more information, please visit: Let's Encrypt."
- Certificate name: acme-ac
- Host FQDN: ac.example.com
- Email: <REDACTED> (personal email address)
- Warning: "By continuing, you agree to the CA Terms of Service."
<!-- /img-text:6 -->
Certificate details: name, the FQDN that resolves to the public IP, and the contact email. No challenge-type prompt.
<!-- img-text:7 -->
GUI screenshot (FortiWiFi-40F): VDOM Global > System > Certificates > Create Certificate, step 4 "Review", Automatically Provision Certificate. Status message: "Please wait while Let's Encrypt provisions the certificate."
<!-- /img-text:7 -->
After submitting, the box runs the challenge against Let's Encrypt and waits for the result.
4. First attempt — it failed, and it quietly used HTTP-01
The wizard came back with Unable to create certificate acme-ac, and the ACME log underneath is where the real story is.
<!-- img-text:8 -->
GUI screenshot (FortiWiFi-40F, v7.6.8): VDOM Global > System > Certificates > Create Certificate, all four steps checked.
- Error toast: "An error occurred while creating an ACME certificate."
- Message: "Unable to create certificate acme-ac."
- ACME interfaces: wan (Change)
- ACME Log (enabled), newest first:

| Time | Details |
|---|---|
| [UNREADABLE] 07:49:27 | Creating new ACME account for ac.example.com |
| 2026/11/15 07:49:27 | Selecting account to use for ac.example.com |
| 2026/11/15 07:49:27 | Driving ACME to renew rsa certificate for ac.example.com |
| 2026/11/15 07:49:26 | Contacting ACME server for ac.example.com at https://acme-v02.api.letsencrypt.org/directory |
| 2026/11/15 07:49:26 | Resetting staging for ac.example.com |
| 2026/11/15 07:49:26 | Assessing current status |
| 2026/11/15 07:49:26 | Resetting staging area |
| 2026/11/15 07:49:26 | Checking staging area |
| 2026/11/15 [UNREADABLE] | MDomain ac.example.com initialized with support for ACME challenges http-01 |
<!-- /img-text:8 -->
The failed run — and notice the log line at the bottom already says http-01, not tls-alpn-01.
Reading the failed log top to bottom, the two lines that matter are the challenge type and the verdict:
```
MDomain ac.example.com initialized with support for
   ACME challenges http-01
Setting up challenge 'http-01' for domain ac.example.com
selecting suitable authorization challenge type, this domain
   supports http-01
domain authorization for ac.example.com failed,
   CA considers answer to challenge invalid.
...
too many failed authorizations (5) for "ac.example.com"
   in the last 1h0m0s, retry after 2026-11-15 11:13:44 UTC
```
Two separate problems. First, it chose http-01 on port 80 — which already tells you 443 was busy, because HTTP-01 is only ever the fallback. Second, the challenge came back invalid: Let's Encrypt reached out on port 80 and couldn't read the token, so the name wasn't proven. After five of those in an hour, Let's Encrypt rate-limited the name — their limit is 5 failed authorizations per hostname per hour — so every further try was refused until the retry-after time.
What the log was telling me: “http-01” in the log is the symptom, not the goal. It means the FortiGate wanted 443, found it taken, and dropped to port 80 — and port 80 wasn't set up to answer, so validation failed. The fix isn't to make 80 work; it's to free 443 so the box uses TLS-ALPN-01 the way it wanted to.
5. The cause — IKE was sitting on 443
Checking what owned 443 in the VDOM:
```
config vdom
  edit Lab-VDOM1
    config system settings
      get | grep ike-tcp-port
        ike-tcp-port : 443
    end
  end
```
There it is. On FortiOS 7.6.1 and later the IKE-over-TCP port defaults to 443, and with an IPsec dialup tunnel on the WAN set to Transport = Auto, the IKE daemon opens a listener on 443. That listener holds the socket, so the ACME daemon can't bind 443 for TLS-ALPN-01 and falls back to HTTP-01. Moving IKE off 443 clears it:
```
config vdom
  edit Lab-VDOM1
    config system settings
      set ike-tcp-port 10443
    end
  end
```
Changing the port briefly drops the connected tunnels and they reconnect — expected. After that, diagnose sys tcpsock | grep ":443" should show no iked on 443, which means the ACME daemon can finally grab it.
6. Second attempt — TLS-ALPN-01, clean on the first try
With 443 free, re-running the wizard issued the certificate in about twenty seconds.
<!-- img-text:9 -->
GUI screenshot (FortiWiFi-40F): System > Certificates > Create Certificate, Automatically Provision Certificate.
- Success message: "Certificate ACME-example has been generated." Buttons: Download Certificate, View Details
- ACME interfaces: wan (Change)
- Browser download panel: ACME-example (1).cer (1,814 B, Done), ACME-example.cer (1,814 B, Done)
- ACME Log, newest first:

| Time | Details |
|---|---|
| 2026/11/15 08:40:45 | The certificate for the managed domain has been renewed successfully and can be used (valid since Sun, 15 Nov 2026 11:40:45 GMT). A graceful server restart now is recommended. |
| 2026/11/15 08:40:45 | Retrieving rsa certificate chain for ac.example.com |
| 2026/11/15 08:40:45 | Waiting for finalized order to become valid |
| 2026/11/15 08:40:45 | Waiting for finalized order to become valid: ACME server order status is 'valid'. |
| 2026/11/15 08:40:44 | Waiting for finalized order to become valid |
| 2026/11/15 08:40:43 | Submitting rsa CSR to CA |
| 2026/11/15 08:40:43 | Creating rsa CSR |
| 2026/11/15 08:40:42 | Finalizing order for ac.example.com |
| 2026/11/15 [UNREADABLE] | Waiting for order to become ready |
<!-- /img-text:9 -->
Certificate ACME-example generated — signed by Let's Encrypt.
The success log reads completely differently. It initializes on tls-alpn-01 this time, the authorization is valid on the first check, and it runs straight through to the finished cert:
```
MDomain ac.example.com initialized with support for
   ACME challenges tls-alpn-01
selecting suitable authorization challenge type, this domain
   supports tls-alpn-01
Setting up challenge 'tls-alpn-01' for domain ...
domain authorization for ac.example.com is valid
Creating rsa CSR  /  Submitting rsa CSR to CA
Waiting for finalized order to become valid:
   ACME server order status is 'valid'.
The certificate for the managed domain has been renewed
   successfully and can be used (valid since 15 Nov 2026 11:40 GMT).
```
Two details confirm the fix. The line this domain supports tls-alpn-01 proves 443 was free — the FortiGate got the challenge type it prefers. And domain authorization ... is valid with no failures means Let's Encrypt reached the box on 443 and read the response first time. It also created a fresh ACME account on this run, which is why the earlier rate-limited account didn't get in the way.
The one-line lesson: free 443 and the FortiGate uses TLS-ALPN-01 by itself; leave something on 443 and it silently drops to HTTP-01. You never configure the challenge — you configure the port.
7. The local-in policy — why Let's Encrypt still got through
This is the part that's easy to get wrong. The WAN has a local-in policy locking management down to a handful of trusted source addresses — HTTPS, PING, and the 8443 admin service, accepted only from those objects:
<!-- img-text:10 -->
GUI screenshot (FortiWiFi-40F): Policy & Objects > Local-In Policy > Edit Local-In Policy (policy ID 4 selected in the list; Custom group shows 4 policies).
- Incoming interface: wan
- Source: trusted-MGMT-Pazh, Trusted-MGMT-Canada, Trusted-Canada-Inside-Range, user1-Home, trsuted-mgmt-pazh-Mokhaberat; Negate source: off
- Destination: all; Negate destination: off
- Schedule: always
- Service: HTTPS, PING, Admin-Access-8443; Negate service: off
- Action: ACCEPT
- Log allowed traffic: Custom
- Comments: empty (0/1023)
- Enable this policy: enabled
<!-- /img-text:10 -->
The local-in policy: management services accepted from trusted source objects only, on wan.
The obvious question is: if management is restricted to trusted sources, how did Let's Encrypt — which validates from unpredictable public IPs all over the world — reach port 443 to pass the challenge? The answer is in how local-in policies end. A local-in policy list finishes with an implicit allow, not an implicit deny like a normal firewall policy. This rule accepts management from the trusted objects, but there is no explicit deny-all behind it for 443, so traffic to 443 from any other source is still allowed by the implicit rule at the bottom. That open path is exactly what let the Let's Encrypt validators in, and why TLS-ALPN-01 passed.
The trap for later: the moment you add an explicit deny-all on the WAN to truly close management off, you also close the door on Let's Encrypt — and renewal will start failing every ~90 days. You can't restrict ACME by source, because Let's Encrypt validates from many changing IPs. So if you lock the WAN down hard, add one explicit allow for the challenge port — 443 for TLS-ALPN-01 (or 80 for HTTP-01) — from all, sitting above the deny. The ACME listener on 443 only answers the acme-tls/1 handshake, so this is a narrow, low-risk opening, not a browsable page.
8. Using the certificate, and keeping it renewing
Bind it to the admin GUI (global, since the cert is global):
```
config system global
  set admin-server-cert "ACME-example"
end
```
The same cert works anywhere the FortiGate presents HTTPS for this name: SSL-VPN (servercert), the IPsec IKE gateway under signature auth (phase1 set certificate), a virtual server / SSL offload (set ssl-certificate), and captive/auth portals. It can't do the CA-signing jobs — deep inspection or validating client certificates — because it's a leaf server cert, not a signing CA.
Renewal is automatic, roughly 30 days before expiry, and it repeats the same TLS-ALPN-01 validation on 443. So the two conditions that made the first issue work have to stay true: keep ike-tcp-port off 443 (and admin on 8443), and keep 443 reachable from the internet for the validators. Break either one and renewal fails quietly.
Key takeaways
• ACME gives you a free, browser-trusted, auto-renewing cert from Let's Encrypt — ~90-day life, no manual CSR.
• You don't choose the challenge. FortiOS uses TLS-ALPN-01 (443) by default and falls back to HTTP-01 (80) only if 443 is busy. Steer it by freeing the port, not by a setting.
• “http-01” in the log = 443 was taken. Here it was ike-tcp-port 443 + a Transport=Auto tunnel. Moving IKE to 10443 freed 443 and gave TLS-ALPN-01.
• ACME is global; the ACME interface must be in the management VDOM. That's why wan didn't appear until Lab-VDOM1 became the management VDOM.
• Let's Encrypt validates from random IPs. A local-in policy ends in an implicit allow, so 443 stayed open and validation passed. If you add an explicit deny-all, carve out an allow for the challenge port from all, or renewals break.
• Rate limit: 5 failed authorizations per hostname per hour. Fix the cause before retrying, or you burn the window.
Grounded in: FortiGate Administration Guide, “Automatically provision a certificate” (ACME; TLS-ALPN-01 default, falls back to TCP/80); Fortinet community — “How to allow Let's Encrypt traffic through the FortiGate” (TCP/443 ↔ TLS-ALPN-01, TCP/80 ↔ HTTP-01) and “Common causes for Let's Encrypt ACME renewal failure” (local-in policy can block validation; port 443 conflicts incl. ike-tcp-port). Let's Encrypt rate-limits documentation (failed authorizations per hostname per hour).

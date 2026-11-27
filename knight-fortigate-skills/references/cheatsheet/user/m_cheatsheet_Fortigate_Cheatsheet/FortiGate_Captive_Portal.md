---
topic: "FortiGate-Captive-Portal"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate-Captive-Portal

FortiGate Captive Portal
Interface & policy models, certificates, DNS/auth behaviour, HSTS, and operations
Lab notes — FortiGate-70G, FortiOS 7.6.6 (version-8 items noted where relevant). Grounded in Fortinet documentation.
1. What a captive portal is
A captive portal makes a user prove who they are before the FortiGate lets their traffic through. The FortiGate intercepts the first web request from an unauthenticated client and redirects it to a login page; once the user authenticates against a user group, their session is tagged with that user and their traffic is allowed per the firewall policies.
Key fact to keep in mind throughout: the portal only intercepts HTTP/HTTPS to show the login page. It does not, by itself, block other protocols — what happens to non-web traffic (DNS, ping, etc.) is decided by your firewall policy, not by the portal.
2. Two ways to deploy it
There are two independent models. Pick one; they enforce authentication in different places.
Interface-based captive portal
Authentication is enforced on the interface the client sits behind. This is the model used in these notes.
- Role of the interface must be LAN or Undefined — captive portal cannot run on a WAN or DMZ interface.
- The portal page is served on the auth ports (HTTP 1000 / HTTPS 1003), separate from the Administrative Access checkboxes, so PING-only admin access is fine.
GUI: Network > Interfaces > edit the client-facing interface > Security mode = Captive Portal; set Authentication portal (Local/External), User access (Restricted to Groups / Allow all), User groups, Redirect after Captive Portal (Original Request / Specific URL), and Network Exemptions.
CLI:
```
config system interface
    edit "<inside-if>"
        set security-mode captive-portal
        set security-groups "portal-grp"
    next
end
```
Policy-based captive portal
No interface mode; instead the user/group is placed in the firewall policy source. The portal is triggered when traffic matches that policy and the user has not yet authenticated.
```
config firewall policy
    edit 1
        set srcintf "<inside>"   set dstintf "<wan>"
        set srcaddr "all"        set dstaddr "all"
        set action accept  set schedule "always"  set service "ALL"
        set groups "portal-grp"        (or:  set users "user1")
        set disclaimer enable           (optional: show a disclaimer first)
        set redirect-url "www.example.com"   (needs disclaimer enabled)
        set nat enable
    next
end
```
Two caveats Fortinet calls out for this model: if DNS matches the auth policy, put an IP-based DNS policy above it with no user/group; and if a policy below the auth policy already allows the same traffic, the FortiGate will not force login by default.
3. Identity (what the portal checks logins against)
The portal authenticates members of a user group. The simplest source is a local user wrapped in a firewall-type group; in production you point the group at LDAP, RADIUS, or FSSO instead.
```
config user local
    edit "user1"
        set type password
        set passwd <password>
    next
end
config user group
    edit "portal-grp"
        set group-type firewall
        set member "user1"
    next
end
```
Verify: get user group shows the group, its type and members.
4. Authentication settings (config user setting)
This is where the portal certificate, HTTPS behaviour, and timeouts live. The GUI page is User & Authentication > Authentication Settings; a few keys (notably auth-ca-cert) are CLI-only.
```
config user setting
    set auth-cert "Captive_Portal"          # portal server certificate
    set auth-ca-cert "SSL-Inspection-CA"     # CA to impersonate first HTTPS URL (CLI only)
    set auth-secure-http enable               # serve/redirect the portal over HTTPS
    set auth-timeout 5                         # idle timeout, minutes (default 5)
    set auth-on-demand always|implicitly       # see section 7
end
```
- Default auth ports: HTTP 1000, HTTPS 1003 (config system global > auth-http-port / auth-https-port).
Portal FQDN (the name the redirect sends clients to):
```
config firewall auth-portal
    set portal-addr "captive.example.com"
end
```
Self-logout page: keepalive is off by default. Turn it on so the user gets a Logout button — config system global > set auth-keepalive enable.
5. Fixing the certificate warning (the two cert roles)
Typing an https:// site into an unauthenticated browser throws a certificate error because the FortiGate is intercepting TLS. There are two separate certificates doing two separate jobs — this is the part people conflate.
- auth-cert — the portal's own server certificate. When the browser lands on the portal FQDN, the FortiGate is just a normal HTTPS server. Sign it with the Web Server template, CN and SAN = the portal FQDN. This makes the login page trusted.
- auth-ca-cert — the CA used to forge/impersonate the certificate of the first HTTPS site the client requests, so the pre-auth redirect is clean. To sign on the fly it must be a CA certificate with its private key on the FortiGate — i.e. a Subordinate CA (Subordinate Certification Authority template) signed by your root. You cannot use the imported root for this: the root is only a trust anchor and has no private key on the box.
“auth-cert is used when the browser connects to the portal FQDN; auth-ca-cert is the CA certificate used to impersonate the first URL the browser requests.”
Build procedure (with a Microsoft CA)
- Make the Certificates menu visible — it is a global setting in VDOM mode: config global > config system global > set gui-certificates enable. Certificates are per-VDOM, so import into the VDOM that runs the portal.
- Generate a CSR (System > Certificates > Generate CSR). Always fill the Subject Alternative Name (DNS:fqdn) — Chrome ignores the CN and trusts only the SAN.
- Sign on the MS CA: Web Server template for the portal cert; Subordinate Certification Authority template for the inspection CA (this one usually needs CA-manager approval — issue it from Pending Requests).
- Import the signed cert back (Import > Local Certificate) — it latches onto the pending CSR. A SubCA import should show Basic Constraints: CA:TRUE and Key Usage Certificate Sign.
- Import the root CA as a CA Certificate (trust anchor, completes the chain).
- DNS: an A-record so the portal FQDN resolves to the FortiGate's client-facing interface IP.
- Client trust: every client must trust the root. Domain PCs get it via GPO; non-domain hosts must import it manually.
Important scope note: auth-ca-cert only impersonates during the pre-authentication grab. Once the user logs in, the portal steps aside and the client sees the real site certificate again — unless you separately apply an SSL deep-inspection profile on the policy (which can reuse the same SubCA).
6. The HSTS limitation
Even with a perfectly trusted SubCA, HSTS sites (Google, Facebook, anything preloaded) refuse interception — the browser will not accept any substituted certificate for them, regardless of who signed it. This is by design, not a FortiGate bug, and it became common after recent Chrome versions run a startup connectivity check against google.com (an HSTS site).
Workarounds from Fortinet:
- Enable secure authentication: set auth-cert, auth-ca-cert and auth-secure-http enable, and install the CA on the clients.
- Trigger the portal with a plain HTTP site (e.g. neverssl.com / example.com).
- Do the first login on a non-HSTS site (e.g. support.fortinet.com), or use Firefox for the first login then switch to Chrome.
7. DNS and auth-on-demand — why DNS may or may not need exempting
This is the behaviour that most often causes confusion. The rules that actually govern it:
- An exemption only waives the authentication requirement — the firewall policy must still permit the traffic. If nothing is requiring auth for DNS, an exemption does nothing.
- DNS requests do not trigger authentication — DNS can never pop the portal; it just needs a permitting path.
- An unauthenticated user can match only policies with no user/group — but this is modulated by auth-on-demand (below).
auth-on-demand is the switch that ties it together:
- Default (not "always"): the FortiGate only demands authentication for traffic that triggers the portal — i.e. web. DNS, which never triggers auth, rides the policy's address match and passes even with a group in that policy. No exemption needed.
```
set auth-on-demand always: the FortiGate forces auth on all traffic matching the user policy, DNS included — now unauthenticated DNS is blocked and you must exempt it.
```
So you need a DNS exemption only when all of these are true: DNS passes through the FortiGate, the permitting policy requires a group, and auth-on-demand is always. If DNS is resolved locally (never crosses the FortiGate), or the permitting policy is IP-based, or auth-on-demand is at default, DNS flows without any exemption.
Two exemption methods
- Interface exempt list (the GUI "Network Exemptions" box):
```
config user security-exempt-list
    edit "inside-exempt"
        config rule
            edit 1
                set service "DNS"
            next
        end
    next
end
config system interface
    edit "<inside-if>"
        set security-exempt-list "inside-exempt"
    next
end
```
- Per-policy flag — put an IP-based DNS policy above the user policies and set set captive-portal-exempt enable on it.
Gotcha: with the DNS session helper enabled, the portal check can return act-drop for DNS and break detection — deleting the helper (config system session helper > delete <id>) fixes it.
8. Pre-authentication flow (walled garden)
- Client resolves a detection FQDN via DNS (needs to work pre-auth — see section 7).
- Client sends an HTTP GET to that site.
- FortiGate intercepts and returns a redirect — HTTP 302/303 (or HTTP 200 in later versions) — pointing at the portal.
- Client resolves the portal FQDN, connects to the FortiGate's client-facing interface, and the login page is shown.
OS/browser captive-portal detection uses built-in unencrypted probe URLs (e.g. Microsoft's msftconnecttest). Those are HTTP on purpose, so detection works without TLS interception.
9. Portal types and custom pages
Portal types: Authentication, Disclaimer + Authentication, Disclaimer Only, and Email Collection (the last two and social login are mainly wireless / SSID use).
Pages are customised under System > Replacement Messages: the Login page (tag %%QUESTION%%), the Login Failed page (tag %%FAILED_MESSAGE%%), the Disclaimer and Declined-disclaimer pages.
Logo: System > Replacement Messages > Manage Images (import, max 24 KB), then reference it in the page via %%IMAGE:logo_fw_auth%%. The wired disclaimer is CLI-only and only without user groups.
10. Wireless (FortiAP / SSID)
On WiFi, captive portal is set on the SSID (WiFi & Switch Controller > SSID > Security Mode = Captive Portal). The same portal types apply, plus Email Collection and social logins. The SSID appears open, but the client only sees the portal page until it authenticates.
11. Version 8 — Captive Portal API over DHCP
Newer FortiOS 8.0 supports the standards-based Captive Portal API (RFC 8908) together with the DHCP Captive-Portal option (RFC 8910, DHCP option 114). Instead of hijacking the client's first web request, the FortiGate hands the portal URL to the client in the DHCP lease, and the client's operating system opens the portal natively.
Why it matters: because the client is told where the portal is rather than being tricked into it, this approach sidesteps the whole TLS-interception/HSTS problem in section 6 — there is no forged certificate and no need to intercept an https request. (Informational here: the 70G in these notes runs 7.6.6; this is a reason to move to 8.x for captive-portal deployments.)
12. Operations — monitor, log out, debug
See who is authenticated
- GUI: Dashboard > Firewall User Monitor widget (turn Show all FSSO Logons off to list firewall/portal users).
- CLI: diagnose firewall auth list — IP, user, group, timers, byte counters. This is the IP→user mapping that user-based policies/policy-routes read.
Log a user out
- GUI: right-click the user in the Firewall User Monitor > Deauthenticate.
```
diagnose firewall auth filter user <name>
diagnose firewall auth clear
diagnose firewall auth filter clear
```
Sessions built while authenticated keep flowing after deauth — force a clean re-test by clearing them: diagnose sys session filter src <ip> then diagnose sys session clear. Sessions also expire on their own at the idle auth-timeout (default 5 min).
Portal not triggering / debug
If the portal does not appear but the client still reaches the internet, the traffic is matching a lower IP-based policy. Forcing the match: config user setting > set auth-on-demand always.
```
diagnose debug application authd 255
diagnose debug console timestamp enable
diagnose debug enable
# which policy does a given flow match / is it dropped:
diagnose debug reset
diagnose debug flow filter addr <client-ip>
diagnose debug flow filter proto 17            # 17=UDP (DNS), 6=TCP
diagnose debug flow show function-name enable
diagnose debug flow trace start 20
diagnose debug enable
   ...  diagnose debug flow trace stop  /  diagnose debug disable
```
Sources
- Captive portals — FortiOS Administration Guide (doc 934626), incl. custom pages
- Captive portal authentication on a network interface — Fortinet KB 107481
- How to create a FortiGate captive portal using policy — Fortinet KB 115895
- Preventing certificate warnings using captive portal (auth-cert / auth-ca-cert) — Fortinet KB 103857
- Form-based captive portal using SSL certificate — FortiProxy 7.6 Authentication Guide
- How to troubleshoot HSTS captive portal error in Google Chrome — Fortinet KB 183937
- General captive portal explanation, flow and walled-garden troubleshooting — Fortinet KB 188409
- How to troubleshoot if captive portal not getting triggered (auth-on-demand) — Fortinet KB 141664
- How to configure captive portal exemptions (security-exempt-list vs captive-portal-exempt) — Fortinet KB 98721
- Captive Portal security — FortiAP / FortiWiFi Configuration Guide (doc 292926)
- Captive portal with FortiGate — infosecmonkey.com
- RFC 8908 (Captive Portal API) and RFC 8910 (DHCP Captive-Portal option) — IETF

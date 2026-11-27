---
topic: "User-only action: import the organization CA certificate for SSL/TLS deep inspection"
fortios: [7.6]
models: [all]
source: "FortiOS 7.6.8 Administration Guide p4009-4011 (Import a certificate), p2622 (Deep inspection); FortiOS 7.6.0 Best Practices p28-29; user cheat sheet FortiGate_Captive_Portal_Final"
verified: no
---

# Organization CA certificate for deep inspection (the USER does this, Claude only guides)

Why the user does it: the file contains a private key and a password (guardrails B). Claude never receives,
uploads or imports it, and never asks for the password. Claude tells the user where to click, then continues
with the config that only needs the certificate NAME.

## What Claude tells the user (adapt to their FortiOS version and VDOM setup)

1. **Prepare** (outside FortiGate, by the PKI team): a CA certificate the FortiGate can sign with, issued by the
   organization's CA, plus its private key, as one PKCS #12 (.pfx) file or a .cer + .pem key pair, with a password.
   The one the FortiGate generates a CSR for (Captive_Inspection_CA in the user's lab guide) is another way: the key then
   stays on the FortiGate. `[REF cheatsheet m_cheatsheet_Fortigate_Cheatsheet/FortiGate_Captive_Portal_Final.md]`
   Certificate chains with subordinate CAs: `[REF best-practices 7.6.0 p28-29]`.
2. **Where to import** (multi-VDOM: a certificate uploaded in a VDOM is only visible to that VDOM; one uploaded in
   Global is visible to all VDOMs) `[REF admin-guide 7.6.8 p4009]`:
   - GUI: **System > Certificates > Create/Import > Certificate > Import Certificate**
   - Type **PKCS #12 Certificate** (one .pfx): Upload the file, enter and confirm the password, optionally set the
     certificate name, **Create**, **OK** `[REF admin-guide 7.6.8 p4010]`
   - or Type **Certificate** (.cer + key .pem): Upload the certificate, Upload the key file, enter and confirm the password,
     optionally set the name, **Create**, **OK** `[REF admin-guide 7.6.8 p4011]`
   - If the CSR was made on the FortiGate: Type **Local Certificate**, upload the signed .cer `[REF admin-guide 7.6.8 p4009-4010]`
3. **Tell Claude the certificate name only** (not the file, not the password).
4. **Clients must trust the CA**: deploy the organization CA (or the one used to re-sign) to client trusted roots, e.g. by
   Active Directory Group Policy; otherwise browsers show certificate warnings `[REF admin-guide 7.6.8 p2622]`.

## What Claude does after the user confirms the import

- Read-only: confirm the certificate exists under that name and check issuer, validity and that it is a CA. Never read the key.
- Config (normal flow: backup, approval, verify): in the SSL/SSH inspection profile used for deep inspection
  (GUI: **Security Profiles > SSL/SSH Inspection**, edit the deep-inspection profile, **CA Certificate**; the default is
  Fortinet_CA_SSL `[REF admin-guide 7.6.8 p2622]`) select the imported certificate by name; set exemptions;
  attach the profile to the policies. Validate the CLI with `check_cli.py`.
- Model check first: proxy-based inspection is not available on some models (e.g. 2 GB RAM models such as 40F on 7.6)
  -> `version_support.py`. Deep inspection in flow mode still works where supported; say which mode applies.
- Verify: browse a test site from a client, confirm the site certificate is issued by the organization CA and no warning
  appears; confirm exempted categories are not decrypted; check the SSL logs.

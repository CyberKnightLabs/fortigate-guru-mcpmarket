---
topic: "map dsquery with ldap menu"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# map dsquery with ldap menu

<!-- img-text:1 -->[screenshot text omitted]<!-- /img-text:1 -->
🔐 Purpose
Configure LDAP Regular Bind on FortiGate using Windows Active Directory.
👤 Name (User Lookup Attribute)
✔ Use cn → when users log in with full name
✔ Use sAMAccountName → when users log in with username
➡ Output comes from:
dsquery user -name <full_user_name>
dsquery user -samid <login_username>
🌐 Server IP / Name
✔ IP address or FQDN of AD Domain Controller
Example:
dc01.training.lab
🔌 Server Port
✔ 389 → LDAP (regular bind)
✔ 636 → LDAPS (secure bind)
🧭 Common Name Identifier
✔ sAMAccountName (recommended & most common)
This tells FortiGate which AD attribute equals the login username.
🏷 Distinguished Name (Base DN)
✔ Derived from dsquery output
✔ Use ONLY dc= values
Example DN output:
cn=John Smith,cn=users,dc=training,dc=lab
✔ Correct Base DN
dc=training,dc=lab
🔁 Exchange Server
✔ OFF (unless authenticating Exchange-related services)
🔗 Bind Type
✔ Regular
(Uses a service account or admin account to bind)
👨‍💼 Username (Bind Account DN)
✔ Output of dsquery for admin / service account
Example:
cn=adadmin,dc=training,dc=lab
Commands used:
dsquery user -name <full_admin_name>
dsquery user -samid <admin_login_name>
🔑 Password
✔ Password of the bind (admin/service) account
🔒 Secure Connection
✔ OFF → LDAP
✔ ON → LDAPS (requires certificate trust)
🧪 Testing (Very Important)
✔ Test Connectivity
→ Tests LDAP server reachability
✔ Test User Credentials
→ Tests real AD authentication
✔ Connection Status: Successful ✅

---
topic: "fortinet authetication debug command"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# fortinet authetication debug command

★ FortiGate LDAP Regular Bind — Authentication & Debug Cheat Sheet
🔐 Authentication Test (Quick Validation)
▶ Purpose
Validate LDAP authentication and retrieve user group membership.
▶ Command
```
diagnose test authserver ldap <ldap_server_name> <username> <password>
```
▶ Successful Output Indicators
authenticate '<user>' against '<ldap>' succeeded!
Group membership(s) listed (CN=SSLVPN, CN=TAC, etc.)
✔ If this works, LDAP credentials + Base DN are correct.
🐞 Real-Time Debug — Regular Bind Flow (4 Steps)
🟢 Step 1 — Admin Bind (Service Account)
▶ What happens
FortiGate binds to AD using the bind (admin/service) account
Confirms LDAP server access
▶ Key debug lines
ldap_rxtx-state 3 (Admin Binding)
ldap build bind req — Binding to 'adadmin'
ldap_rxtx-state 4 (Admin Bind resp)
parse_response — ret=0
✔ Meaning: Admin bind successful
🔍 Step 2 — User DN Search
▶ What happens
FortiGate searches AD to find the user DN
Uses Base DN + filter
▶ Key debug lines
ldap_rxtx-state 11 (DN search)
search base: dc=…,dc=…
filter: sAMAccountName=<username>
type: search-entry
✔ Meaning: User DN found successfully
👤 Step 3 — User Bind (Credential Validation)
▶ What happens
FortiGate binds as the user
Validates username + password
▶ Key debug lines
ldap_rxtx-state 5 (User Binding)
Binding to 'CN=John Smith,…'
ldap_rxtx-state 6 (User Bind resp)
parse_response — ret=0
✔ Meaning: User credentials are valid
👥 Step 4 — Group Membership Query
▶ What happens
FortiGate queries memberOf attribute
Retrieves AD group memberships
▶ Key debug lines
ldap_rxtx-state 7 (Attr query)
Adding attr 'memberOf'
retrieve_group_values — found X values
CN=SSLVPN,…
CN=TAC,…
✔ Meaning: User groups successfully retrieved
🧪 Debug Commands (Always Use Together)
▶ Enable LDAP debug
```
diagnose debug application fnbamd -1
diagnose debug enable
```
▶ Stop debug
```
diagnose debug disable
diagnose debug reset
```
⚠ Common Failure Mapping
❌ Fails at Step 1 → Wrong bind account DN/password
❌ Fails at Step 2 → Wrong Base DN or Common Name Identifier
❌ Fails at Step 3 → Wrong user credentials
❌ Fails at Step 4 → memberOf missing or permission issue
🎯 Exam One-Liners (Memorize)
✔ Regular bind uses a service account to search AD, then binds as the user to validate credentials.
✔ User group membership is retrieved using the memberOf attribute.
✔ fnbamd debug shows the LDAP bind, search, user bind, and group query steps.

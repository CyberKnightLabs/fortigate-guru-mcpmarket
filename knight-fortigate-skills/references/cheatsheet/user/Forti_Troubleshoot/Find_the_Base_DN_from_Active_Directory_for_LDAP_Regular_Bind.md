---
topic: "Find the Base DN from Active Directory for LDAP Regular Bind"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Find the Base DN from Active Directory for LDAP Regular Bind

★ Windows AD Regular Bind — Cheat Sheet (FortiGate LDAP)
▶ Goal
Find the Base DN from Active Directory for LDAP Regular Bind configuration.
▶ Commands to Find User DN (Run on AD Server)
✔ By full user name
dsquery user -name <full_user_name>
✔ By login username (sAMAccountName)
dsquery user -samid <login_username>
▶ Example
✔ Command
dsquery user -samid jsmith
✔ Output
cn=John Smith,cn=users,dc=california,dc=fortinet,dc=com
▶ How to Extract the Base DN (Very Important)
From the full DN:
cn=John Smith,cn=users,dc=california,dc=fortinet,dc=com
Keep ONLY the domain components (dc=)
✔ Correct Base DN
dc=california,dc=fortinet,dc=com
▶ How This Maps to FortiGate LDAP Fields
✔ Base DN
dc=california,dc=fortinet,dc=com
✔ Bind Type
Regular
✔ Username
AD service account OR AD user
✔ Password
AD account password
▶ Critical Notes (Exam + Real Life)
⚠ Do NOT include cn=users in Base DN unless you want to limit LDAP scope
⚠ Base DN represents the domain, not a specific user
⚠ dsquery works only on Domain Controllers
⚠ Regular bind uses username + password (not anonymous)
▶ Exam One-Liner (Memorize This)
✔ Use dsquery user to identify the domain components (dc=) and configure them as the Base DN for LDAP regular bind.

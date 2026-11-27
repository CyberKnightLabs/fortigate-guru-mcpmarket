---
topic: "LDAP Authentication Test"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# LDAP Authentication Test

★ LDAP Authentication Test — Real Output Example (FortiGate)
▶ Test Command Used
🔐 diagnose test authserver ldap lab-ldap forti <password>
▶ Actual Output (Your Example)
✔ authenticate 'forti' against 'lab-ldap' succeeded!
✔ Group membership(s)
  CN=Domain Users,CN=Users,DC=lab,DC=local
✔ Domain of user is lab.local
▶ How to Read This Output (Line by Line)
🟢 Authentication succeeded
→ User forti successfully authenticated against LDAP server lab-ldap
🧩 Group membership(s)
→ User is a member of the AD group:
  Domain Users
📛 Domain of user
→ User belongs to AD domain:
  lab.local
▶ What This Confirms (Very Important)
✔ LDAP server is reachable
✔ Bind account works
✔ Base DN is correct
✔ sAMAccountName lookup works
✔ User credentials are valid
✔ Group membership retrieval works
👉 LDAP configuration is CORRECT
▶ What You Can Do After This
🔐 Use this LDAP server for:
SSL VPN authentication
Firewall policy authentication
Admin login (remote LDAP admin)
Group-based access control
▶ Common Exam / Interview One-Liner
✔ A successful diagnose test authserver ldap output confirms authentication, user DN lookup, and group membership retrieval from Active Directory.
FortiGate-70G (root) # show user ldap
```
config user ldap
    edit "lab-ldap"
        set server "10.71.10.10"
        set cnid "sAMAccountName"
        set dn "dc=lab,dc=local"
        set type regular
        set username "lab\\administrator"
        set password ENC <REDACTED>
    next
end
```
FortiGate-70G (root) # diagnose test authserver ldap lab-ldap  forti <password>
authenticate 'forti' against 'lab-ldap' succeeded!
Group membership(s) - CN=Domain Users,CN=Users,DC=lab,DC=local
Domain of user is lab.local

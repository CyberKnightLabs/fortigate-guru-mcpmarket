---
topic: "OBJECT and Secuity Fabric"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# OBJECT and Secuity Fabric

🧱 What Are "Objects" in Fortinet?
In FortiOS, an object is a reusable definition like:
<!-- img-text:1 -->
| Type | Example |
|---|---|
| Address Object | `HR_Subnet = 10.1.20.0/24` |
| Service Object | `Web_TCP_443` |
| Schedule | `Office_Hours = 8AM–5PM` |
| User Group | `Remote_Admins` |

These are used inside firewall policies, NAT rules, SD-WAN rules, etc.
<!-- /img-text:1 -->
🔗 What Happens to Objects in the Security Fabric?
When you enable Security Fabric between FortiGates (e.g., root + branches), the Fabric synchronizes objects automatically, so you can define them once and use them everywhere.
🔁 Object Unification & Sync
Let’s break it down:
🔹 On the Root FortiGate:
You define global objects like Branch_VPN_Subnet
The root pushes this to all downstream FortiGates via the Fabric
```
config system csf
  set fabric-object-unification default
```
On Downstream FortiGates:
They can either:
Accept and use shared objects from the root (default)
Or opt out by setting:
```
config system csf
  set configuration-sync local
```
🧪 Real-World Example: HQ and 3 Branch Firewalls
Let’s say you have:
HQ FortiGate (root)
Branch1, Branch2, Branch3 FortiGates (downstream)
You define these objects on the HQ FortiGate:
HR_Subnet = 10.1.20.0/24
Web_Server = 10.2.2.2
<!-- img-text:2 -->
🔒 Object Directionality

| Object Sync Direction | Behavior |
|---|---|
| Root → Downstream | Default. Objects created on root are shared globally. |
| Downstream → Root | Only if the downstream is set to default mode. Root can aggregate and push again. |
| Downstream (local only) | If set to `local`, objects are not synced or received. |
<!-- /img-text:2 -->
Service_HTTPS = TCP/443
<!-- img-text:3 -->
🔗 What Types of Objects Are Shared Across the Security Fabric?

When the **Security Fabric object sync** is enabled (`fabric-object-unification`), the following **categories of objects** are synchronized **from the root FortiGate to downstream FortiGates**:

| Category | Examples | Shared? |
|---|---|---|
| Address | Subnet, IP Range, FQDN, Geography | ✅ Yes |
| Address Groups | `Branch_Subnets`, `Restricted_IPs` | ✅ Yes |
| Service | TCP/UDP ports, groups | ✅ Yes |
| Schedules | `WorkHours`, `Maintenance_Window` | ✅ Yes |
| User Groups | FortiGate local groups (NOT external) | ⚠️ Only local ones |
| Tags / Labels | Fabric-wide tags | ✅ Yes |
| Policy Objects | If object has `set fabric-object enable` | ✅ Yes |
| Custom Categories | Used in Web Filtering | ✅ Yes |
| FQDN-based Addresses | Domain names like `*.example.com` | ✅ Yes |
| Static Routes / SD-WAN Rules | ❌ No — these are local-only | |
<!-- /img-text:3 -->

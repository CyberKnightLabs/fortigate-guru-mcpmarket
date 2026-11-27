---
topic: "diagnose debug rating"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# diagnose debug rating

Lesson — diagnose debug rating (FortiGate)
1. What diagnose debug rating is (plain definition)
```
diagnose debug rating shows how FortiGate evaluates and assigns a rating (risk score) to traffic based on security profiles.
```
It explains why traffic is allowed, blocked, or logged by features such as:
Web Filter
Application Control
IPS
Antivirus
DNS Filter
This command is about security decision logic, not routing or sessions.
2. What “rating” means in FortiOS
In FortiOS, a rating represents the security risk level of traffic or a destination, based on:
Category reputation
Application behavior
IPS signatures
Malware intelligence
FortiGuard services
That rating is then compared against policy/profile actions (allow, block, monitor).
3. When you should use diagnose debug rating
Use it when:
Traffic is blocked unexpectedly
Traffic is allowed when it should be blocked
You want to know which security profile made the decision
Logs are not clear enough
Typical questions it answers:
Which profile blocked this traffic?
What rating caused the block?
Was it Web Filter, IPS, or App Control?
4. How it works conceptually (step-by-step)
Packet enters FortiGate
Matches a firewall policy
Security profiles are applied
FortiGate:
Queries FortiGuard (if needed)
Calculates a rating
Rating is compared to profile thresholds
Final action is taken (allow / block / log)
```
diagnose debug rating reveals steps 4–6.
```
5. How to use it (basic workflow)
Enable debug
```
diagnose debug enable
diagnose debug rating enable
```
(Optional) Filter by IP:
```
diagnose debug flow filter addr <IP>
```
Generate traffic, then disable:
```
diagnose debug rating disable
diagnose debug disable
```
6. What the output tells you
Typical output elements show:
Security feature involved (Web Filter, IPS, App Control, etc.)
Category or signature name
Rating / score
Threshold comparison
Final decision (allow / block)
This lets you map the decision directly to a profile setting.

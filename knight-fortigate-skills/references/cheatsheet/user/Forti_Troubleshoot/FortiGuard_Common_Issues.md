---
topic: "🔐 FortiGuard Common Issues"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# 🔐 FortiGuard Common Issues

🔐 FortiGuard Common Issues
Web Filtering & Antispam — Quick Cheat Sheet
▶ Scenario: Not using FortiGuard Anycast
When Anycast is disabled, FortiGate uses direct UDP communication to FortiGuard servers, which is more sensitive to ISP filtering.
Typical config (example):
Anycast: Disabled
Protocol: UDP
Port: 53 or 8888
⚠ Issue 1: ISP blocks non-DNS traffic on UDP/53
What happens
FortiGuard queries fail
Web Filter / Antispam lookups time out
Why
Some ISPs only allow real DNS on port 53
Fix
Switch FortiGuard to UDP/8888
Key idea
Port 8888 is Fortinet’s preferred UDP port for rating traffic
⚠ Issue 2: ISP blocks UDP/8888
What happens
FortiGuard servers unreachable
Rating requests fail
Why
Some ISPs block uncommon UDP ports
Fix
Fall back to UDP/53
Key idea
Try 53 ↔ 8888 depending on ISP behavior
⚠ Issue 3: ISP blocks traffic based on source port
What happens
FortiGuard traffic intermittently fails
Happens even if destination port is allowed
Why
ISP drops packets with low or fixed source ports
Fix
Force FortiGate to use a safe ephemeral source port range
```
config system global
    set ip-src-port-range 1031-4999
end
```
Key idea
Avoid well-known or restricted source ports
🧠 Design & Troubleshooting Notes (Exam Gold)
Anycast = preferred and more resilient
Non-Anycast = manual tuning may be required
UDP FortiGuard is:
Faster
More sensitive to ISP filtering
Source-port filtering issues are ISP-side, not FortiGate bugs
🧠 One-Line Memory Hooks
53 blocked? → try 8888
8888 blocked? → try 53
Random drops? → fix source port range
Best fix? → use Anycast

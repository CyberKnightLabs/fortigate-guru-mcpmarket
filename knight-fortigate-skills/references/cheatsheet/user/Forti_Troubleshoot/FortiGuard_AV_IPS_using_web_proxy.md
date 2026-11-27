---
topic: "FortiGuard AV:IPS using web proxy"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGuard AV:IPS using web proxy

🔐 FortiGuard Troubleshooting
Antivirus & IPS (Quick Cheat Sheet)
🌐 Default Update Behavior
FortiGate downloads AV & IPS updates using:
TCP 443 (HTTPS)
Communication is:
Outbound only
Control-plane traffic
Global scope (not per-VDOM)
🔁 Using a Web Proxy for FortiGuard
FortiGate can fetch updates through an HTTP/HTTPS proxy.
When to use a proxy
Direct Internet access is restricted
Only proxy access is allowed
Corporate egress control is enforced
⚙ Proxy Configuration (AV / IPS Updates)
Configured under autoupdate tunneling:
```
config system autoupdate tunneling
    set status enable
    set address <proxy_ip_or_fqdn>
    set port <proxy_port>
    set username <username>
    set password <password>
end
```
🧠 Important Behavior Change (Exam-Relevant)
🔹 DNS is NOT required when using a proxy
FortiGate sends FortiGuard requests directly to the proxy
Proxy handles DNS resolution
Useful when:
FortiGate has no DNS access
DNS is blocked or restricted

---
topic: "FortiGuard communcation : vdom"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGuard communcation : vdom

🔐 FortiGuard Web Filtering & Antispam – Cheat Sheet
🌐 Purpose
FortiGuard provides real-time threat intelligence for:
Web Filtering
Antispam
Antivirus
IPS
Application Control
Botnet / Reputation services
All intelligence is delivered from FortiGuard global infrastructure.
🔄 FortiGuard Communication Flow (End-to-End)
1️⃣ DNS Resolution
FortiGate performs a DNS A-record lookup to resolve FortiGuard service FQDNs.
Common FortiGuard FQDNs:
service.fortiguard.net → UDP, worldwide
securewf.fortiguard.net → HTTPS, worldwide
usservice.fortiguard.net → UDP, US-only
ussecurewf.fortiguard.net → HTTPS, US-only
euguardservice.fortinet.net → UDP/HTTPS, EU-only
2️⃣ DNS Reply
DNS server responds with available FortiGuard server IPs (ordered list).
3️⃣ License & Server List Check
FortiGate sends:
License validation
Service entitlement check
Request for optimal FortiGuard server list
4️⃣ Server Status Returned
FortiGuard responds with:
Server availability
Priority order
Health status
5️⃣ Security Queries
FortiGate sends live queries (URL rating, spam score, reputation, etc.) to the first available server.
Protocols used:
UDP (fast, stateless)
HTTPS/443 (secure, proxy-friendly, recommended)
6️⃣ Failover Logic
If no response within ~2 seconds:
➡️ FortiGate automatically retries the next server in the list.
This ensures:
High availability
Low latency
No single point of failure
🚦 Transport & Ports (Important for Firewalls)
DNS: UDP/53
FortiGuard UDP services: UDP/8888 (varies by service)
Secure FortiGuard: TCP/443
NTP strongly recommended (time-based validation)
🧠 Key Design & Best-Practice Notes
HTTPS FortiGuard is preferred in restricted networks
UDP FortiGuard is faster, but more sensitive to packet loss
FortiGate dynamically selects closest/healthiest servers
FortiGuard traffic is control-plane, not user data plane
Works independently of user traffic policies
🧩 Critical Question: Which VDOM Sends Traffic to FortiGuard?
✅ Answer (Very Important for NSE / Real Deployments)
🔹 ONLY the Management VDOM is responsible for FortiGuard communication
That means:
✔️ Root VDOM (default), or
✔️ A dedicated management VDOM (if configured)
❌ Traffic / Security VDOMs:
Do NOT directly communicate with FortiGuard servers
They consume FortiGuard databases locally from the management plane

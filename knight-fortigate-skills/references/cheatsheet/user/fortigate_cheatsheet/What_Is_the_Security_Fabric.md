---
topic: "What Is the Security Fabric"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What Is the Security Fabric

What Is the Fortinet Security Fabric?
📖 Definition (Slide 1)
A unified enterprise security architecture where all Fortinet (and even some third-party) devices are integrated into a single defense and visibility system.
💡 Analogy:
Think of it like Fortinet’s version of a nervous system:
FortiGate is the brain (NGFW/SD-WAN)
Other products are the eyes (FortiAnalyzer), hands (FortiAP), reflexes (FortiClient), and spine (FortiManager)
The Fabric is the nerves connecting everything — sharing telemetry, automation, policies, and threat intelligence.
🔁 Core Attributes (Slide 1)
Broad → Covers endpoints, cloud, LAN, WAN, firewall, sandbox, email, etc.
Integrated → Shares intelligence & config centrally
Automated → Takes action automatically on detected threats
📌 Example: FortiGate detects malware on a client → alerts FortiAnalyzer → triggers FortiClient to isolate the device.
🧩 Fabric Tiers (Slide 2)
1. Core
Required for Security Fabric to function
Always includes FortiGate
Must include one of:
FortiAnalyzer
FortiAnalyzer Cloud
FortiGate Cloud
2. Recommended
FortiManager (central config)
FortiAP (Wi-Fi), FortiSwitch (LAN), FortiClient (endpoint)
FortiSandbox, FortiNDR (threat detection), FortiDeceptor (honeypot)
Adds depth to control and detection
3. Extended
Other Fortinet or third-party tools integrated using APIs
Example: SIEMs, ticketing systems, 3rd party cloud APIs (AWS, Azure)
🏗️ How Do You Implement It? (Slide 3)
One FortiGate is the root firewall
Others (branches) join as downstream nodes
FortiAnalyzer connects for centralized logging/analytics
Internal Segmentation Firewalls (ISFWs) separate zones (branch1, branch2, etc.)
🧠 If there's a breach in branch2, ISFW can contain the threat locally and Fabric will alert centrally
🛠️ Step-by-Step Setup (Slides 4 & 5)
On the Root FortiGate:
Enable logging to FortiAnalyzer (1A)
```
Set role = Fabric Root (1B)
```
Enable "Security Fabric Connection" on interfaces (1C)
On the Downstream FortiGate:
```
Set role = Join Existing Fabric (2A)
```
Enable “Security Fabric Connection” and device detection (2B)
Final Step:
Authorize the downstream FortiGate from the root (step 3)
🔄 Object Synchronization (Slide 6)
The Fabric shares firewall objects (addresses, services, policies) automatically.
From Root → to downstream → to sub-branches
Examples of objects:
Address groups (Internal_Web)
Services (custom DNS, TCP/UDP ports)
Categories (tags)
Commands:
```
config system csf
  set configuration-sync default
  set fabric-object-unification default
end
```
✅ Why Do We Need Security Fabric?
Now let me answer your question clearly.
🔥 Problem Without Fabric:
Devices operate in silos (firewall, Wi-Fi, endpoints, etc.)
No visibility across the full attack surface
Logs are everywhere, making it hard to correlate threats
No automation = slower response to attacks
✅ What Security Fabric Solves
<!-- img-text:1 -->
What Security Fabric Solves

| Benefit | Explanation | Real-World Example |
|---|---|---|
| Centralized Visibility | See network, endpoints, WAN, cloud in one console | FortiGate detects C2 traffic → Fabric shows what user, app, device |
| Threat Correlation | Combines logs from FW, endpoint, email, cloud | Email contains link → clicked on endpoint → blocked at DNS |
| Automated Response | Fabric connectors trigger actions | FortiAnalyzer sees malware → tells FortiClient to isolate host |
| Unified Policy | Shared object DB and config sync | All branch FortiGates use same "HR Subnet" object |
| Reduces Admin Overhead | One-click deployment, dynamic group tagging, object propagation | Add new IP to "web server" group → auto updated everywhere |
| API Integration | Add 3rd party tools like SIEMs, ITSM, cloud | Auto-send alerts to Splunk, trigger ServiceNow ticket |
<!-- /img-text:1 -->

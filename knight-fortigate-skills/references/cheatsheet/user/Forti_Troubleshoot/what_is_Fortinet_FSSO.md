---
topic: "what is Fortinet FSSO?"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# what is Fortinet FSSO?

★ Fortinet FSSO — The Big Picture (The Story)
Fortinet FSSO (Fortinet Single Sign-On) is designed to map a logged-in AD user to an IP address so that FortiGate can apply identity-based policies without forcing users to authenticate again.
In simple terms:
User logs in to Windows →
Windows knows who logged in →
FSSO learns who + which IP →
FortiGate enforces policy based on user or group, not IP.
No captive portal. No manual login. Transparent identity enforcement.
★ Core FSSO Components (From the Diagram)
[1] FortiGate
Role: Policy Enforcement Point
• Receives user ↔ IP mappings
• Applies identity-based firewall policies
• Communicates with Collector Agent on TCP 8000
[2] Collector Agent (Windows Server)
Role: Central Brain of FSSO
• Installed on a Windows server
• Collects login events
• Correlates username + IP + AD groups
• Sends data to FortiGate
Key Ports:
• TCP 8000 → Collector → FortiGate
• TCP 445 → Collector ↔ Domain Controllers
• UDP 8002 → Agents → Collector
[3] Domain Controller (DC Agent Mode)
Role: Event Source
• DC Agent installed directly on DC
• Sends logon events (Event IDs 4624, 4634, etc.)
• Communicates with Collector via UDP 8002
Best for:
• High accuracy
• Fast login detection
[4] Polling Mode (Agentless DC)
Role: Fallback / Lightweight Mode
• No agent installed on DC
• Collector polls DC via TCP 445
• Reads security logs remotely
Trade-off:
• Easier to deploy
• Less real-time than DC Agent mode
[5] TS Agent (Terminal / Citrix Server)
Role: Multi-User Awareness
• Installed on Terminal Server / Citrix
• Tracks multiple users sharing one IP
• Sends user↔session mappings to Collector
Uses:
• UDP 8002 → Collector
★ FSSO Communication Flow (Step-by-Step)
[1] User logs in to Windows
[2] DC records authentication event
[3] DC Agent or Polling detects the login
[4] Collector maps:
  User
  IP address
  AD group membership
[5] Collector sends mapping to FortiGate
[6] FortiGate enforces identity-based policy
★ Required Ports (Critical for Exams & Real Life)
Between Collector and FortiGate
• TCP 8000
Between Collector and DCs (Polling Mode)
• TCP 445
• TCP 139
Between DC Agent / TS Agent and Collector
• UDP 8002
★ Mandatory Windows Requirements (From Doc)
• Remote Registry service must be running on workstations
• Workstations must have correct DNS registration
• DNS must update when IP address changes
• Collector periodically verifies user is still logged in
★ FSSO Deployment Models (Quick Comparison)
DC Agent Mode
• Best accuracy
• Real-time
• Requires agent on DC
Polling Mode
• No DC agent
• Easier deployment
• Slightly delayed detection
TS Agent Mode
• Required for Citrix / RDS
• Handles multiple users per IP
★ Why Fortinet Uses FSSO (Design Philosophy)
Fortinet’s approach is:
• Authentication stays with AD
• FortiGate stays a policy engine
• Identity is learned, not requested
This avoids:
• Re-authentication prompts
• Captive portals
• Broken user experience
And enables:
• User-based firewall rules
• AD group-based security
• Seamless enterprise access control

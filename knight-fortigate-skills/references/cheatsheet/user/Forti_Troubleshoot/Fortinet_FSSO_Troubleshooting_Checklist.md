---
topic: "Fortinet FSSO Troubleshooting Checklist"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Fortinet FSSO Troubleshooting Checklist

★ Fortinet FSSO Troubleshooting Checklist (Practical Flow)
Think of FSSO troubleshooting as following the identity path from AD → Collector → FortiGate → Policy.
🔌 1. FortiGate ⇄ Collector Agent Connectivity
Question:
Is the TCP connection between FortiGate and the Collector Agent established?
What to verify:
• FortiGate can reach the Collector Agent
• TCP 8000 is open
• Collector Agent status shows Connected
Why this matters:
If this link is down, FortiGate will never receive user logins, even if AD works perfectly.
🧠 2. Collector Agent ⇄ Domain Controllers
Question:
Is the Collector Agent properly monitoring all Domain Controllers?
What to verify:
• All DCs are listed in the Collector Agent
• Monitoring mode is correct:
 – DC Agent mode (UDP 8002)
 – Polling mode (TCP 445 / 139)
Why this matters:
Users may authenticate against different DCs.
Missing one DC = missing users.
🪪 3. Domain Controller Login Events
Question:
Is the Domain Controller generating login events?
What to verify:
• Windows Security logs show logon events
• Typical Event IDs:
 – 4624 (logon)
 – 4634 (logoff)
Why this matters:
FSSO is event-driven.
No event = no user mapping.
📥 4. Collector Agent Receiving Login Events
Question:
Is the Collector Agent actually receiving login events?
What to verify:
• Collector Agent logs show user logins
• Login timestamps update when users sign in
Why this matters:
This confirms AD → Collector visibility is working.
👥 5. Collector Agent User Table
Question:
Does the Collector Agent list active FSSO users?
What to verify:
• Username
• IP address
• AD group membership
Why this matters:
If users appear here but not on FortiGate, the issue is downstream, not AD.
🔁 6. FortiGate Receiving FSSO Data
Question:
Is FortiGate receiving login events from the Collector?
What to verify:
• FortiGate FSSO status shows updates
• No connection or authentication errors
Why this matters:
Confirms Collector → FortiGate data flow.
📋 7. FortiGate Active FSSO Users
Question:
Does FortiGate list the active FSSO users?
What to verify:
• Usernames appear on FortiGate
• IP mapping matches workstation
• Groups are populated
Why this matters:
FortiGate policies rely only on what FortiGate knows, not what AD knows.
🧩 8. User Groups & Authentication Rules
Question:
Are user group information and authentication rules properly configured?
What to verify:
• Correct AD groups mapped in FortiGate
• Identity-based firewall policies reference those groups
• Correct interface and source networks used
Why this matters:
FSSO may work perfectly, but wrong group mapping = policy mismatch.
🧠 Mental Model for Exams & Real Life
If FSSO fails, ask in this order:
1️⃣ Can FortiGate talk to Collector?
2️⃣ Can Collector see all DCs?
3️⃣ Are DCs generating login events?
4️⃣ Does Collector list users?
5️⃣ Does FortiGate list users?
6️⃣ Do policies match user groups?
<!-- img-text:1 -->[screenshot text omitted]<!-- /img-text:1 -->

---
topic: "🧠 Session Helper"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# 🧠 Session Helper

🧠 Session Helper — What Problem It Solves (Core Idea)
A session helper is a FortiGate kernel feature that:
• Inspects application payload (Layer-7 control channel)
• Dynamically creates expected (pinhole) sessions
• Rewrites IP/port inside payload when NAT is used
This is required for protocols where data ports are negotiated inside the control channel, such as:
FTP (active & passive)
SIP
H.323
RTSP
TFTP
📌 Why FTP Breaks Without Session Helper (Active FTP Case)
Active FTP basics
Control channel: Client → Server TCP/21
Data channel: Server → Client TCP/20 → random client port
The client tells the server where to send data using the FTP PORT command.
Example payload:
PORT 10,0,1,10,216,106
→ Means 10.0.1.10 : 55402
❌ Active FTP + NAT + NO Session Helper
What happens (based on your diagram):
• Client IP = 10.0.1.10
• NAT translates to = 10.200.1.1
• FTP payload still contains 10.0.1.10
Server behavior:
Server opens data connection to 10.0.1.10
That IP is private / unreachable
Data channel FAILS
Key problem:
➡ NAT does NOT modify payload by default
✅ Active FTP + NAT + Session Helper (Correct Behavior)
With FTP session helper enabled:
1️⃣ FortiGate detects FTP control traffic
2️⃣ Reads the PORT command inside payload
3️⃣ Rewrites embedded IP + port
4️⃣ Creates an expected (pinhole) session
5️⃣ Allows inbound data connection automatically
Result:
✔ Data channel succeeds
✔ No explicit inbound firewall policy needed
🔍 What You See in Debug (Very Important)
From your debug flow reference:
run helper-ftp(dir=original)
Meaning:
• FTP helper is actively parsing payload
• Helper logic executed successfully
🔎 Expected Session Created (Key Proof)
Command:
diagnose sys session list expectation
What this shows:
• Dynamically created pinhole session
• Source/destination translated correctly
• Temporary allow for inbound data flow
This is THE confirmation that session helper is working.
⚙️ Where Session Helpers Live (FortiOS 7.6)
Session helpers are global kernel objects, NOT firewall policies.
Location:
config system session-helper
🛠️ FTP Session Helper — Default Entry
Typical default FTP helper:
Protocol: TCP
Port: 21
Helper: ftp
You can view them with:
show system session-helper
🧪 Useful Session Helper CLI (Cheat Sheet)
```
Show all helpers
show system session-helper
```
Find FTP helper
```
show system session-helper | grep ftp
```
Disable FTP helper (for testing only)
```
config system session-helper
edit <ID>
set status disable
end
```
⚠ After disabling:
Active FTP with NAT will FAIL
Passive FTP may still work
🧠 Session Helper vs Firewall Policy (Critical Difference)
Session Helper:
• Parses payload
• Creates dynamic sessions
• Rewrites IP/port in payload
• Happens before policy lookup
Firewall Policy:
• Static match (IP/port/interface)
• Cannot see payload negotiation
• Cannot open dynamic pinholes
➡ Session helpers work at kernel level
📊 Active vs Passive FTP (Quick Compare)
Active FTP:
• Server initiates data connection
• REQUIRES session helper with NAT
• Breaks most often
Passive FTP:
• Client initiates both connections
• Usually works without helper
• Easier for firewalls
🧠 Exam & Troubleshooting Keywords (Remember These)
If you see:
run helper-ftp
expectation session
pinhole session
payload IP rewrite
👉 Session helper is involved
If you see:
Data channel fails
Control channel OK
NAT in path
👉 Session helper missing or disabled

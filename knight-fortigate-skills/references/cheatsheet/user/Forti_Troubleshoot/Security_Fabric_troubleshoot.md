---
topic: "Security Fabric troubleshoot"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Security Fabric troubleshoot

🧵 Security Fabric – Downstream Troubleshooting Cheat Sheet
🚨 Problem Symptoms
🔴 Unsuccessful connection
🔴 Downstream device not authorized
🔴 Fabric shows “Not Connected”
🟡 Device visible but not functional
🔍 Step 1 – Check Pending Authorization (ROOT FortiGate)
🧠 Meaning:
Downstream reached the root, but root has NOT trusted it yet.
🔎 Verify pending devices
➡️ Run on Fabric Root FortiGate
```
diagnose sys csf authorization pending-list
```
What to look for:
✔ Serial number listed
✔ IP address of downstream
✔ Appliance = fortigate
If it appears here → authorization is required.
✅ Step 2 – Authorize the Downstream Device
🧑‍💻 Option A: Authorize via CLI (FAST & EXAM-FRIENDLY)
➡️ Run on Fabric Root FortiGate
```
diagnose sys csf authorization accept SERIAL_NUMBER
```
✔ Immediate trust
✔ Telemetry resumes
✔ Fabric connects
🖥️ Option B: Authorize via GUI
➡️ On Fabric Root FortiGate:
System → Firmware & Registration
Locate “device requires authorization”
Click Authorize
🧪 Step 3 – Validate from NON-ROOT FortiGate (Downstream)
🧠 This confirms if Fabric daemon (csfd) is healthy.
➡️ Run on Downstream FortiGate
```
diagnose test application csfd 1
```
✅ Healthy output indicators
🟢 status: Active
🟢 link-ok
🟢 SSL-ok
🟢 hello-ok
🟢 auth-ok
🟢 no response: 0
If all above are OK → Fabric control plane is UP.
🔗 Step 4 – Confirm Upstream Relationship (Downstream Side)
➡️ Run on Downstream FortiGate
```
diagnose sys csf upstream
```
What you MUST see:
✔ Upstream serial number
✔ Upstream IP
✔ Port: 8013
✔ Connection status: Authorized
❌ If status ≠ Authorized → Fabric will NOT work.
🌳 Step 5 – Confirm Downstream Visibility (ROOT Side)
➡️ Run on Fabric Root FortiGate
```
diagnose sys csf downstream
```
What to verify:
✔ Downstream serial shown
✔ Management IP correct
✔ data received: Y
✔ vdom correct
✔ admin-port: 443
✔ authorizer = root FortiGate
🧠 How to Read Fabric Status Internals
<!-- img-text:1 -->
| Indicator | Meaning |
|---|---|
| link-ok | Network reachability OK |
| SSL-ok | TLS handshake successful |
| hello-ok | Fabric hello exchange complete |
| auth-ok | Device authorized |
| data received: Y | Fabric telemetry flowing |
<!-- /img-text:1 -->
⚠️ Common Mistakes (EXAM GOLD)
❌ Device visible ≠ Authorized
❌ Discovery (UDP 8014) ≠ Telemetry (TCP 8013)
❌ HTTPS enabled ≠ Security Fabric allowed
❌ IPsec up ≠ Fabric allowed
❌ Firewall policy ≠ Local-in permission
🧠 One-Line NSE Exam Answer
If a downstream FortiGate appears in the Security Fabric but is not connected, verify pending authorization on the root FortiGate and accept it using diagnose sys csf authorization.
🎯 Memory Hook (Easy to Remember)
🔍 See device → Discovery works
🔐 Authorize device → Telemetry works
🧵 Telemetry works → Fabric works

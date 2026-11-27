---
topic: "Troubleshoot security Fabric"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Troubleshoot security Fabric

Troubleshoot security Fabric
Root Causes (Explained Properly)
1️⃣ Administrative access disabled on upstream (Root) FortiGate
Security Fabric requires explicit administrative access
If the interface toward the downstream device does not allow Security Fabric, TCP 8013 will fail
Key point:
HTTPS/SSH being enabled is not sufficient.
2️⃣ FortiOS firmware mismatch
Fabric requires compatible major versions
Example:
Root: 7.6.x
Downstream: 7.0.x → ❌ may discover but fail telemetry
Rule of thumb (exam-safe):
Same major version = safe
One version gap = risky
Two version gap = unsupported
3️⃣ Device not authorized on root FortiGate
Downstream initiates connection
Root silently drops enforcement until authorized
UI symptom:
“1 device requires authorization”
Until authorized:
Discovery works (UDP 8014)
Telemetry fails (TCP 8013)
4️⃣ Wrong IP configured for upstream FortiGate
Downstream connects only to the IP you configured
No auto-correction
NAT, VPN, or routing asymmetry breaks it
5️⃣ FortiGate not in NAT mode
Security Fabric requires NAT mode
Transparent mode breaks:
Fabric authentication
Telemetry trust model
This is explicitly enforced, not a recommendation.
6️⃣ TCP 8013 blocked (MOST COMMON REAL ISSUE)
Telemetry never comes up
Fabric looks “half alive”
Reality check:
IPsec tunnel up ≠ Fabric allowed
You still need policies permitting TCP 8013
7️⃣ UDP 8014 blocked
Discovery fails
Devices never appear
No topology, no auto-logging behavior

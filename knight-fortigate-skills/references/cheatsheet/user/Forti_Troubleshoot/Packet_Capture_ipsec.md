---
topic: "Packet Capture ipsec"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Packet Capture ipsec

🧪 Packet Capture Commands (Most Important)
🟢 No NAT
IKE traffic
```
diagnose sniffer packet <port> 'host <remote-gw> and udp port 500'
```
ESP traffic
```
diagnose sniffer packet any 'host <remote-gw> and esp'
```
➡️ ESP appears as IP protocol 50, not UDP.
🟡 With NAT / NAT-T
IKE + ESP traffic
```
diagnose sniffer packet any 'host <remote-gw> and (udp port 500 or udp port 4500)'
```
➡️ After NAT detection:
IKE = UDP 4500
ESP = UDP 4500 (encapsulated)
🔐 Why NAT-T Changes Everything (Exam Gold)
NAT breaks ESP because ESP has no ports
NAT-T wraps ESP inside UDP 4500
This allows:
NAT traversal
Firewall friendliness
Session tracking
⚙️ Custom IKE / NAT-T Ports (Advanced / Rare)
IKE ports can be changed globally (CLI only):
```
config system settings
    set ike-port <1024-65535>
    set ike-tcp-port <1-65535>
end
```
⚠️ Both peers must match or Phase 1 fails.

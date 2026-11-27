---
topic: "central-nat"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# central-nat

<!-- img-text:1 -->
🛠️ Important behavior changes once you enable Central NAT:

| Before (Default Mode) | After Enabling Central NAT |
|---|---|
| NAT is inside firewall policy (toggle) | NAT is separated from policies |
| VIPs directly used inside policies | VIP DNAT handled automatically |
| No Central NAT table | Central SNAT table becomes available |
| Simpler for small networks | Cleaner and scalable for big networks |
<!-- /img-text:1 -->
🔥 If you DON'T enable "Central NAT Table"
You will only see NAT options inside the Firewall Policy form.
No Central NAT menu will appear.
You cannot do object-based NAT matching separately.
✅ That’s why you must enable it first if you want full enterprise control.
<!-- img-text:2 -->
📋 Mini Cheatsheet for GUI Central NAT

| Task | GUI Location | Key Settings |
|---|---|---|
| Enable Central NAT | System > Feature Visibility | Turn ON "Central NAT Table" |
| Create SNAT Rule | Policy & Objects > Central NAT | Source, Destination, Interface |
| Create DNAT (VIP) Rule | Policy & Objects > Virtual IPs | External IP ➔ Mapped IP |
| Create Firewall Policy | Policy & Objects > Firewall Policy | Just filtering, no NAT toggling |
<!-- /img-text:2 -->

---
topic: "ipsec common issues :resolution"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ipsec common issues :resolution

<!-- img-text:1 -->
| Problem | Output of IKE debug | Common causes | Common solutions |
|---|---|---|---|
| Tunnel is not coming up | Error: negotiation failure | IPsec configuration mismatch | Verify phase 1 and phase 2 configurations between both peers |
| Tunnel is not coming up | Error: no SA proposal chosen | IPsec configuration mismatch | Verify phase 1 and phase 2 configurations between both peers; Enable NAT-Traversal |
| Tunnel is unstable | DPD packet lost | ISP issue | Check internet connection; Enable NAT-Traversal |
| Tunnel is up but traffic doesn't pass through it | Error in debug flow: no matching IPsec selector, drop | Traffic not matching quick mode selector | Verify quick mode selectors are correct |
| Tunnel is up but traffic doesn't pass through it | Error in debug flow: no matching IPsec selector, drop | NAT is enabled | Disable NAT on the VPN firewall policy |
| Tunnel is up but traffic doesn't pass through it | Routing issue | Route missing or pointing to wrong device | Verify route is correctly defined; Enable NAT-Traversal |
<!-- /img-text:1 -->

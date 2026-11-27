---
topic: "central nat vs VIP"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# central nat vs VIP

<!-- img-text:1 -->
Caveats / Gotchas

| Caveat | Explanation |
|---|---|
| ❌ VIP/central SNAT are independent | **VIPs still stay in their own place** — only SNAT is centralized. You must manage DNAT (VIP) separately from Central SNAT rules. |
| 🔥 Firewall policy **must match real IPs** | You can't match on VIP objects unless you **enable** `match-vip` — just like we discussed. |
| 💥 Misalignment = traffic dropped | If Central NAT doesn't match a rule (e.g., missing rule for source NAT), and the firewall policy allows traffic — it may be dropped or routed incorrectly. |
| 🔄 Must manage NAT state globally | All NAT behavior is now managed **only** in Central NAT — firewall policies no longer control SNAT. This can be confusing during transition. |
| 👷 Extra rules needed | If you used "hide-NAT" per rule before, now you have to create **individual SNAT rules** per use case. |
<!-- /img-text:1 -->

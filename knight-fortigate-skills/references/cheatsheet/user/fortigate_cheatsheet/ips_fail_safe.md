---
topic: "ips fail safe"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ips fail safe

<!-- img-text:1 -->
```
config ips global
  set fail-open [enable|disable]
end
```
- `enable`: Packets can still be transmitted without IPS scanning while in conserve mode
- `Disable` (default): Packets are dropped for new incoming sessions.
<!-- /img-text:1 -->

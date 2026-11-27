---
topic: "seamless fa"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# seamless fa

Tips
Always enable session-sync for seamless failover:
```
config system ha
  set session-pickup enable
end
```
  Use reliable servers (e.g., Google DNS) for remote link monitoring
  Choose realistic thresholds and avoid unnecessary flapping

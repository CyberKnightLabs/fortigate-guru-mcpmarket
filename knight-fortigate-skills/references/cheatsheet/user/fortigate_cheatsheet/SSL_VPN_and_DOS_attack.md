---
topic: "SSL VPN and DOS attack"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SSL VPN and DOS attack

SSL VPN and DOS attack
  http-request-header-timeout defines how long FortiGate will wait to receive a full HTTP request header after the initial connection is established.
  A DoS attack can involve opening many partial connections and never completing the header — exhausting system resources.
  By lowering this timeout, FortiGate quickly drops slow or incomplete SSL VPN requests, helping defend against slow HTTP DoS attacks (like Slowloris).

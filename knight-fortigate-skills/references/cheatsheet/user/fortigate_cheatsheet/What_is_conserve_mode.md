---
topic: "What is conserve mode"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What is conserve mode

What is conserve mode:
A FortiGate goes into the "conserve mode" state as a self protection measure when a memory shortage appears on the system. When entering conserve mode the FortiGate activates protection measures in order to recover memory space. When enough memory is recovered, the system is leaving/exiting the conserve mode state and releases the protection measures.
The differences between proxy conserve mode and kernel conserve mode:
There are two types of conserve mode: proxy conserve mode and kernel conserve mode.
Proxy Conserve Mode:
Proxy conserve mode can be triggered when using proxy-based inspection.

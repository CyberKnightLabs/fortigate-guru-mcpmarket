---
topic: "clean specific session (nat)"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# clean specific session (nat)

<!-- img-text:1 -->
🔥 4. Smart Way: Clear Only Sessions from a Source Subnet

✅ Example: Clear all sessions from `192.168.10.0/24` subnet.

```
diagnose sys session filter src 192.168.10.0/24
diagnose sys session clear
```

✅ This clears only the filtered sessions, not everything globally.
<!-- /img-text:1 -->

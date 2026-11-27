---
topic: "Static URL Filter"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Static URL Filter

Static URL Filter
This is a manual URL-based control layer. It’s useful when FortiGuard doesn’t categorize a site or you need hard overrides.
▫️ Block invalid URLs
Rejects malformed URLs (e.g., double slashes, garbage characters).
🛡️ Helps prevent basic exploit attempts or evasions.
▫️ URL Filter
Lets you create manual allow/block lists.
🎯 Use when you need specific domain control, e.g.:
Block facebook.com
Allow training.facebook.com
▫️ Block malicious URLs (FortiSandbox)
Integrates real-time intel from FortiSandbox, which identifies zero-day threats and command & control (C2) URLs.
🔐 Adds AI-driven defense on top of FortiGuard categories.
▫️ Content Filter
Filters by keywords or patterns in the URL or page content.
Use when blocking file extensions, pathnames, or keywords like torrent.
✅ Advanced but powerful—e.g., block all URLs containing /chat, even if the domain is allowed.

---
topic: "replace fortimanager with fortiguardq"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# replace fortimanager with fortiguardq

How to Use FortiManager Instead of FortiGuard
This is ideal for large enterprises or air-gapped environments, where you want on-prem category rating:
✅ Step-by-step (CLI):
<!-- img-text:1 -->
```
config system fortiguard
    set fortiguard-anycast disable
    set protocol udp
    set port 8888
    set fortiguard-server-override enable
    set fortimanager <FMG-IP>
end
```
<!-- /img-text:1 -->
This will:
Bypass FortiGuard Cloud
Send all web category lookup requests to your FortiManager (FMG)
FMG must have Web Filtering enabled and synced with Fortinet
⚙️ PART 2: Web Filter Cache — A Hidden Gem
When enabled, FortiGate remembers previously-rated URLs for faster access.
From your screenshot:
Web Filter Cache TTL = 60 minutes (default)
✅ GUI Path:
System > FortiGuard → Enable Web Filter cache
✅ CLI Equivalent:
<!-- img-text:2 -->
How It Works

| Situation | Behavior |
|---|---|
| User visits `example.com` | FortiGate sends lookup to FortiGuard/FM |
| Gets category: `Business` | Result cached for 60 mins |
| Another user visits same site | Served from cache — **no lookup** needed |
<!-- /img-text:2 -->
<!-- img-text:3 -->
```
config system fortiguard
    set webfilter-cache enable
    set webfilter-cache-ttl 60
```
(The image ends here; no `end` line is visible.)
<!-- /img-text:3 -->

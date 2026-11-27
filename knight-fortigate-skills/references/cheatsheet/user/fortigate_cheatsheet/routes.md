---
topic: "routes"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# routes

How to see routes
```
get router info routing-table static
```
how to config router on the firewall using cli
```
config router static
edit 1
    set dst 0.0.0.0/0
    set gateway 203.0.113.1
    set device "wan1"
next
end
```

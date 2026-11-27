---
topic: "ntp"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# ntp

```
config system ntp
    set ntpsync enable
    set type custom
    config ntpserver
        edit 1
            set server 172.16.71.99
        next
    end
end
```

---
topic: "share object in security fabric"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# share object in security fabric

<!-- img-text:1 -->
| Setting | Effect |
|---|---|
| `local` (what you have now) | The object lives only on the FortiGate where it was created. No automatic propagation downstream. |
| `default` (or `global`) | The object is marked Fabric-sharable, so it’s distributed to downstream FortiGates during the next synchronization. |
<!-- /img-text:1 -->
In a Security Fabric, objects that you create on the root (upstream) FortiGate are pushed downstream only if the Fabric is allowed to unify (share) objects of that type.
That control knob is the fabric-object-unification setting inside config system csf (Central Security Fabric).
Because your root device is currently set to fabric-object-unification local, the new address object stays local and never reaches “ISFW”. When you change it to default, the next sync advertises the object to every downstream FortiGate that is authorized to receive unified objects.
# on Local‑FortiGate (root)
```
config system csf
    set fabric-object-unification default
end
```

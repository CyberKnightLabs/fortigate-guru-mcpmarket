---
topic: how to write version-difference notes
---

One file per version, e.g. `7.4.md`, `7.6.md`, built from the release notes ("What's new", "Changes in CLI/default behavior", "Upgrade information", "Known issues", "Product integration/support").

Template:

```
---
topic: FortiOS 7.6 changes
fortios: [7.6]
models: [all]
source: FortiOS 7.6.x Release Notes
verified: no
---
## New features
## Removed or deprecated features (by model if limited)
## Changed defaults / CLI syntax changes
## Known issues that affect config or troubleshooting
## Upgrade path and caveats
```

Rule: when the device version is newer or older than the file, say so and treat claims as `[UNVERIFIED]`.

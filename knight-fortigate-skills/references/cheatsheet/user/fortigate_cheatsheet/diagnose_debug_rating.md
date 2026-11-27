---
topic: "diagnose debug rating"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# diagnose debug rating

<!-- img-text:1 -->
| Aspect | Explanation |
|---|---|
| What it does | Immediately queries the FortiGuard Distribution Network (FDN) and prints a snapshot of everything the FortiGate currently knows about its FortiGuard services and which FDN nodes it can reach. |
| Why you use it | • Quick-check licence status (Web-filter, AntiSpam, VOS, etc.)<br>• Confirm that the firewall can resolve and reach FortiGuard servers.<br>• See which server was chosen, the protocol/port being used, latency (RTT), loss counters, and flags that tell you what kind of exchange has happened (ratings, contract look-up, etc.).<br>• Troubleshoot update problems, rating failures, or Geo-/Anycast selection issues. |
| Typical output highlights | `Service : Web-filter Status : Enable License : Contract` Shows whether the feature is enabled and licensed.<br>`Num. of servers : 3` How many FDN nodes are in the live list.<br>`Protocol : https Port : 443` What transport is in use (you will see UDP/8888 if legacy). |
<!-- /img-text:1 -->
```
diagnose debug rating (FortiOS)
```

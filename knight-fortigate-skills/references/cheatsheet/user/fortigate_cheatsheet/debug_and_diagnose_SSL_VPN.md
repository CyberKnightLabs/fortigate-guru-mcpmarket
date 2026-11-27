---
topic: "debug and diagnose SSL VPN"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# debug and diagnose SSL VPN

<!-- img-text:1 -->
```
# diagnose debug enable
# diagnose vpn ssl <…>
    list
    info
    statistics
    debug-filter
    tunnel-test

# diagnose debug application sslvpn -1
# diagnose debug application fnbamd -1
# diagnose debug console timestamp enable
# diagnose debug enable
```
Arrow labels for the `diagnose vpn ssl` options:
- list → Show current connections
- info → General SSL VPN information
- statistics → Show statistics about memory usage on FortiGate, maximum and current connections
- debug-filter → Debug message filter for SSL VPN
- tunnel-test → Enable/disable SSL VPN old tunnel mode IP allocation method

Bracket label for the last four commands: "Display debug messages for SSL VPN and user authentication; -1 debug level produces detailed results"
<!-- /img-text:1 -->

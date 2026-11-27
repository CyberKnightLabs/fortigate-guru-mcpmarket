---
topic: "when source and destination are on the same interface"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# when source and destination are on the same interface

To ensure that firewall policies are applied to traffic entering and exiting the same interface, you can disable the allow-traffic-redirect setting. This forces FortiGate to evaluate firewall policies for such traffic.
Here’s how to do it via the CLI:
```
config system global
    set allow-traffic-redirect disable
end
```
After applying this setting, your DMZ-to-DMZ deny policy should be evaluated correctly, and traffic from 10.90.10.61 to the internet should be blocked as intended.
🧪 Testing the Configuration
To verify that the policy is now being applied, you can use the following debug commands:
```
diagnose debug flow filter addr 10.90.10.61
diagnose debug flow show console enable
diagnose debug flow trace start 50
diagnose debug enable
```

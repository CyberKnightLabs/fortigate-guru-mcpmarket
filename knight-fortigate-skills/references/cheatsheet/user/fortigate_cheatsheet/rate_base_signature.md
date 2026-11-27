---
topic: "rate-base signature"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# rate-base signature

🔧 Rate-Based Settings Explained
This is used to detect and block flood-style attacks (e.g., SYN floods, port scans) by setting thresholds for how often a specific signature or traffic pattern is triggered.
✅ Mode: Default / Specify
Default: Uses the FortiGuard-recommended default threshold values (set per signature).
Specify: Allows you to manually override and configure custom thresholds.
You have selected "Specify", which means you're customizing the rate limit logic.
✅ Threshold (0 in this case)
This is the maximum number of times a specific signature can match within the defined duration.
0 means no threshold, so the signature is triggered immediately on every match—no rate limiting.
Typical values:
100 → Alert if the signature is triggered 100 times in 60 seconds.
✅ Duration (seconds)
This is the time window during which the threshold is counted.
In your case, 60 seconds.
So if threshold = 100 and duration = 60, FortiGate blocks/logs if the same attack signature is matched 100 times in a minute.
✅ Track By: Any / Source IP / Destination IP
This controls how FortiGate tracks the rate of events:
Any: Total matches, regardless of source/destination IPs.
Source IP: Counts matches per source IP. Useful to track abusive clients.
Destination IP: Counts matches per target IP. Useful for detecting DoS attempts on a specific server.
🚨 Example Use Case:
Let’s say you configure:
Threshold = 50
Duration = 60 seconds
Track By = Source IP
Then:
If any one source IP triggers the IPS signature more than 50 times in 60 seconds, FortiGate will take the configured action (block/log).

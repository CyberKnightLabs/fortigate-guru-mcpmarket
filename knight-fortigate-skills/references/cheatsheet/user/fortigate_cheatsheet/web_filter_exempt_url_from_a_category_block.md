---
topic: "web filter - exempt url from a category block"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# web filter - exempt url from a category block

How to exempt a web site from a category
The web filter profile is blocking the “Social Networking” category, which includes Twitter.
The administrator already added twitter.com as a wildcard allow under Static URL Filter.
However, because category-based filtering takes precedence, the allow action on twitter.com must be changed from "Allow" to "Exempt" to override the category block.
The "Exempt" action bypasses FortiGuard category filtering for that URL — exactly what’s needed to make an exception for Twitter.
<!-- img-text:1 -->
GUI screenshot (FortiGate-60E):
Security Profiles > Web Filter > Edit Web Filter Profile
- Feature set: Flow-based (selected) / Proxy-based
- FortiGuard Category Based Filter: enabled
- Pre-configured filters: Custom (selected) / G / PG-13 / R
- Category list (Name / Action): Education - Allow; Health and Wellness - Allow; Job Search - Allow; Medicine - Allow; News and Media - Allow; **Social Networking - Block** (circled by hand); Political Organizations - Allow; Reference - Allow; Global Religion - Allow; Shopping - Allow
<!-- /img-text:1 -->
<!-- img-text:2 -->
GUI screenshot (FortiGate-60E):
Security Profiles > Web Filter > Edit Web Filter Profile (lower part)
- Allow users to override blocked categories: disabled
- Search Engines: Enforce 'Safe Search' on Google, Yahoo!, Bing, Yandex: disabled
- Static URL Filter: Block invalid URLs: disabled; URL Filter: enabled
- URL Filter entry: URL `x.com`, Type Wildcard, Action **Exempt**, Status Enable (Action and Status circled by hand)
- Block malicious URLs discovered by FortiSandbox: disabled
- Content Filter: disabled
<!-- /img-text:2 -->
<!-- img-text:3 -->
GUI screenshot (FortiGate-60E), URL 10.90.10.11/log/security-log?tab=logs&type=webfilter:
Log & Report > Security Events > Logs, log type selector "Web Filter" (circled), source "Memory"
- Columns: Date/Time, User, Source, Action, URL, Category, Initiator, Sent / Received
- Source 10.92.10.10, 2025/05/09 18:00:09 - 18:00:52: many rows "Blocked" for https://abs.twimg.com/, https://abs-0.twimg.com/, https://pbs.twimg.com/ (Category: Social Networking, 1.9 kB / 0 B), one "Blocked" for https://video.twimg.com/ (Streaming Media and Download)
- Highlighted row: 2025/05/09 18:00:50, 10.92.10.10, **Passthrough**, https://x.com/, no category, 2.38 kB / 3.24 kB
<!-- /img-text:3 -->

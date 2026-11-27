---
topic: "proxy http(s) traffic issue"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# proxy http(s) traffic issue

Issue Summary
During testing on a FortiGate 60E running FortiOS 7.0.17, all HTTP/HTTPS traffic was unexpectedly being blocked, displaying a browser message:
"Access Denied – The page you requested has been blocked by a firewall policy restriction."
Despite a correctly configured firewall policy set to "accept", traffic was not reaching its destination. The logs indicated session close events, and traffic was marked as "unscanned" with no security profile verdict.
Upon investigation, it was found that:
The firewall policy inspection mode was set to proxy-based.
The option "Proxy HTTP(S) traffic" was enabled, which silently redirected web traffic to FortiGate’s transparent web proxy engine.
The Proxy Policy section (visible only when "Proxy" is enabled in Feature Visibility) contained only the default Implicit Deny (any-any) rule with logging disabled, leading to silent drops for all proxied traffic.
✅ Resolution
Two corrective options were identified:
Option 1: Disable Proxy Redirection
In the affected firewall policy, disable the "Proxy HTTP(S) traffic" toggle.
This prevents web traffic from being redirected to the proxy engine and allows it to flow directly through the standard NGFW processing path.
Option 2: Configure Proxy Policy to Permit Traffic
Navigate to Policy & Objects → Proxy Policy.
Enable Proxy in Feature Visibility (if not already done).
Create an explicit Allow rule in the Proxy Policy section:
Source: all
Destination: all
Schedule: always
Service: HTTP, HTTPS
Action: Allow
Logging: Enabled
Move this rule above the Implicit Deny to ensure it takes effect.
📌 Recommendation
Unless web proxy features (such as explicit proxy, web caching, or proxy authentication) are specifically required, it is best practice to:
Use flow-based inspection for standard web filtering and SSL inspection scenarios.
Leave "Proxy HTTP(S) traffic" disabled to avoid unintended traffic redirection.

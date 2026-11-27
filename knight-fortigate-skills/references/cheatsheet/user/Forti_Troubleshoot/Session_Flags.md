---
topic: "Session Flags"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Session Flags

Session Flags and Protocol States (How to Read Them Properly)
This explanation maps exactly to what you see in
diagnose sys session list on FortiOS 7.6.
1) Session Flags — What They Actually Mean
When you look at a session, you may see one or more flags. These flags describe how the session is being handled internally.
log
The session is being logged (forward traffic, end, or both depending on policy).
local
The session is to or from the FortiGate itself (management traffic such as ping, HTTPS to the firewall, routing protocols, etc.).
If you see this flag, the traffic is not just transit traffic.
ndr
The session is being inspected by IPS signature detection (pattern-based).
nds
The session is being inspected by IPS anomaly detection (behavior-based).
npu
The session can be offloaded to the NPU (hardware acceleration).
This usually indicates good performance.
npd
The session cannot be offloaded to the NPU.
Common reasons:
• Proxy-based inspection
• SSL deep inspection
• Certain UTM features
• Unsupported protocol
wccp
The session is being redirected for web caching (rare in modern deployments).
redir
The session is being processed by an application-layer proxy.
This is normal for:
• Proxy inspection mode
• Explicit proxy
• Authentication portals
• Some SSL inspection scenarios
auth
The session requires (or required) authentication.
authed
Authentication was successful and the session is now permitted.
may_dirty
The session is allowed by a firewall policy, but must be re-evaluated if something changes.
This flag often appears before the session becomes fully established.
dirty
The session must be re-evaluated.
This typically happens after:
• Policy change
• UTM change
• Route change
• Helper change
When you see dirty, clearing the session is often the fastest way to force re-evaluation.
2) ICMP and UDP Session States (proto_state)
ICMP
ICMP has no state tracking.
Important rule:
proto_state is always 00 for ICMP
This is normal and not an error.
UDP (Even Though UDP Is Stateless)
FortiGate still tracks two UDP proto_state values.
proto_state = 00
UDP traffic seen one way only
Typical causes:
• No response from destination
• Return traffic blocked
• Asymmetric routing
proto_state = 01
UDP traffic seen both directions
This is what you want for healthy UDP flows.
If UDP stays at 00, always suspect:
• Missing reverse policy (transparent VDOMs!)
• Routing or asymmetric path
• NAT issues
3) TCP Session States (proto_state = XY)
TCP proto_state always has two digits.
• First digit = server-side state
• Second digit = client-side state
Example:
proto_state = 11
Server side = ESTABLISHED
Client side = ESTABLISHED
This means a fully established TCP session.
4) TCP State Values (Digits Meaning)
These numbers appear inside proto_state.
0 — NONE
No TCP state yet (very early or abnormal).
1 — ESTABLISHED
Normal data transfer is happening.
2 — SYN_SENT
SYN sent, waiting for SYN/ACK.
3 — SYN and SYN/ACK
Handshake is in progress.
4 — FIN_WAIT
Session is closing (FIN sent).
5 — TIME_WAIT
Waiting to ensure all packets are handled.
6 — CLOSE
Session is closed.
7 — CLOSE_WAIT
Waiting for application to close.
8 — LAST_ACK
Final ACK before session termination.
9 — LISTEN
Listening state (rarely seen in transit traffic).
5) Practical Troubleshooting Examples
If you see:
proto_state = 21
• Server side = SYN_SENT
• Client side = ESTABLISHED
This usually means:
• Client completed handshake
• Server response is missing or blocked
Very common in:
• Transparent VDOMs
• Missing reverse policy
• Asymmetric routing
If you see:
UDP proto_state = 00
Traffic only flows one way.
Check reverse policy first.
If you see:
npd + redir
This is normal for:
• Proxy inspection
• SSL deep inspection
It does not mean something is broken.
6) When Session Flags Matter Most
Session flags are critical when:
• Traffic ignores new policy changes
• UTM is not triggering
• Performance is poor (npu vs npd)
• UDP apps fail intermittently
• Transparent VDOM traffic behaves oddly

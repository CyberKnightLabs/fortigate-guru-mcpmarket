---
topic: "Dirty Session"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Dirty Session

🔥 “Dirty” Sessions —
What does “dirty” really mean?
A session becomes dirty when FortiGate detects that something critical changed after the session was already created.
Typical triggers:
• Routing change
• Firewall policy change
• Interface state change (up/down, IP change)
• SD-WAN decision change (if used)
👉 The session is not immediately dropped.
👉 Instead, FortiGate marks it as dirty and waits for the next packet to re-evaluate it.
🧠 Important Concept
FortiGate is stateful, so it tries to preserve sessions if possible.
“Dirty” is FortiGate saying:
“This session might no longer be valid — I must re-check it before forwarding more traffic.”
🧪 What Your Screenshots Are Showing (Timeline)
1️⃣ Before the route change (may_dirty)
You see:
• may_dirty
• Gateway is present (for example: gwy=100.64.1.1 / 10.0.1.101)
• Session is still valid and flowing
Meaning:
• FortiGate knows this session could become dirty
• No routing info has been flushed yet
• Traffic continues normally
Think of may_dirty as:
🟡 “Warning: if something changes, I will re-check this session”
2️⃣ After the route change (dirty)
You see:
• dirty flag appears
• Gateway becomes 0.0.0.0
• Routing info is flushed
• Session still exists in the table
This is the critical moment.
What FortiGate did internally:
• Removed old routing decision
• Marked session as dirty
• Waiting for the next packet to decide what to do
🧠 Why gateway becomes 0.0.0.0
Because FortiGate deliberately forgets the old path so it cannot accidentally forward traffic using stale routing data.
3️⃣ Re-evaluation happens (dirty flag removed)
```
Next packet arrives → FortiGate sends it to the CPU (even if it was NPU-offloaded).
```
FortiGate performs:
• Route lookup
• Firewall policy lookup
• Interface selection
If result is accept:
• Session is updated with:
• New outgoing interface
• New gateway
• dirty flag is removed
• Session may be offloaded again to NPU
If result is deny:
• Session is flagged as block
• Packet is dropped
• Session stays in table until TTL expires (default ~30 seconds)
• Further packets are dropped silently
⚠️ Very Important Subtlety (Often Missed)
• FortiGate does not immediately delete dirty sessions
• It gives them a chance to be revalidated
• This avoids unnecessary traffic drops during routing changes
That’s why sometimes traffic:
• “keeps working for a few seconds”
• then suddenly stops
• or behaves inconsistently
It’s not random — it’s dirty-session logic
🧾 Dirty Sessions — Copy-Friendly Cheat Sheet (FortiOS 7.6)
🟢 Normal Session
• Clean routing info
• Clean policy match
• Stable forwarding
🟡 may_dirty
⚠️ “This session might need re-evaluation later”
Triggered by:
• Potential route impact
• Policy dependencies
Traffic:
• Continues normally
🔴 dirty
🚨 “Routing / policy info is invalid — must re-check”
What FortiGate does:
• Flushes gateway info
• Sends next packet to CPU
• Re-evaluates routing and policy
🔄 Re-evaluation result: ACCEPT
✅ Session survives
• New gateway selected
• New interface selected
• dirty flag removed
• Possible NPU offload again
⛔ Re-evaluation result: DENY
❌ Session is blocked
• Packet dropped
• Session stays until TTL expires
• Further packets dropped
Default TTL:
🕒 ~30 seconds (configurable)

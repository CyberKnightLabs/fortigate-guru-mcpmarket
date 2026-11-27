---
topic: "What is a Zoo Virus"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# What is a Zoo Virus

🦠 What is a Zoo Virus? (Clear, precise, Fortinet-context)
A zoo virus is a malware sample that exists in research collections (“virus zoos”) but is not actively spreading in the wild.
Think of it as a museum specimen, not a current outbreak.
🧬 Zoo Virus — Simple Definition
Zoo viruses are known malware samples kept for research, testing, and detection validation, not because they are currently active threats.
They are stored in:
Security vendor labs (e.g., FortiGuard Labs)
Academic malware repositories
Internal SOC research environments
🔍 Key Characteristics
<!-- img-text:1 -->
| Attribute | Zoo Virus |
|---|---|
| Actively spreading | ❌ No |
| Seen in real attacks today | ❌ Rare / No |
| Used for testing AV engines | ✅ Yes |
| Used for ML training | ✅ Yes |
| Often very old malware | ✅ Yes |
| Included in Extended DB | ❌ No |
| Included in Extreme DB | ✅ Yes |
<!-- /img-text:1 -->
🛡️ Why Do Vendors Keep Zoo Viruses?
Security vendors (Fortinet included) keep zoo viruses to:
🧪 Test detection engines
🤖 Train machine-learning models
🔁 Validate regression (old malware should still be detected)
📚 Study malware evolution
🎓 Certification & lab testing
🧠 Fortinet Context (Important)
Extended Database
Focuses on:
Active malware
Recently active threats
Real-world risk
Extreme Database
Includes:
Extended DB plus
Zoo viruses (large historical collections)
This is why:
Extreme DB requires more memory and CPU
Extreme DB is limited to high-end FortiGate models
🚨 Why Zoo Viruses Are NOT Enabled by Default
They increase scanning overhead
They increase false positives risk
They do not add real-world security value for most environments
They are irrelevant for branch / enterprise traffic
🧪 Example (Practical)
You download a 15-year-old malware sample from a research site
It is not circulating anywhere
Extended DB → ❌ Not detected
Extreme DB → ✅ Detected
This is expected behavior, not a gap.
🎯 Exam-Ready One-Liner (NSE style)
Zoo viruses are malware samples preserved for research and testing that are no longer active in the wild and are detected only by the Extreme antivirus database.

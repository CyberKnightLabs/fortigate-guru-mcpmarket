---
topic: "FortiGate Health Check"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate Health Check

FortiGate Health Check – Quick & Fun Cheat Sheet 🚀
🧠 System Basics
📌 get system status
👉 Firmware, FortiGuard versions, uptime — overall health snapshot
📌 get system performance status
👉 CPU %, RAM %, sessions, viruses blocked — performance at a glance
⚙️ Live Troubleshooting
🩺 diagnose sys top
👉 Real-time processes, CPU hogs, memory eaters
🔍 Use when things feel slow or stuck
💥 diagnose debug crashlog read
👉 Shows crashing daemons
⚠️ Intrusive – handle with care!
📦 execute tac report
👉 Full diagnostic bundle
🚨 Only when TAC asks or during deep troubleshooting
🛠 Hardware & Resource Checks
🧯 diagnose hardware sys conserve
👉 Helps diagnose conserve mode
😱 When RAM gets too low and features start shutting down
💾 get hardware memory
👉 Detailed memory statistics
🧠 Useful for memory leaks / UTM spikes
📀 diagnose hardware deviceinfo disk
👉 Disk health, logging storage
🛑 Great for debugging disk errors and log issues
📊 System Capacity
📚 print tablesize
👉 Shows MAX limits (addresses, policies, routes…)
✨ In 7.6 — NOW also shows current object usage!
🧮 Perfect when FortiGate screams “Limit Reached!”

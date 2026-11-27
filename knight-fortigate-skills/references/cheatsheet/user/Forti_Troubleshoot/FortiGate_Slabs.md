---
topic: "🧱 FortiGate Slabs"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# 🧱 FortiGate Slabs

🧱 FortiGate Slabs
🧠 What Is a Slab?
A slab is a kernel memory structure that stores objects of the same type and fixed size.
Slabs are part of the Linux kernel slab allocator, which FortiOS uses to manage memory efficiently.
📌 Key idea:
Slabs reduce memory fragmentation
Slabs speed up allocation/deallocation
Slabs are kernel-level, not per VDOM
⚙️ Who Uses Slabs?
✔ Kernel only
❌ Not directly controlled by administrators
❌ Not configurable per VDOM
User-space processes (IPS, WAD, proxy, etc.) consume objects that are backed by slabs.
<!-- img-text:1 -->
| Slab Name | Purpose |
|---|---|
| `tcp_session` | TCP session tracking |
| `ip_session` | Non-TCP (UDP/ICMP) sessions |
| `fs_cache` | File system cache |
| `buffer_head` | Disk/flash read-write buffers |
| `inode_cache` | File & directory metadata |
| `dentry_cache` | Directory entry cache |
| `arp_cache` | ARP table entries |
<!-- /img-text:1 -->
📊 Common Slab Examples
📌 These slabs directly explain session limits, logging pressure, and filesystem performance.
🔍 Key Diagnostic Command
```
diagnose hardware sysinfo slab
```

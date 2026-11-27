---
topic: "IPsec Hardware Offloading"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IPsec Hardware Offloading

⚙️ IPsec Hardware Offloading – Cheat Sheet
🔹 What Is Hardware Offloading?
FortiGate uses hardware accelerators (NPU / CP / SOC) to offload:
🔐 IPsec encryption
🔓 IPsec decryption
Goal: higher throughput + lower CPU usage
🔹 Default Behavior
✅ Enabled by default
✅ Active on all physical FortiGate models
❌ Not supported on FortiGate-VM
Only works for supported crypto algorithms
🔹 What Affects Offloading?
🔧 FortiGate model
🧠 Processor type (NP6, NP7, CP9, SoC, etc.)
🔐 Selected encryption / authentication algorithms
📦 Tunnel mode (interface-based IPsec)
➡️ If the algorithm is not supported in hardware, FortiGate automatically falls back to CPU
🔹 How to Disable Hardware Offloading (Per Tunnel)
Use this only for troubleshooting or specific design needs:
```
config vpn ipsec phase1-interface
    edit <tunnel_name>
        set npu-offload disable
    next
end
```
Re-enable later with:
```
set npu-offload enable
```
🔹 When Should You Disable It? ⚠️
Disable temporarily when:
🧪 Debugging IPsec issues (IKE / ESP)
🔍 Verifying packet behavior in software path
🧩 Suspected hardware offload bugs or ASIC limitations
📊 Comparing performance or counters
🚫 Not recommended for production long-term
🔹 How to Verify Offloading Status
From tunnel diagnostics:
✅ Offloaded:
```
npu_flag != 0
NPU acceleration: encryption/decryption
```
❌ Not offloaded:
```
npu_flag=00
```
No NPU IDs shown

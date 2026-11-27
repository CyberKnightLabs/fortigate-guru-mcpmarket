---
topic: "IPS signature cant get downloaded"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IPS signature cant get downloaded

Fortinet wording (paraphrased, consistent across versions):
“IPS signature updates are downloaded automatically from FortiGuard and cannot be manually installed.”
This is why IPS is managed under:
System → FortiGuard → Updates
```
diagnose autoupdate status
```
and not under manual service downloads.
FortiGuard Portal Design
You are looking at:
FortiGuard Portal → Downloads → Service Updates
This page only exposes services that support offline or manual distribution.
From your screenshot, available files are:
<!-- img-text:1 -->
GUI screenshot (FortiGuard portal, Service Updates list):

| TYPE | FILE | CREATION DATE |
|---|---|---|
| Virus Definition | OS8.0.0_93.06358.ETDB.High (MD5) | 2025-12-22 |
| Mobile Malware | OS8.0.0_93.06358.MMDB (MD5) | 2025-12-22 |
| Internet Service Definition | fos80_00007.04373 (MD5) | 2025-11-13 |
| Data Loss Prevention | OS8.0.0_1.00055.DLDB (MD5) | 2025-09-23 |
| AI Malware Detection | OS8.0.0_4.03494.AVAI (MD5) | 2025-12-22 |
<!-- /img-text:1 -->
🔴 IPS is missing by design, not by accident.
If IPS signatures were file-based:
They would appear here
Just like AV, DLP, ISDB
Their absence is itself proof.
✅— Fortinet CLI & Architecture
🔹 IPS updates are tied to the IPS engine
You can verify IPS updates only via:
```
diagnose autoupdate status
```
You will see entries like:
```
IPS signatures
IPS engine
Last update
```
There is no command such as:
```
execute restore ips
execute import ips
download ips.dat
```
Because no IPS file exists to import.

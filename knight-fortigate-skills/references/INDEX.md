# Reference index

All books are split by their PDF bookmarks into `references/<book>/<version>/<NN_chapter>/.../<NN_topic>.md`
(long sections split into `_partN`, max 12 pages). Each file has front matter (topic breadcrumb, fortios, models, source page)
and `<!-- pN -->` page markers. Each book has `BOOK.md` (title, models, source PDF) and `index.sqlite` (FTS5).
Search: `python3 scripts/search_docs.py "<terms>" [--book x,y] [--all]`. Rebuild: `scripts/books.tsv` + `ingest_guide.py`; CLI with `ingest_cli_reference.py`.

| Book | Version | Applies to | Files | Title |
|---|---|---|---|---|
| admin-guide | 7.6.8 | all | 1306 | FortiOS Administration Guide |
| admin-guide | 8.0.2 | all | 1451 | FortiOS Administration Guide |
| amp-architecture | 7.6.0 | all | 10 | AMP Architecture Guide |
| best-practices | 7.6.0 | all | 65 | Best Practices |
| best-practices | 8.0.0 | all | 101 | Best Practices |
| carrier | 8.0.2 | FortiOS Carrier only | 177 | FortiOS Carrier 8.0.2 |
| cellular-modem | n_a | models with built-in modem (3G4G/5G/LTE) | 89 | Cellular Modem Operator's Manual |
| cellular-modem-upgrade | n_a | models with built-in modem (3G4G/5G/LTE) | 17 | Cellular Modem Firmware Upgrade Guide |
| cheatsheet | user | all | 260 | Author cheat sheets (redacted) |
| cli | 7.6.8 | all (values may differ between models) | 949 | CLI Reference + command index |
| cli | 8.0.2 | all (values may differ between models) | 903 | CLI Reference + command index |
| client-web-security | 7.6 | all | 24 | Client Web Security |
| feature-platform-matrix | 7.6.1 | per model | 2 | FortiOS 7.6.1 Feature/Platform Matrix |
| feature-platform-matrix | 7.6.4 | per model | 2 | FortiOS 7.6.4 Feature/Platform Matrix |
| firmware-upgrade | 7.0.0 | all | 22 | FortiGate Firmware Upgrade Guide |
| fortigate-6000f | 7.6.6 | FG-6000F only | 185 | FortiOS 7.6.6 FortiGate 6000F Administration Guide |
| fortigate-7000f | 7.6.6 | FG-7000F chassis only | 190 | FortiOS 7.6.6 FortiGate 7000F Administration Guide |
| fortigate-7000f | 8.0.0 | FG-7000F chassis only | 186 | FortiOS 8.0.0 FortiGate 7000F Administration Guide |
| fortigate-7000f | 8.0.2 | FG-7000F chassis only | 189 | FortiOS 8.0.2 FortiGate 7000F Administration Guide |
| hardware-acceleration | 7.6.8 | all (NP/SoC/CP dependent) | 382 | Hardware Acceleration FortiOS 7.6.8 |
| hardware-acceleration | 8.0.2 | all (NP/SoC/CP dependent) | 380 | Hardware Acceleration FortiOS 8.0.2 |
| hyperscale | 7.6.6 | hyperscale-licensed models only | 186 | Hyperscale Firewall Guide FortiOS 7.6.6 |
| hyperscale | 7.6.8 | hyperscale-licensed models only | 192 | Hyperscale Firewall Guide FortiOS 7.6.8 |
| hyperscale | 8.0.0 | hyperscale-licensed models only | 185 | Hyperscale Firewall Guide FortiOS 8.0.0 |
| hyperscale | 8.0.2 | hyperscale-licensed models only | 196 | Hyperscale Firewall Guide FortiOS 8.0.2 |
| ips-architecture | 7.6 | all | 30 | IPS Architecture Guide |
| log-reference | 7.6.8 | all | 1533 | FortiOS Log Reference |
| log-reference | 8.0.2 | all | 1563 | FortiOS Log Reference |
| new-features | 7.6.0 | all | 435 | FortiOS New Features Guide |
| new-features | 8.0.0 | all | 306 | New Features Guide |
| ngfw-atp-concept | 7.6 | all | 47 | NGFW ATP Concept Guide |
| parallel-path-processing | 7.6.0 | all | 30 | FortiOS Parallel Path Processing |
| ports | 7.6.0 | all | 4 | FortiOS Ports |
| ports | 8.0.0 | all | 3 | Ports |
| release-notes | 7.6.0 | all | 120 | FortiOS Release Notes |
| release-notes | 7.6.1 | all | 127 | FortiOS Release Notes |
| release-notes | 7.6.2 | all | 73 | FortiOS Release Notes |
| release-notes | 7.6.3 | all | 126 | FortiOS Release Notes |
| release-notes | 7.6.4 | all | 114 | FortiOS Release Notes |
| release-notes | 7.6.5 | all | 116 | FortiOS Release Notes |
| release-notes | 7.6.6 | all | 79 | FortiOS Release Notes |
| release-notes | 7.6.7 | all | 120 | FortiOS Release Notes |
| release-notes | 7.6.8 | all | 111 | FortiOS Release Notes |
| release-notes | 8.0.2 | all | 50 | FortiOS Release Notes |
| sdwan-concept | 7.6 | all | 51 | SD-WAN / SD-Branch Concept Guide |
| sdwan-enterprise-architecture | 7.6 | all | 144 | Architecture for Enterprise |
| sdwan-mssp-architecture | 8.0 | all | 33 | Architecture for MSSPs |
| sdwan-mssp-deploy | 7.6 | all | 59 | Secure SD-WAN Deploying Secure SD-WAN and SD-Branch for MSSPs |
| sdwan-mssp-deploy | 8.0 | all | 39 | Deploying Secure SD-WAN and SD-Branch for MSSPs |
| sdwan-new-features | 7.6 | all | 103 | SD-WAN with FortiOS, FortiManager, and FortiAnalyzer New Features Guide |
| sdwan-new-features | 8.0 | all | 77 | SD-WAN with FortiOS, FortiManager, and FortiAnalyzer New Features Guide |
| sdwan-service-bundle | 7.6 | all | 44 | SD-WAN Service Bundle Example Guide |
| sslvpn-to-ipsec-migration | 7.6.0 | all | 35 | SSL VPN to IPsec VPN Migration |
| study-guide-enterprise-firewall | 7.6 | all | 70 | Enterprise Firewall 7.6 Administrator Study Guide |
| study-guide-fortios-admin | 8.0 | all | 105 | FortiOS 8.0 Administrator Study Guide |
| troubleshooting-cheatsheet | 7.6 | all | 1 | FortiOS Troubleshooting Cheat Sheet |
| troubleshooting-cheatsheet | 8.0 | all | 1 | FortiOS Troubleshooting Cheat Sheet |
| vmware-esxi | 7.2 | FortiGate-VM on VMware ESXi only | 66 | FortiOS VMware ESXi Administration Guide |
| vmware-esxi | 8.0 | FortiGate-VM on VMware ESXi only | 84 | FortiOS VMware ESXi Administration Guide |
| ztna | 7.6 | all | 7 | ZTNA Reference Guide |
| ztna | 8.0 | all | 46 | ZTNA Reference Guide |
| ztna-web-apps | 7.6 | all | 24 | ZTNA for Web Applications Deployment Guide |

Read first for any model question: `release-notes/<version>/02_Introduction_and_supported_models/01_Supported_models.md`,
`release-notes/<version>/03_Special_notices/` and `feature-platform-matrix/7.6.4/by-model.md`.
FG-60E is not in the Supported models list of any 7.6.x (7.6.0-7.6.8) or 8.0.2 Release Notes (it does appear in the 7.6.1 and 7.6.4 feature matrices): verify its real version on the device.
Always search with `--version <major.minor>` of the device. Model-specific books (7000F, 6000F, Hyperscale, Carrier, cellular modem, VMware ESXi) are skipped by default.
Release Notes in the skill: 7.6.0-7.6.8 (every patch) and 8.0.2. Missing: 7.0, 7.2, 7.4 -> version_support.py reports them as not verified.
Study guides (official training, slides + notes, 6 pages per file) are included in every --version search for concept knowledge.

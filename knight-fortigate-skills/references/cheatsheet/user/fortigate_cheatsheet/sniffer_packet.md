---
topic: "sniffer packet"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# sniffer packet

Mastering diagnose sniffer packet on FortiGate
(hands-on guide & cheatsheet)
1. What the command does
```
diagnose sniffer packet is the FortiGate CLI wrapper around tcpdump.
It lets you watch or capture packets as they enter/leave (or traverse) an interface, without needing an external span port or mirror.
```
2. Basic syntax
<!-- img-text:1 -->
| Arg. | Meaning & common values |
|---|---|
| interface | `port1` `wan1` `any` `internal` ... (`any` = all interfaces) |
| filter | BPF (Berkeley Packet Filter) string, *in single quotes*. Same grammar as tcpdump. Examples: `'host 10.10.10.5'`, `'tcp port 443'`, `''` *(empty → no filter)* |
| verbosity | 1 = headers only (default); 2 = headers + most-used options; 3 = full decode (L2-L4); 4 = verbose + raw hex dump; 5 = level 4 + payload hex/ASCII |
| count | Stop after n packets (`0` = infinite) |
| time-sec | Stop after n seconds (`0` = no timeout) |
| level | 0 = no kernel buffer (fastest); 1 = copy interface, after splice; 2 = post-routing capture; 3 = include IPS/AV-reinserted packets; 4 = almost everything (slow) |
<!-- /img-text:1 -->
```
diagnose sniffer packet <interface | any> '<filter>' <verbosity> <count> <time‑sec> <level>
```
<!-- img-text:2 -->
| Goal | Command |
|---|---|
| Watch all DNS traffic on **port2** | `diag sniffer packet port2 'udp port 53' 3` |
| See if a PC can reach 8.8.8.8 | `diag sniffer packet any 'host 8.8.8.8' 3 10` |
| Capture only SYN packets (troubleshoot TCP handshake) | `diag sniffer packet any 'tcp[tcpflags] & tcp-syn != 0' 3` |
| Write to file (raw pcap) | `diag sniffer packet port1 none 0 0 0 /tmp/cap.pcap` |
| Stop automatically after 15 s | `diag sniffer packet any '' 2 0 15` |
<!-- /img-text:2 -->
How to save them as pcap?
1  CLI capture → .pcap file
# capture on port2, no filter, level‑3 decoding, unlimited packets,
# run until you press Ctrl‑C, and save to a file
```
diagnose sniffer packet port2 '' 3 0 0 0 /tmp/port2.pcap
```
scp admin@<FGT_IP>:/tmp/port2.pcap .
GUI:
Go to Network > Diagnostics and select the Packet Capture tab.

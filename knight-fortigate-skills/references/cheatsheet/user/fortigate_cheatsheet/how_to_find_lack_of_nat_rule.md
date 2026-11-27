---
topic: "how to find lack of nat rule"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# how to find lack of nat rule

```
diagnose debug reset
diagnose debug disable
diagnose debug flow filter clear
diagnose debug flow filter addr <VIP‑public‑IP>
diagnose debug flow filter proto 1           # 1 = ICMP
diagnose debug flow show console enable
diagnose debug flow show function-name enable
diagnose debug flow timestamp enable
diagnose debug flow trace start 10
diagnose debug enable
FortiGate-60E # id=65308 trace_id=16 func=print_pkt_detail line=5886 msg="vd-root:0 received a packet(proto=1, 10.91.10.30:1->10.91.10.20:2048) tun_id=0.0.0.0 from wan1. type=8, code=0, id=1, seq=517."
```
id=65308 trace_id=16 func=init_ip_session_common line=6070 msg="allocate a new session-0000fae9"
id=65308 trace_id=16 func=vf_ip_route_input_common line=2613 msg="find a route: flag=80000000 gw-10.91.10.20 via root"
id=65308 trace_id=16 func=fw_local_in_handler line=611 msg="iprope_in_check() check failed on policy 0, drop"
| print_pkt_detail – proto=1 means the packet is ICMP. 10.91.10.30:1 → 10.91.10.20:2048 shows the source (your client) and destination (the VIP). type=8, code=0 is an ICMP Echo-Request. The packet entered the wan1 interface in VDOM root. |  |
|---|---|
| init_ip_session_common – The FortiGate created a new session (session-0000fae9) for this packet. |  |
| vf_ip_route_input_common – The routing engine looked up the destination and found a route (flag=0x80000000) that forwards traffic via gateway 10.91.10.20. So routing is fine. |  |
| fw_local_in_handler – iprope_in_check() check failed on policy 0, drop – This is the key part: the firewall inspected the packet against its policies (including NAT policies). It found no matching rule, so it hit implicit Policy ID 0 and dropped the packet. |  |

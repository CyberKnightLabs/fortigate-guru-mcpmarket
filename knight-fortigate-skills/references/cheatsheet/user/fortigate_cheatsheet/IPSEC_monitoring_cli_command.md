---
topic: "IPSEC monitoring cli command"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# IPSEC monitoring cli command

<!-- img-text:1 -->
```
# diagnose vpn tunnel list name Hub2Spoke1
list IPsec tunnel by names in vd 0
------------------------------------------------------
name=Hub2Spoke1 ver=1 serial=2 10.10.1.1:0->10.10.2.2:0
bound_if=6 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/8 options[0008]=npu
proxyid_num=1 child_num=0 refcnt=8 ilast=11 olast=3 auto-discovery=0
stat: rxp=513 txp=129 rxb=459050 txb=93
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=36
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=Hub2Spoke1 proto=0 sa=1 ref=2 serial=1
  src: 0:192.168.1.0/255.255.255.0:0
  dst: 0:10.10.20.0/255.255.255.0:0
  SA: ref=7 options=2e type=00 soft=0 mtu=1438 expire=41195/0B replaywin=1024 seqno=9d esn=0
replaywin lastseq=00000200
  life: type=01 bytes=0/0 timeout=43150/43200
  dec: spi=01e54b14 esp=aes key=16 <REDACTED>
       ah=sha1 key=20 <REDACTED>
  enc: spi=3dd3545f esp=aes key=16 <REDACTED>
       ah=sha1 key=20 <REDACTED>
  dec:pkts/bytes=513/458986, enc:pkts/bytes=250/26848
  npu_flag=03 npu_rgwy=10.10.2.2 npu_lgwy=10.10.1.1 npu_selid=1
```
Callouts: tunnel name "Lists specified tunnel information only"; dpd line "DPD information"; replaywin=1024 "Anti-replay is enabled"; life/dec/enc block "SA information"; npu_flag line "Hardware offload information".
<!-- /img-text:1 -->
<!-- img-text:2 -->[screenshot text omitted]<!-- /img-text:2 -->
<!-- img-text:3 -->[screenshot text omitted]<!-- /img-text:3 -->
<!-- img-text:4 -->[screenshot text omitted]<!-- /img-text:4 -->

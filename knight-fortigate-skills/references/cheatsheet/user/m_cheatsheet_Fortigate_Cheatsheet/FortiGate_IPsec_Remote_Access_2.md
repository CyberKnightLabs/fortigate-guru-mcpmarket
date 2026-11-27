---
topic: "FortiGate-IPsec-Remote-Access (2)"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# FortiGate-IPsec-Remote-Access (2)

FortiGate IPsec Remote Access
.
1. What a dialup remote-access tunnel actually is
Remote access on a FortiGate is a dialup IPsec tunnel: the FortiGate is the server, and the clients (FortiClient) come in from whatever public IP they happen to be on that day — home broadband, 4G, a hotel. Because the gateway never knows the client's address in advance, three things have to happen during the handshake. The FortiGate hands the client a virtual IP (IKE Mode Config), it authenticates the user (EAP against a user group), and then a firewall policy decides what that user can reach.
I have multiple VDOMs on this fortigate and I built this IPsec remote access in Lab-VDOM1.
I built this as a Custom tunnel (VPN → IPsec Tunnels → Create New → Custom) rather than the wizard, so we can cover everything on this page.
2. The Network section
<!-- img-text:1 -->
GUI screenshot: Edit VPN Tunnel > Tunnel Settings tab > Network section.
- Name: IPSec-RA; Comments: empty (0/255)
- IP version: IPv4
- Remote gateway: Dialup user (options: Static IP address / Dialup user / Dynamic DNS)
- Interface: wan
- Local gateway: enabled, Primary IP (options: Primary IP / Secondary IP / Specify), 203.0.113.14
- Mode config: enabled, IPv4 (options: IPv4 / IPv6 / Dual stack)
- Assign client IP: enabled, Range (options: Range / User group / DHCP / Address/Address group)
- IPv4 client IP range: 10.228.28.1-10.228.28.10
- IPv4 subnet mask: 255.255.255.255
- DNS: Use System DNS (options: Specify / Use System DNS)
- IPv4 split tunnel: enabled, user1-Inside-Range
- Transport: Auto (options: UDP / Auto)
- Use Fortinet encapsulation: off
- NAT traversal: Enable (options: Enable / Disable / Forced)
- Dead peer detection: enabled, On Demand (options: On Idle / On Demand)
<!-- /img-text:1 -->
Give this tunnel a name and now I explain each field.
Remote Gateway:
The one setting that defines this as remote access is Dialup user. Static IP is for a site-to-site peer with a fixed address; Dialup user tells the FortiGate to sit and wait for unknown clients to dial in. The moment you pick it the IP-address field disappears. Dynamic DNS — also a site-to-site peer, but one whose public IP changes (a branch office on a consumer/DHCP internet line, for example). Its IP isn’t stable, so you can’t hard-code it. Instead that peer registers its current IP to a DDNS hostname, and you point the FortiGate at the FQDN instead of an address. The FortiGate resolves the name to find the peer, and re-resolves it when the IP changes — so the tunnel keeps working even as the far end’s address moves.
Interface:
Interface is the WAN that receives the incoming IKE — wan here. Local gateway is the specific IP address on that interface the FortiGate uses as its own end of the tunnel. It matters because an interface can carry more than one IP (a primary, secondaries, a virtual IP), and IKE/ESP packets need one fixed source address to go out from and for clients to point at. That address becomes three things at once:
- the source IP on every IKE and ESP packet the FortiGate sends back to the client,
- the local tunnel endpoint the client’s FortiClient is configured to dial (its “Remote Gateway”),
- and the identity the far end ties the SA to.
Secondary IP pins it to one of the interface’s additional addresses instead, which you’d use if this particular VPN should live on a different public IP than the interface’s primary. Specify lets you type any address the interface owns outright.
Mode config:
Mode config is what lets the FortiGate give a remote client an address. Plain IPsec only encrypts between two known IPs — it can’t hand anyone an address. So Mode-Config has the FortiGate give the client its inside IP, DNS, and routes directly, as part of the IKE tunnel setup. Remote access doesn’t work without it.
Turn it on and you get the client IP range, DNS, and split tunnel list. Split tunnel decides how much traffic comes to you: with user1-Inside-Range only that range goes down the tunnel; turn it off and everything, including web browsing, routes through you.
- Assign client IP — where that address comes from:
- Range — hand out from a start–end range you type here. Simplest; what this lab uses.
- User group — address decided by who logged in; the pool is set on the group, so different groups get different subnets.
- DHCP — FortiGate fetches the address from your existing DHCP server and passes it to the client.
- Address / Address group — same as Range, but using a named address object instead of raw numbers, so the pool is reusable in policies and routes.
Transport:
IKE and the encrypted data normally run over UDP — port 500 for the IKE handshake, port 4500 when NAT is involved (more on that below). Some networks block UDP and only let TCP out, and a client on one of those can’t build the tunnel. Setting Transport to Auto tells the gateway to accept IKE over TCP as well, so those clients can still connect when UDP is blocked. UDP means UDP only. Auto is set here because remote clients connect from networks you don’t control.
Use Fortinet encapsulation. When Auto falls back to TCP, by default only the IKE handshake goes over TCP — the ESP data still tries to use UDP. That’s fine if the network only blocks UDP 500 but lets the data through. On a network that blocks UDP completely, though, the handshake would succeed over TCP while the data has nowhere to go, and the tunnel comes up but passes nothing. Use Fortinet encapsulation fixes that case: it carries the ESP data over the same TCP connection too, so the whole tunnel — handshake and data — rides one TCP stream. You turn it on when clients are on networks that block all UDP.
NAT traversal (NAT-T)
The encrypted data is carried by ESP, which is IP protocol 50 and has no port numbers. Home routers doing NAT share one public IP across many devices and use port numbers to keep the sessions apart, so when traffic has no ports they can’t track it — NAT routers drop or break ESP. NAT-T handles this: during the handshake both ends detect a NAT in the path and start wrapping ESP inside UDP on port 4500. The router then sees normal UDP and passes it through. Remote clients almost always sit behind a NAT router, so this stays Enabled.
UDP 500 vs 4500. 500 is the IKE handshake’s normal port. The handshake always starts there, detects whether there’s a NAT in the path, and if there is, both the IKE and the ESP move to 4500. No NAT: IKE on 500, ESP as raw protocol 50. Behind NAT: everything on 4500.
Dead peer detection. DPD lets the gateway detect that a client has dropped (slept, lost signal) and tear the tunnel down instead of leaving it up. On Idle checks whenever the tunnel goes quiet. On Demand only checks when there’s traffic to send and the peer isn’t answering. On Demand is set here because with many dialup clients you don’t want constant keepalives against every idle tunnel.
Advanced network settings
Expand this and most of it is ADVPN/SD-WAN machinery. Only two fields matter for dialup.
- Add route — Enable. Mode-Config gives each client an address; this is what installs a route back to that address through the tunnel, so return traffic can find them.
- Device creation (net-device) — Disable. Disabled, every dialup client shares the one tunnel interface, which scales. Enable it only when each tunnel must be individually routed (dynamic routing / ADVPN over dialup).
- Auto-discovery, Exchange interface IP — Disable. These are ADVPN (spoke-to-spoke shortcuts); nothing to do with remote access.
3. Authentication
<!-- img-text:2 -->
GUI screenshot: Edit VPN Tunnel > Network section (end) and Authentication section.
- Dead peer detection: enabled, On Demand; DPD retry count: 3; DPD retry interval: 20 second(s)
- Forward error correction: Egress unchecked, Ingress unchecked
- EMS SN verification: off
- Advanced network settings: collapsed
- Authentication > Method: Pre-shared Key (options: Pre-shared Key / Signature)
- Pre-shared key: <REDACTED> (masked, with Change button)
- IKE: Version 2
- Accepted peer ID: Any peer ID
- Remote gateway matching: Any
- EAP: enabled, EAP identity request (options: IKEv2 IDi payload / EAP identity request)
- Network overlay: enabled, 28
- User group: Inherit from policy (options: Inherit from policy / Specify)
<!-- /img-text:2 -->
PSK for the tunnel, IKEv2, EAP for the user, Network overlay 28, and the user group left on Inherit from policy.
Method
The PSK is a single shared secret that proves the tunnel — every client that connects carries the same group secret, so the PSK alone only says “you belong to this VPN,” not which user you are. The individual user is proven separately, by EAP. The alternative, Signature, replaces the shared PSK with certificates — each side proves itself with a cert instead of a shared password. That’s the path you take for certificate-based deployments and Windows’ built-in IKEv2 client.
IKE = Version 2. This has to be Version 2 for this design, because EAP only exists in IKEv2. IKEv1 had no EAP — to do username/password it needed a separate add-on called XAUTH bolted onto the handshake. IKEv2 builds EAP into the handshake itself, so username/password authentication is clean and native. If you want EAP, you pick IKEv2.
EAP
EAP is the mechanism that checks each user’s username and password against a user group. It’s turned on here. The toggle next to it — IKEv2 IDi payload vs EAP identity request — just decides where the FortiGate gets the username from:
EAP identity request (set here): the FortiGate explicitly asks the client “who are you?” during the EAP exchange (IKE_Auth), and the client sends the username back. The identity comes from the EAP conversation.
IKEv2 IDi payload: the FortiGate skips that question and instead reuses the IDi the client already sent in IKE_AUTH as the username. No separate ask — the identity the client put in its Local ID is the EAP username.
EAP identity request is the normal choice; it keeps the login username independent of whatever the client set as its IDi.
Accepted peer ID
This is a filter on that same IDi — it decides which clients this tunnel will accept based on the ID they present. Three options in the dropdown:
- Any peer ID: don’t filter on the ID at all. Any IDi is accepted. Correct for a single tunnel, or when you’re selecting tunnels some other way (like network-id).
- Specific peer ID: you type one exact ID string, and only a client sending that exact IDi matches this tunnel. Everyone else is rejected here.
- Peer ID from dialup group: match the IDi against a group of allowed IDs instead of one. Several different IDs can match, defined by a peer-group object — useful when one tunnel should accept a known list of identities.
This is the IKEv1-style tunnel selector, and section 7 explains why, on IKEv2, it’s fragile and why network-id is the better selector.
Remote gateway matching
```
Set to Any, so clients from any source address/region are accepted. You’d narrow it (by IP or geography) only if you wanted to restrict where clients may connect from.
```
Network overlay
```
Set to 28. This is the IKEv2 tunnel selector — a number the client tags its connection with so the FortiGate knows which tunnel it belongs to when several share one WAN. It’s the heart of section 7; here just note that IPSec-RA is 28 and IPSec-Tunnel2 is 29.
```
User group
On Inherit from policy (CLI: authusrgrp left blank). There are two models for deciding what a user can reach, and this picks one:
- Specify binds a user group directly to the tunnel. The tunnel itself does the group check, and the carrying firewall policy stays group-less.
- Inherit from policy (set here) leaves the tunnel without a bound group. EAP still authenticates the user, but access is decided by the firewall policies — you build one policy per group, and the user matches the policy carrying their group (section 6).
The trap worth knowing up front: never put the same user group on the tunnel (authusrgrp, i.e. User group = Specify) AND in the firewall policy's source at the same time. Fortinet documents that this breaks matching — the debug shows “denied by forward policy 0.” Pick one model: bind the group to the tunnel with Specify and keep the carrying policy group-less, OR leave the tunnel on Inherit from policy (as shown) and put the groups on the policies. This lab uses the second.
4. Phase 1 proposal
<!-- img-text:3 -->
GUI screenshot: Edit VPN Tunnel > Phase 1 proposal section.
- Encryption - authentication: AES128GCM - PRFSHA256; AES256 - SHA256
- Diffie-Hellman groups: 18 and 20 checked (all others unchecked: 1, 2, 5, 14, 15, 16, 17, 19, 21, 27, 28, 29, 30, 31, 32)
- Post Quantum Cryptography Additional Key Exchanges: table (Transform type, KE groups) shows "No results"
- Key lifetime: 86400 second(s)
- Local ID: empty
<!-- /img-text:3 -->
IPSec-RA Phase 1 crypto: two proposals, DH groups 18 and 20, key lifetime 86400.
Phase 1 proposal is the crypto that protects the IKE negotiation itself — before any user data moves, the two ends have to agree how to encrypt and protect the handshake. Each row is a proposal: a cipher paired with an integrity or PRF algorithm. The FortiGate offers them top to bottom, and the client picks the first one it also supports.
The rule that catches everyone is overlap: at least one full proposal and at least one DH group must be supported by both ends, or Phase 1 never comes up. There’s no partial match — miss on either and the tunnel fails.
The algorithms. The two proposals here are built differently:
- AES256-SHA256 is the classic split design — AES in CBC mode does the encryption, and a separate SHA-256 hash does the integrity check.
- AES128GCM-PRFSHA256 is GCM, an AEAD cipher — it does encryption and integrity together in one operation. Because integrity is already built into the cipher, the second box isn’t an integrity hash; it’s a PRF (the function used to derive the keys). That’s why one row’s second field is a hash and the other’s is a PRF — they’re not the same slot.
Diffie-Hellman groups set the strength of the key exchange — the higher the group, the stronger (and heavier) the math. On IPSec-RA I ticked 18 and 20: group 18 is 8192-bit MODP (classic prime-based), group 20 is 384-bit elliptic curve. Offering two lets clients with different defaults still find a common one.
Key lifetime (86400 s = 24 h) is how long the IKE SA — the management channel — lasts before it re-keys. It’s a local timer; it does not have to match the client’s, since each side re-keys on its own schedule.
Local ID
This is the identity this FortiGate presents to the other end — the gateway’s own side of the identity exchange, the counterpart to the client’s Local ID (its IDi). By default the FortiGate uses its own gateway IP address as its identity, and for a normal remote-access setup that’s fine, so you leave it blank.
You set it explicitly when an IP can’t serve as the identity:
- Behind NAT — if the FortiGate sits behind a NAT device, the IP the client sees isn’t the FortiGate’s real IP, so IP-based identity doesn’t line up. You give it a fixed ID string instead so the client always sees the same identity.
- Certificates — with Signature auth, the identity has to match what’s in the certificate (its subject/SAN), so you set Local ID to that value rather than an IP.
- The peer checks for a specific ID — if the client side is configured to accept only a gateway presenting a particular ID, you set Local ID here to match it.
5. Phase 2 selector
<!-- img-text:4 -->
GUI screenshot: Edit Phase 2 Selector.
- Name: IPSec-Phase2; Comments: empty (0/255)
- Encapsulation: Tunnel Mode (options: Tunnel Mode / Transport Mode)
- IP version: IPv4
- Named address: off
- Local address: Subnet Address, 0.0.0.0 0.0.0.0
- Remote address: Subnet Address, 0.0.0.0 0.0.0.0
<!-- /img-text:4 -->
The data SA: Tunnel mode, selectors left wide at 0.0.0.0/0 on purpose.
Phase 2 is the SA that actually encrypts the data. Phase 1 built and protected the negotiation; Phase 2 is the part that carries the real traffic.
Encapsulation = Tunnel Mode means the FortiGate takes the client’s whole original packet — its real source, its real destination, everything — and wraps it inside a brand-new outer packet addressed from the client to the gateway’s public IP. The original packet becomes the hidden payload. That’s what lets a client using a private inside address (its Mode-Config 10.228.28.x) send traffic across the public internet: the private packet rides inside the outer one and only the two VPN endpoints’ public IPs are visible in transit. (The other option, Transport Mode, doesn’t add a new header and is for host-to-host cases, not remote access.)
The selectors — Local address and Remote address — are a filter that defines which traffic this SA is allowed to carry. Think of them as “this tunnel handles packets going from here to there.” Local address is the FortiGate’s side, Remote address is the client’s side. Only packets whose source and destination fall inside those two ranges get accepted into the SA — anything outside them isn’t carried by this tunnel.
0.0.0.0/0 means “any address — no restriction.” So setting both to 0.0.0.0/0 ↔ 0.0.0.0/0 tells the SA “accept any source to any destination; don’t filter traffic by address at this layer at all.” It’s the widest possible setting.
the split-tunnel list decides what the client even sends into the tunnel,
the firewall policy decides what it’s allowed to reach once it’s inside.
<!-- img-text:5 -->
GUI screenshot: Edit Phase 2 Selector > Advanced section.
- Info box: "Encryption-authentication pair(s) used by the phase 1 proposal." listing AES128GCM-PRFSHA256 and AES256-SHA256
- Encryption - authentication: AES256 - SHA384; AES256GCM
- L2TP: Disable
- Replay detection: Enable
- Perfect forward secrecy (PFS): Enable
- Diffie-Hellman groups: 20 checked (all others unchecked)
<!-- /img-text:5 -->
Phase 2 Advanced (IPSec-Tunnel2 shown): the ESP data crypto, PFS with its own DH group 20, replay detection on.
The Advanced block is the ESP crypto — the encryption and integrity used on the actual data packets. It’s negotiated separately from Phase 1 (Phase 1 protected the handshake; this protects the traffic), but it follows the same overlap rule: both ends must share at least one encryption-authentication pair or the data SA won’t form. The blue reminder box just shows you which pairs Phase 1 ended up using, for reference.
Perfect Forward Secrecy (PFS) — on, with DH group 20. A data SA doesn’t live forever; it re-keys periodically (see key lifetime below). The question PFS answers is where the new keys come from at each re-key:
- PFS off — each new key is derived from the original Phase 1 secret. Cheaper, but it means all the data keys trace back to one root. Crack that root and every key is exposed.
- PFS on — each re-key runs a fresh Diffie-Hellman exchange (using group 20 here) to make brand-new key material that doesn’t depend on the previous keys. So each data key stands alone — cracking one tells an attacker nothing about the others, past or future.
PFS on is the stronger choice; the cost is a little extra computation at each re-key.
Replay detection — on. Every ESP packet carries a sequence number. Replay detection tracks those numbers and drops any packet it has already seen. That stops a replay attack, where someone captures your encrypted packets and re-sends them later to try to disrupt or fool the tunnel. On is the safe setting.
Autokey keep alive — off. This decides whether the FortiGate keeps the data SA up on its own when there’s no traffic. Off means the SA only comes up when there’s actual traffic to carry — which is correct for remote access, because the client initiates the connection when the user needs it. You’d turn it on for an always-up site-to-site tunnel, not for dialup clients.
Key lifetime — 43200 s (12 h). How long the data SA lasts before it re-keys. It’s deliberately shorter than Phase 1’s 24 h, so the data keys — the ones protecting your actual traffic — rotate more often than the management channel. (It can be set by time, by data volume in kilobytes, or both; here it’s time.)
Post-Quantum / ADDKE — empty. This adds extra quantum-resistant key exchanges to the negotiation. It only works if both ends support it, and a standalone FortiClient doesn’t, so turning it on would just break the match. Left empty.
6. Policy, address pool, and per-user access
A tunnel alone passes no traffic. The tunnel authenticates and addresses the client, but a firewall policy is what decides the traffic is allowed through. Two pieces finish the setup: an address object for the client pool (so routing and policy understand the 10.228.28.x range the clients get), and a firewall policy from the IPsec tunnel interface to the inside.
How the group model works here. Both tunnels are on Inherit from policy (no group bound to phase 1). That means the access decision lives in the firewall policy, not on the tunnel. EAP still authenticates each user, and the FortiGate figures out which group the user belongs to from the groups attached to the policies on that tunnel interface. The session then matches the policy whose group the user is in.
Your policy (ID 2, Permit-VPN-To-Inside) does exactly this: incoming interfaces IPSec-RA + IPSec-Tunnel2, source VPN-Range, User/group = user2-eap + user1-eap, destination user1-Inside-Range. Because both groups are on one policy pointing at the same destination, both users currently get the same access. That’s a valid, working setup.
If you wanted different access per user, you’d split this into two policies — one with user1-eap → one set of resources, one with user2-eap → a different set. The user’s group decides which policy they land on.
<!-- img-text:6 -->
GUI screenshot: Edit Policy.
- ID: 2; Name: Permit-VPN-To-Inside; Schedule: always
- Action: ACCEPT (options: ACCEPT / DENY / IPsec)
- Incoming interface: IPSec-RA, IPSec-Tunnel2
- Outgoing interface: user1-Inside-28
- Source: VPN-Range; Negate source: off
- User/group: user2-eap, user1-eap
- Destination: user1-Inside-Range; Negate destination: off
- Service: ALL
<!-- /img-text:6 -->
7. Many tunnels on one WAN — peer ID vs network ID
A FortiGate only matches an incoming dialup connection against the first dialup phase1 on the interface. To run more than one — each with its own pool, policy, and secret — you need a selector so the gateway knows which tunnel a client belongs to. There are two: Accepted peer ID and network-id.
Accepted peer ID (an IKEv1 mechanism). The client sends a Local ID, the FortiGate matches it to the tunnel with that Accepted peer ID. In IKEv1 Aggressive Mode it’s clean, because the identity is in the first packet (IKE_INIT)
IKEv2 the identity (IDi) isn’t in the first exchange — it’s inside the encrypted IKE_AUTH, the second one. But the crypto (proposals, DH) is agreed in SA_INIT, the first one. So with several dialup tunnels the gateway has to pick one at SA_INIT before it knows who’s calling, and it lands on the first tunnel. It only corrects itself when the Local ID shows up in IKE_AUTH.
Test1
When using only local ID in forticlient (Accepted peer ID in fortigate) — 28 for user1, 29 for User2. These logs show that in IKEv2 the Local ID does not pick the tunnel up front; it corrects the choice at the end.
The first message carries no identity (NETWORK ID : 0), so at SA_INIT the FortiGate can’t know who’s connecting and provisionally lands on the first dialup tunnel on the interface — IPSec-RA — for both users:
The Local ID only arrives later, in the encrypted IKE_AUTH, and that’s where the tunnel is confirmed or corrected:
user1 (ID 28) — matches the provisional tunnel, so nothing changes:
User2 (ID 29) — doesn’t match IPSec-RA, so the FortiGate switches mid-handshake:
So in IKEv2 the Local ID is a post-hoc correction, not an up-front selector: every client first lands on the first dialup phase1, and only when the ID appears in IKE_AUTH does the FortiGate re-validate gw ID and, if needed, change phase1 profile to the right tunnel. It works here only because both tunnels share compatible Phase 1 proposals — the crypto negotiated against IPSec-RA still fits after the switch. If they differed, the handshake would fail at SA_INIT before the Local ID could correct it. That’s why network-id (which selects at the first message) is the clean IKEv2 method, and Local-ID selection is really an IKEv1 habit carried over.
<!-- img-text:7 -->
GUI screenshot (FortiWiFi-40F, VDOM: Lab-VDOM1): VPN > VPN Tunnels.

| Tunnel | Interface Binding | Status | Ref. |
|---|---|---|---|
| IPSec-RA | wan | 1 dialup connection(s) (up) | 2 |
| IPSec-Tunnel2 | wan | Inactive (down) | 2 |

Both tunnels are listed under the group "Custom (2)".
<!-- /img-text:7 -->
<!-- img-text:8 -->
Windows screenshot (not FortiGate): Remote Desktop Connection to Computer 192.168.28.10, User name DESKTOP-2T9V842\administrator. Windows Security dialog "Enter your credentials": "These credentials will be used to connect to 192.168.28.10." User Administrator (DESKTOP-2T9V842\administrator), Password field empty, Remember me unchecked, buttons OK / Cancel.
<!-- /img-text:8 -->
<!-- img-text:9 -->
GUI screenshot (FortiWiFi-40F, VDOM: Lab-VDOM1): VPN > VPN Tunnels > IPsec monitor window, filter "VPN tunnel == IPSec-RA".
- Uptime widget: 1 Total, Connected < 10 min (1); VPN tunnel widget: 1 Total, IPSec-RA (1)

| Name | Remote Gateway | Member | Bytes | Phase 1 | Phase 2 Selector |
|---|---|---|---|---|---|
| IPSec-RA_0 | 203.0.113.20 | user1-eap (warning icon) | 316 B | IPSec-RA_0 | IPSec-Phase2 |
<!-- /img-text:9 -->
<!-- img-text:10 -->
GUI screenshot (FortiWiFi-40F, VDOM: Lab-VDOM1): Log & Report > Forward Traffic, source Memory, filter "Source ∩ 10.228.28.1,".

| Date/Time | Source | Destination | Application Name | Result | Policy ID |
|---|---|---|---|---|---|
| 2026/11/13 02:53:55 | user1-eap (10.228.28.1) | 192.168.28.10 | RDP | Accept (1.75 kB / 2.11 kB) | Permit-VPN-To-Inside (2) |
| 2026/11/11 05:46:57 | user1-eap (10.228.28.1) | 96.45.45.45 | DNS (Fortinet-FortiGuard) | Deny | Deny-Any-Any (1) |
| 2026/11/10 06:45:04 | user1-eap (10.228.28.1) | 192.168.28.10 | RDP | Accept (294 B / 111 B) | Permit-VPN-To-Inside (2) |
<!-- /img-text:10 -->
<!-- img-text:11 -->
GUI screenshot (FortiWiFi-40F, VDOM: Lab-VDOM1): IPsec monitor window, filter "VPN tunnel == IPSec-Tunnel2".
- Uptime widget: 1 Total, Connected < 10 min (1); VPN tunnel widget: 1 Total, IPSec-Tunnel2 (1)

| Name | Remote Gateway | Member | Bytes | Phase 1 | Phase 2 Selector |
|---|---|---|---|---|---|
| IPSec-Tunnel2_0 | 203.0.113.20 | user2-eap (warning icon) | 859.95 kB | IPSec-Tunnel2_0 | Phase2-Tunnel2 |
<!-- /img-text:11 -->
<!-- img-text:12 -->
GUI screenshot: FortiClient - Zero Trust Fabric Agent (FortiClient VPN), status "VPN Connected".
- VPN Name: User2-Canada-40F
- IP Address: 10.228.28.20
- Username: user2-eap
- Duration: 00:10:13
- Bytes Received: 431.84 KB; Bytes Sent: 332.05 KB
- Button: Disconnect
<!-- /img-text:12 -->
<!-- img-text:13 -->
GUI screenshot (FortiWiFi-40F, VDOM: Lab-VDOM1): Log & Report > Forward Traffic, source Memory, filter "Source ∩ 10.228.28.20,". Policy column is cut off at the right edge ("Permit-VPN-...").

| Date/Time | Source | Destination | Application Name | Result | Policy |
|---|---|---|---|---|---|
| 2026/11/13 03:09:33 | user2-eap (10.228.28.20) | 192.168.28.10 | RDP | Accept (55.84 kB / 54.86 kB) | Permit-VPN-[UNREADABLE] |
| 2026/11/13 03:07:58 | user2-eap (10.228.28.20) | 192.168.28.10 | udp/3389 | Accept (264.51 kB / 381.19 kB) | Permit-VPN-[UNREADABLE] |
| 2026/11/13 03:07:28 | user2-eap (10.228.28.20) | 192.168.28.10 | RDP | Accept (52.8 kB / 46.34 kB) | Permit-VPN-[UNREADABLE] |
| 2026/11/13 03:05:50 | user2-eap (10.228.28.20) | 192.168.28.10 | udp/3389 | Accept (261.96 kB / 377.76 kB) | Permit-VPN-[UNREADABLE] |
| 2026/11/13 03:05:24 | user2-eap (10.228.28.20) | 192.168.28.10 | RDP | Accept (49.76 kB / 39.42 kB) | Permit-VPN-[UNREADABLE] |
| 2026/11/13 03:03:45 | user2-eap (10.228.28.20) | 192.168.28.10 | udp/3389 | Accept (259.44 kB / 374.63 kB) | Permit-VPN-[UNREADABLE] |
| 2026/11/13 03:03:21 | user2-eap (10.228.28.20) | 192.168.28.10 | RDP | Accept (46.56 kB / 32.41 kB) | Permit-VPN-[UNREADABLE] |
| 2026/11/13 03:01:33 | user2-eap (10.228.28.20) | 192.168.28.10 | udp/3389 | Accept (257.39 kB / 371.64 kB) | Permit-VPN-[UNREADABLE] |
| 2026/11/13 03:01:15 | user2-eap (10.228.28.20) | 192.168.28.10 | RDP | Accept (43.4 kB / 25.14 kB) | Permit-VPN-[UNREADABLE] |
<!-- /img-text:13 -->
Test2
Because the identity only arrives in IKE_AUTH, at SA_INIT the FortiGate picks the tunnel by Phase 1 proposals — it checks every dialup tunnel on the WAN and takes whichever one’s crypto overlaps, then uses the Local ID at IKE_AUTH to confirm it or switch to the right one. If the client’s proposals overlap no tunnel, it fails at SA_INIT with no proposal chosen, before the Local ID is ever read.
That’s why Fortinet says to use network-id (or certificates) for IKEv2 dialup, not peer ID — without a network-id “the wrong VPN tunnel may be matched, and the IKEv2 tunnel connection will fail.”
The network-id (GUI: Network overlay, CLI: network-overlay, 0–255) rides in the first message (IKE_SA_INIT) as a notify, so the FortiGate reads it before it pins any crypto and goes straight to the right tunnel. I used 28 for IPSec-RA and 29 for IPSec-Tunnel2. The catch is on the client — FortiClient has no field for it, so it’s set in EMS or by adding <networkid> to the exported XML.
IPSec-Tunnel2 is the same build as IPSec-RA — Dialup user, same wan, same 203.0.113.14 — with its own pool (10.228.28.20–30) and its own EAP user, plus network-id 29.
— FortiClient has no field for it, so it’s set in EMS or by adding <networkid> to the exported XML.
<!-- img-text:14 -->
GUI screenshot: Edit VPN Tunnel > Authentication section.
- Method: Pre-shared Key
- IKE: Version 2
- Accepted peer ID: Peer ID from dialup group
- User group (under Accepted peer ID): VPN-IKE-Peers
- Remote gateway matching: Any
- EAP: enabled, EAP identity request
- Network overlay: enabled, 28
- User group: Inherit from policy
<!-- /img-text:14 -->
Accepted peer ID: Any / Specific peer ID / Peer ID from dialup group. The client's Local ID is read as the peer ID. Note this shot is IKEv2 with Network overlay 28 — the two selectors sitting side by side.
<!-- img-text:15 -->
GUI screenshot: Edit VPN Tunnel > Network section (end) and Authentication section.
- Dead peer detection: enabled, On Demand; DPD retry count: 3; DPD retry interval: 20 second(s)
- Forward error correction: Egress unchecked, Ingress unchecked; EMS SN verification: off
- Method: Pre-shared Key; Pre-shared key: <REDACTED> (masked, Change button)
- IKE: Version 2
- Accepted peer ID: Any peer ID
- Remote gateway matching: Any
- EAP: enabled, EAP identity request
- Network overlay: enabled, 29
- User group: Inherit from policy
<!-- /img-text:15 -->
IPSec-Tunnel2 Authentication: same PSK/IKEv2/EAP, but Network overlay 29 — the second tunnel's selector. IPSec-RA is 28.
The second tunnel, built to differ on purpose
<!-- img-text:16 -->
GUI screenshot: Edit VPN Tunnel > Tunnel Settings tab > Network section.
- Name: IPSec-Tunnel2
- IP version: IPv4; Remote gateway: Dialup user; Interface: wan
- Local gateway: enabled, Primary IP, 203.0.113.14
- Mode config: enabled, IPv4
- Assign client IP: enabled, Range
- IPv4 client IP range: 10.228.28.20-10.228.28.30
- IPv4 subnet mask: 255.255.255.255
- DNS: Use System DNS
- IPv4 split tunnel: enabled, user1-Inside-Range
- Transport: Auto
- Use Fortinet encapsulation: off
- NAT traversal: Enable
- Dead peer detection: enabled, On Demand
<!-- /img-text:16 -->
IPSec-Tunnel2, Network section: same wan and local gateway as IPSec-RA, but its own Mode-Config pool 10.228.28.20–30.
IPSec-Tunnel2 is the same shape as IPSec-RA — Dialup user on the same wan, same 203.0.113.14 local gateway — but with its own pool (10.228.28.20–30), its own EAP user, and, as you saw, network-id 29.
<!-- img-text:17 -->
GUI screenshot: Edit VPN Tunnel > Phase 1 proposal section.
- Encryption - authentication: AES128GCM - PRFSHA256; AES256 - SHA256
- Diffie-Hellman groups: only 20 checked
- Post Quantum Cryptography Additional Key Exchanges: "No results"
- Key lifetime: 86400 second(s)
- Local ID: empty
<!-- /img-text:17 -->
IPSec-Tunnel2 Phase 1: same two ciphers as IPSec-RA, but only DH group 20 (IPSec-RA also offers 18). This single difference is what the peer-ID revalidation trap hinges on.
```
next I added the network-id (Network overlay 28/29 on the gateways, <networkid> in the client XML).:
```
FortiClient has no GUI field for it, so it’s added by hand in the exported config. Inside each IPsec connection, under <ike_settings>, add a <networkid> line:
Now the selection happens at the first message, before AUTH
user1-40F-Canada-Lab →
```
NETWORK ID : 28
SA proposal chosen, matched gateway IPSec-RA
received peer identifier FQDN '28'
EAP user "user1-eap" ... authenticated group 'user1-eap'
mode-cfg allocate 10.228.28.1 ... established IKE SA
```
What the log shows with network-id only
With the network-id set and no Local ID, the tunnel is selected entirely in the first message. In SA_INIT the FortiGate reads the network-id and picks the tunnel before any identity or crypto is pinned:
In IKE_AUTH, with no Local ID set, FortiClient sends its IP as its identity instead of an FQDN:
In IKE_AUTH the client still has to send an identity (IDi), but since no Local ID is configured, FortiClient falls back to its own local IP as the identity — here the private 192.168.51.20, the laptop’s adapter address:
Two addresses are in play, which is why that line looks odd at first:
- 203.0.113.21 — the public source IP on the packets, i.e. what the client’s home router NATs it to. That’s what the gateway sees on the wire.
- 192.168.51.20 — the client’s own idea of its address, stamped inside the IDi. The laptop only knows its private adapter IP, so that’s what it sends as its identity (you can see the same value echoed in the FortiClient info blob: IP=192.168.51.20).
The key point: that identity plays no part in tunnel selection. The FortiGate still runs its re-validate gw ID step, but the network-id already put it on the right tunnel, so there’s no change phase1 profile and nothing to correct. The IDi is just a required field, filled with whatever the client had. (Set a Local ID like 28 and this line would instead read peer identifier FQDN '28'.)
From there the connection finishes normally: EAP authenticates user1-eap, mode-config assigns 10.228.28.1, the ESP SA is added, and the tunnel comes up. Everything after that is a steady run of exchange=INFORMATIONAL request/response pairs — the empty DPD/keepalive exchanges that keep the established tunnel alive, nothing new negotiated.
the network-id got the client to the right tunnel, then the proposal mismatch killed it there. Line the proposals up on both ends and it comes straight up. This is the same wall the peer-ID path hits — except with network-id you at least fail on the correct tunnel instead of on a provisional wrong one.
The concept that ties it together: the Local ID / peer ID / network-id only selects the tunnel — it does not authenticate anyone. A client can claim any ID. The real lock is the PSK plus the per-tunnel EAP user group: user1 can't get in as user2 because she isn't in the user2-eap group, not because of her ID. Treat the ID as a label, never as a security boundary.
Test3
<!-- img-text:18 -->
GUI screenshot (FortiWiFi-40F): VPN > VPN Tunnels > Edit VPN Tunnel > Tunnel Settings > Authentication.
- Accepted peer ID: Specific peer ID; Peer ID: 28
- Remote gateway matching: Geography; Remote gateway country: Canada
- EAP: enabled, EAP identity request
- Network overlay: off
- User group: Inherit from policy
- Phase 1 proposal: AES128GCM - PRFSHA256; AES256 - SHA256; Diffie-Hellman groups: 18 checked (list cut off below)
<!-- /img-text:18 -->
Remote gateway matching restricts which country a dialup client may connect from. Set to geography, the FortiGate checks the client’s public IP against FortiGuard’s geo-IP database and accepts the connection only if the country matches. It’s a CLI option (set remote-gw-match geography / set remote-gw-country), one country per tunnel. For this test I set IPSec-RA to Canada and connected user1 from an Iran IP to watch the rejection.
The check runs in IKE_AUTH, at the re-validate gw ID step — after SA_INIT, not during it:
with no network-id, SA_INIT provisionally landed on IPSec-Tunnel2. In IKE_AUTH the peer ID 28 resolved the client to its real tunnel, IPSec-RA, and IPSec-RA is the one carrying the Canada rule — so its geography check is applied. user1’s public IP geolocates to Iran, the rule requires Canada, and the gateway drops the IKE SA. Note two things: it’s the public (NAT-outer) IP that’s checked, and the rule is tied to the tunnel the identity selects, not the provisional one.
The invalid IKE request SPI lines afterward are just the client retransmitting into a tunnel the gateway has already torn down.
Test 4
<!-- img-text:19 -->
GUI screenshot (FortiWiFi-40F): VPN > VPN Tunnels > Edit VPN Tunnel > Tunnel Settings > Authentication.
- Pre-shared key: <REDACTED> (masked, Change button)
- IKE: Version 2
- Accepted peer ID: Specific peer ID; Peer ID: 28
- Remote gateway matching: IP/Netmask; Remote gateway subnet: 203.0.113.22/30
- EAP: enabled, EAP identity request
- Network overlay: off
- User group: Inherit from policy
- Phase 1 proposal: AES128GCM - PRFSHA256; AES256 - SHA256 (DH group list cut off)
<!-- /img-text:19 -->
Same idea as the geography test, but instead of a country you restrict by source subnet: the client’s public IP must fall inside a specific range or it’s rejected. Here I set IPSec-RA to Remote gateway matching = IP/Netmask, subnet 203.0.113.22/30 (the range user1 normally connects from), with Accepted peer ID = Specific peer ID 28. Then I connected from an IP outside that range to watch it fail.
The check runs in IKE_AUTH, at re-validate gw ID — after SA_INIT:
with no network-id, SA_INIT provisionally landed on IPSec-Tunnel2. In IKE_AUTH the peer ID 28 resolved the client to IPSec-RA, and IPSec-RA carries the subnet rule — so its remote-gw-match subnet is applied. The client’s public IP 203.0.113.20 isn’t inside 203.0.113.22/30, so validation fails and the IKE SA is torn down. As before, it’s the public (NAT-outer) IP that’s checked, and the rule is tied to the tunnel the identity selects, not the provisional one.
The invalid IKE request SPI lines after that are just the client retransmitting into a tunnel the gateway already deleted.
Test 5
<!-- img-text:20 -->
GUI screenshot: New Address.
- Name: Geo-Canada
- Interface: any
- Type: Geography
- Country/Region: Canada
- Comments: empty (0/255)
<!-- /img-text:20 -->
<!-- img-text:21 -->
GUI screenshot: New Address.
- Name: Geo-Iran
- Interface: any
- Type: Geography
- Country/Region: Iran, Islamic Republic of
- Comments: empty (0/255)
<!-- /img-text:21 -->
<!-- img-text:22 -->
GUI screenshot (FortiWiFi-40F, VDOM: Lab-VDOM1, browser URL https://10.71.10.81:8443/firewall/address?vdom=Lab-VDOM1&category=standard&table=address): Policy & Objects > Addresses > Address tab.

| Name | Type | Details | IP | Ref. |
|---|---|---|---|---|
| FABRIC_DEVICE | Subnet | | 0.0.0.0/0 | 0 |
| FIREWALL_AUTH_PORTAL_ADDRESS | Subnet | | 0.0.0.0/0 | 0 |
| Geo-Canada | Geography | Canada | | 0 |
| Geo-Iran | Geography | Iran, Islamic Republic of | | 0 |
| user1-Home | Subnet | | 203.0.113.20/32 | 1 |
| user1-Inside-Range | Subnet | | 192.168.28.0/24 | 3 |
| Trusted-Canada-Inside-Range | Subnet | | 10.133.33.0/24 | 1 |
| Trusted-MGMT-Canada | Subnet | | 203.0.113.23/32 | 2 |
| VPN-Country-CA | Geography | Canada | | 1 |
| VPN-Country-IR | Geography | Iran, Islamic Republic of | | 1 |
| VPN-Range | Subnet | | 10.228.28.0/24 | 1 |
| all | Subnet | | 0.0.0.0/0 | 6 |
| gmail.com | FQDN | gmail.com | | 1 |
| login.microsoft.com | FQDN | login.microsoft.com | | 1 |
| login.microsoftonline.com | FQDN | login.microsoftonline.com | | 1 |

Interface column is empty for all rows; list total 20 (more rows below, not visible).
<!-- /img-text:22 -->
<!-- img-text:23 -->
GUI screenshot: Edit Local-In Policy.
- Incoming interface: wan
- Source: Geo-Iran, Geo-Canada; Negate source: off
- Destination: all; Negate destination: off
- Schedule: always
- Service: IKE; Negate service: off
- Action: ACCEPT (options: ACCEPT / DENY)
- Log allowed traffic: Custom
- Comments: empty (0/1023)
<!-- /img-text:23 -->
<!-- img-text:24 -->
GUI screenshot (FortiWiFi-40F): VPN > VPN Tunnels > Edit VPN Tunnel > Tunnel Settings > Authentication.
- Method: Pre-shared Key; Pre-shared key: <REDACTED> (masked, Change button)
- IKE: Version 2
- Accepted peer ID: Specific peer ID; Peer ID: 28
- Remote gateway matching: Any
- EAP: enabled, EAP identity request
- Network overlay: off
- User group: Inherit from policy
- Phase 1 proposal: AES128GCM - PRFSHA256; AES256 - SHA256
<!-- /img-text:24 -->
A local-in policy filters traffic destined to the FortiGate itself — here the incoming IKE — and it’s evaluated at the interface, before the IKE engine runs. That makes it different from Remote gateway matching (Tests 3–4): that was per-tunnel and rejected mid-handshake at IKE_AUTH; a local-in policy is box-wide and drops the packet up front, so a blocked client never even reaches SA_INIT.
The one catch: local-in policies have an implicit allow at the bottom (opposite of normal firewall policies). So an “allow Canada” rule on its own blocks nothing — anything else just falls through and connects. You need an explicit deny below it.
(Geo-Canada / Geo-Iran are Geography address objects: Policy & Objects → Addresses → Type: Geography.)
Result: with Iran removed from the allow, the client at 203.0.113.20 matches the deny (policy 3) and is dropped. The Local Traffic log shows it clearly — Service IKE, Action deny, Sent/Received 0 bytes, Message “Connection Failed” — and there’s no IKE debug at all, because the packet was discarded before the IKE daemon saw it. Add Iran back to the allow object and the same client sails through.
<!-- img-text:25 -->
GUI screenshot (FortiWiFi-40F, VDOM: Lab-VDOM1): Log & Report > Local Traffic, source Memory, 1 - 95 / 95 entries.

| Date/Time | Source | Destination | Application Name |
|---|---|---|---|
| 2026/11/13 04:31:42 | 203.0.113.24 | 203.0.113.14 | tcp/19919 |
| 2026/11/13 04:31:42 | 203.0.113.25 | 203.0.113.14 | tcp/4200 |
| 2026/11/13 04:31:41 | 203.0.113.26 | 203.0.113.14 | tcp/63274 |
| 2026/11/13 04:31:32 (selected) | 203.0.113.20 | 203.0.113.14 | IPSec |
| 2026/11/13 04:31:29 | 203.0.113.20 | 203.0.113.14 | IPSec |
| 2026/11/13 04:31:26 | 203.0.113.20 | 203.0.113.14 | IPSec |
| 2026/11/13 04:31:23 | 203.0.113.20 | 203.0.113.14 | IPSec |
| 2026/11/13 04:31:22 | 203.0.113.27 | 203.0.113.14 | tcp/10004 |
| 2026/11/13 04:31:20 | 203.0.113.28 | 203.0.113.14 | tcp/4636 |
| 2026/11/13 04:31:20 | 203.0.113.20 | 203.0.113.14 | IPSec |
| 2026/11/13 04:31:19 | 203.0.113.29 | 203.0.113.14 | RIP |
| 2026/11/13 04:31:17 | 203.0.113.20 | 203.0.113.14 | IPSec |
| 2026/11/13 04:31:15 | 203.0.113.30 | 203.0.113.14 | X-WINDOWS |
| 2026/11/13 04:31:10 | 203.0.113.31 | 203.0.113.14 | tcp/12291 |
| 2026/11/13 04:31:09 | 203.0.113.32 | 203.0.113.14 | tcp/1443 |

Log Details panel for the selected entry:
- Received Packets: 0; Sent Bytes: 0 B; Sent Packets: 0; Message: Connection Failed
- Action: deny; Threat: 262,144; Policy ID: 3; Policy UUID: bae0eb40-d62d-51f1-2d01-8a051bd95664; Policy Type: Local IPv4
- Security: Level notice; Threat Level Low; Threat Score 5
- Other: Log event original timestamp (us): 1794573092269505000
<!-- /img-text:25 -->
Remote gateway matching for a rule tied to one tunnel at IKE_AUTH; use a local-in policy for a box-wide location gate that drops unwanted sources before IKE even starts. It’s earlier, cheaper, and covers every tunnel on the interface.
Three switches, all required — and the third is the one everyone misses:
Global per-policy logging (in the VDOM, CLI):
(Run it inside the VDOM, not config global — it’s a per-VDOM setting. Until this is on, the logtraffic option below won’t even appear on the policy.)
- Logging on each local-in policy:
Enable local traffic in the log device filter (the missing link):
(On the 40F logs go to memory; this filter was defaulting to disable, so nothing was written no matter what the policy said. Use log disk filter as well if you log to disk.)
View them: Log & Report → Local Traffic (source = Memory). Allowed connections log under the accept policy, blocked ones under the deny — each entry shows the matching Policy ID and action.
Test 6
A dialup IPsec tunnel doesn’t come up just because the crypto and identity are correct — the FortiGate also requires that the tunnel interface be used by at least one firewall policy. If nothing references the tunnel interface, there’s nowhere for the decrypted traffic to go, so the FortiGate refuses the connection outright. This test shows exactly that.
With everything else valid (PSK, IKEv2, peer ID 28 → IPSec-RA), but no firewall policy using IPSec-RA as an interface, the connection dies at re-validate gw ID:
SA_INIT provisionally matched IPSec-Tunnel2, the peer ID 28 correctly resolved the client to IPSec-RA, and then the gateway checked IPSec-RA for a firewall policy — found none — and rejected with ignoring request, no policy configured. Authentication never even ran; the client just retransmits and times out (invalid IKE request SPI).
The key point: the tunnel interface must appear in a firewall policy (as the source interface) for the tunnel to establish. A dialup tunnel with no policy is treated as unusable and dropped at validation — the error names the exact cause, no policy configured, so it’s easy to spot once you know to look for it.
<!-- img-text:26 -->
GUI screenshot (FortiWiFi-40F, v7.6.8): Policy & Objects > Firewall Policy > Edit Policy.
- ID: 2; Name: Permit-VPN-To-Inside; Schedule: always; Action: ACCEPT
- Incoming interface: IPSec-Tunnel2, IPSec-RA
- Outgoing interface: user1-Inside-28
- Source: VPN-Range; Negate source: off
- User/group: user2-eap, user1-eap
- (Destination row cut off at the bottom)
<!-- /img-text:26 -->
Test 7
The Accepted peer ID field has three settings. Any peer ID takes whatever Local ID a client presents; Specific peer ID accepts exactly one fixed value. The third, Peer ID from dialup group, sits between them: the tunnel accepts any Local ID that is a member of a named group. It is the way to let a defined set of peer IDs share a single dialup tunnel, without opening it to all of them and without building a separate tunnel per user.
<!-- img-text:27 -->
GUI screenshot: Edit VPN Tunnel > Tunnel Settings > Authentication.
- Method: Pre-shared Key; IKE: Version 2
- Accepted peer ID: Peer ID from dialup group; User group: VPN-IKE-Peers
- Remote gateway matching: Any
- EAP: enabled, EAP identity request
- Network overlay: off
- User group: Inherit from policy
- Phase 1 proposal: AES128GCM - PRFSHA256; AES256 - SHA256
<!-- /img-text:27 -->
IPSec-RA with Accepted peer ID = Peer ID from dialup group, pointing at the group VPN-IKE-Peers. The EAP user group below is still Inherit from policy.
Here the tunnel points its Accepted peer ID at VPN-IKE-Peers. The members of that group are local users named 14, 15, 16, 17 — and those member names are the peer IDs the tunnel will accept. A client sending Local ID 14 or 15 is let through; any other Local ID is rejected before the handshake goes further.
<!-- img-text:28 -->
GUI screenshot: Edit User Group.
- Name: VPN-IKE-Peers
- Type: Firewall
- Members: 14, 15, 16, 17
<!-- /img-text:28 -->
The VPN-IKE-Peers group — a Firewall user group whose members (14, 15, 16, 17) are the accepted peer IDs.
<!-- img-text:29 -->
GUI screenshot: Edit User.
- Username: 14 (Change Password button)
- User Account Status: Enabled
- User Type: Local User
- User Group: enabled, VPN-IKE-Peers
- Two-factor Authentication: off
<!-- /img-text:29 -->
Each member is an ordinary local user whose username is the peer-ID value. Here user “14” belongs to VPN-IKE-Peers.
2. Two groups doing two different jobs
The important thing to understand is that this peer-ID group does not authenticate anyone. It only filters the IKE identity — the IDi the client sends. There are now two separate group fields in the Authentication section, and they do completely different things.
The group under Accepted peer ID (VPN-IKE-Peers) is the peer-ID filter. Its member names are simply the Local IDs the tunnel will accept — an identity gate at the IKE layer, nothing more. It never checks a password. The User group toggle below it, left on Inherit from policy, is the EAP authentication: the username and password the client actually logs in with are checked here, against the EAP user group carried by the firewall policy (the real VPN accounts, such as user1-eap and user2-eap).
So a client on this tunnel passes through two gates in order. First the peer-ID check: is the client's Local ID one of 14/15/16/17? If not, it is rejected. Then the EAP login: the client authenticates with a real username and password from the EAP group, and that is what proves who it is. The members of VPN-IKE-Peers are peer-ID entries, not login accounts — a Local ID on the list gets a client to the door, but only valid EAP credentials get it in.
3. What the test showed
Connecting with Local ID 14, the debug shows the peer ID accepted and the login completing normally:
received peer identifier FQDN '14'
re-validate gw ID
gw validation OK                         (peer ID 14 accepted)
responder preparing EAP identity request
EAP user "user1-eap" ... FNBAM_SUCCESS
authenticated group 'user1-eap' ... tunnel up
The peer-ID group placed the client on the tunnel, and EAP then authenticated the real user. Both gates did their part. The second user, however, did not get this far — and the way it failed is worth a section of its own, because the symptom was misleading.
4. A wrong pre-shared key that looked like an EAP failure
The second client always died at the same point. The peer ID was accepted, the gateway sent the EAP identity request, and then the client fell silent until the negotiation timed out:
received peer identifier FQDN '15'
gw validation OK                         (peer ID accepted)
responder preparing EAP identity request
sent IKE msg (AUTH_RESPONSE)             (gateway asks 'who are you?')
negotiation timeout, deleting            (client never answers)
Negotiate SA Error: ike negotiation timeout
On the surface this looks like an EAP or password problem, but the gateway never logged a bad password, never rejected the peer ID, and never printed an FNBAM line — the client simply stopped responding. Swapping the client profiles proved it was not the FortiGate: the working profile connected with any Local ID or username, and the failing profile failed with any Local ID or username. The fault lived in one client profile, and the cause was its pre-shared key — it carried the PSK of the second tunnel (IPSec-Tunnel2) while the connection was matching IPSec-RA.
Why a wrong PSK produces a silent timeout instead of a key error. In IKEv2 with pre-shared key plus EAP, the two sides do not authenticate at the same moment. The gateway authenticates itself first: its opening IKE_AUTH response carries an AUTH payload computed with the tunnel's PSK. The client verifies that payload with its own configured PSK before it will go any further. When the two keys do not match, the client cannot verify the gateway, so it quietly drops the exchange and sends nothing back. The gateway has no way to know it was rejected — from its side the peer has simply gone quiet — so it reports a negotiation timeout. The PSK check happens before EAP, which is exactly why EAP never started and why the error reads as a timeout rather than a key mismatch.
With the correct PSK set on the client, the same handshake runs straight through — the client can now verify the gateway, so it proceeds to EAP and logs in:
received peer identifier FQDN '14'
gw validation OK
responder preparing EAP identity request
-> client replies: 'user2-eap'
EAP user "user2-eap" ... FNBAM_CHALLENGED ... authenticated ... tunnel up
Two points come out of this. The pre-shared key is per-tunnel, and the client must carry the PSK of the tunnel it actually matches; pointing it at the wrong tunnel's key breaks the connection even when the Local ID, the user account, and the crypto are all correct. And a client that goes silent right after the gateway's EAP identity request, with no FNBAM line and no peer-ID rejection in the log, is the signature of a PSK mismatch rather than an EAP problem — because EAP cannot begin until the client has first verified the gateway, and it cannot do that with the wrong key.

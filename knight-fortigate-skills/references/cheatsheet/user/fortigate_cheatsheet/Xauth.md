---
topic: "Xauth"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# Xauth

Extended Authentication (XAuth)
🔸 What is XAuth?
XAuth (Extended Authentication) is an additional username + password verification step added after Phase 1 of IKE negotiation.
Think of it like:
🔐 Phase 1 completes — encryption and tunnel are established
🧑‍💻 Now the user still has to log in with a credential (username/password)
🎯 Why Use XAuth?
XAuth:
Adds strong user-level authentication on top of the tunnel
Ensures that only authorized users (not just authorized devices) can access the VPN
Is required by FortiClient IPsec, third-party clients, and dialup FortiGates when acting as a client
🧭 Modes of XAuth (Two Perspectives)
1. Server Side (Dial-up Server / VPN Gateway)
When FortiGate acts as the server, it prompts incoming clients for credentials.
🔧 Options:
Enable XAuth
Choose authentication method:
PAP server – Password Authentication Protocol
CHAP server – Challenge Handshake Authentication Protocol
Auto server – Auto-detect
👥 User group:
You can either:
Inherit from policy: Use the group tied to the firewall policy
Specify: Manually select a local or remote user group (e.g., "Training")
✅ Use Case: You configure this on the HQ FortiGate when FortiClients or remote offices initiate the connection. Each connecting user must belong to a valid group and pass authentication.
2. Client Side (FortiClient / Dialup FortiGate)
When FortiGate or FortiClient acts as the client, it must send username and password.
🔧 Options:
```
Enable XAuth
```
Fill in Username and Password
✅ Use Case: Remote FortiGate (with dynamic IP) or FortiClient initiates the tunnel and must authenticate with HQ. The credentials here must match a user in the allowed group on the server side.
🧪 Practical Example
Imagine this setup:
HQ FortiGate → static IP → acts as dial-up server
Remote FortiClient → dynamic IP → acts as dial-up client
You enable:
On HQ FortiGate: XAuth Server, User Group = VPN_Users
On FortiClient: Username = user2, Password = <password>
🔐 Result:
FortiClient authenticates after the tunnel is up, using credentials from the VPN_Users group.

---
topic: "SSL VPN TIMEOUT"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# SSL VPN TIMEOUT

Understand Why SSL VPN Timers Are Important
Timers are critical when SSL VPN users connect over high-latency networks (e.g., satellite, mobile networks). If the FortiGate device doesn't receive certain signals within expected timeframes, it may disconnect the session.
There are two main user experience timers discussed here:
DTLS Hello Timeout
Purpose: Used in DTLS sessions to determine if the session should continue waiting.
Default: 10 seconds
CLI Range: 10–60 seconds
CLI Command:
```
set dtls-hello-timeout <10-60>
```
Login Timeout
Purpose: How long the system waits for a login attempt to complete before timing out.
Default: 30 seconds
CLI Range: 10–180 seconds
CLI Command:
Configure Header and Body Timeouts to Prevent DoS Attacks:
o protect against Denial of Service (DoS) attacks like Slowloris, FortiGate allows you to set timeouts for receiving HTTP request headers and bodies. These settings help prevent malicious clients from keeping connections open indefinitely by sending data very slowly.
HTTP Request Header Timeout: Specifies the maximum time (in seconds) the system will wait to receive the complete HTTP request header. If the header isn't received within this time, the connection is terminated.​
HTTP Request Body Timeout: Specifies the maximum time (in seconds) the system will wait to receive the complete HTTP request body after the header has been received. If the body isn't received within this time, the connection is terminated.​
Default Values:
http-request-header-timeout: 20 seconds
http-request-body-timeout: 20 seconds
CLI Configuration:
To configure these settings, use the following commands:
```
config vpn ssl settings
    set http-request-header-timeout <1-60>
    set http-request-body-timeout <1-60>
end
```
Replace <1-60> with the desired timeout value in seconds.​
Example:
To set both timeouts to 30 seconds
```
config vpn ssl settings
    set http-request-header-timeout 30
    set http-request-body-timeout 30
end
```

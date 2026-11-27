---
topic: "HSTS"
fortios: [unknown]
models: [all]
source: "author's cheat sheet"
priority: user (wins over vendor docs; report disagreements)
images: 0
images_to_transcribe: 0
verified: no
---

# HSTS

What is HSTS?
HSTS (HTTP Strict Transport Security) is an HTTP header that forces browsers to always use HTTPS when connecting to a website, even if the user tries to go to the HTTP version.
Example HSTS header:
Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
Once a browser sees this header from a site, it remembers it — and refuses to connect over plain HTTP in the future.
🔍 Why it matters in Fortinet SSL Full Inspection:
When Full SSL Inspection is enabled on FortiGate:
FortiGate acts as a proxy, decrypting and re-encrypting HTTPS traffic between the client and the server.
This works only if the client trusts FortiGate's certificate.
Now here's where HSTS can break things:
🧨 Problem:
If a client previously visited a site with HSTS enabled, it expects a valid certificate for that site.
If the FortiGate certificate is not trusted by the client (e.g., no CA import), the browser will block the connection outright.
The user cannot bypass the certificate warning — even manually.
✅ Solution:
Make sure FortiGate's SSL inspection certificate is installed and trusted on all client devices.
Avoid doing Full Inspection for sites that use HSTS, or configure a SSL inspection exemption policy for known HSTS domains.

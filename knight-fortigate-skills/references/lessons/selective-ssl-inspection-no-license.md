---
name: selective-ssl-inspection-no-license
topic: SSL deep inspection that skips popular sites, on a FortiGate without FortiGuard web filter, AV or IPS licenses
triggers: ssl inspection, deep inspection, reputable websites, allowlist, exempt, ssl-exempt, sslaction, no license, popular sites
models: [40F]
fortios: [7.6]
status: field-tested
added: 2026-11-26
source: field test on FortiWiFi-40F FortiOS 7.6.8 (VDOM AI, inside to internet); best-practices 7.6.0 p28-30; admin-guide 7.6.8 p2622-2625
---
## Rule
For "inspect unknown or low-reputation sites, skip popular ones": use a deep-inspection profile with `allowlist enable` (Reputable websites)
plus explicit exemptions (wildcard FQDN, FQDN address) for named sites. Say clearly that without AV, IPS and web filter licenses the decrypted
traffic is only scanned by what is licensed (here Application Control), so the security value is limited.

## Why
User goal: no decryption for sites like cisco, redhat, yahoo and other popular sites, decryption for the rest.
Claude first said it could not tell whether `allowlist` works without a license. Field test answered it.

## How to apply
1. Check the licenses first (`monitor_license_status`): `web_filtering`, `antivirus`, `ips`, `appctrl`, `trusted_cert_db`.
2. Profile (flow mode only; 40F has no proxy-based inspection): `https` status `deep-inspection` on 443, `encrypted-client-hello block`, `allowlist enable`,
   `ssl-exemption-log enable`, CA `Fortinet_CA_SSL`; other protocols disabled unless asked.
3. Exemptions: wildcard FQDN objects (`*.cisco.com`) in a group; apex domains (`cisco.com`) are INVALID as wildcard-fqdn, use FQDN address objects
   (`type address` entries in `ssl-exempt`). REST path for wildcard objects: `firewall.wildcard-fqdn/custom` and `.../group`.
4. The policy needs `utm-status enable`, the SSL profile AND at least one security profile (here application list `g-default`, the real name has the `g-` prefix).
5. Client side (user does it, say it first): install `Fortinet_CA_SSL` in the Windows Trusted Root store; never `Fortinet_CA_Untrusted`;
   Firefox has its own store.

## Fallback / when the rule does NOT apply
Category exemptions (Finance and Banking id 31, Health id 33) need FortiGuard ratings; with no web filter license they are NOT confirmed to work:
tell the user banking sites may be decrypted and offer explicit FQDN exemptions.

## Verify
Traffic log field `sslaction`: `exempt-allowlist` (Reputable list), `exempt-addr` (address/FQDN exemption). Browser certificate on a non-popular site must be signed by the Fortinet CA.
Test with QUIC disabled in the browser (QUIC is UDP 443 and shows up as `udp/443`); most popular sites went over QUIC and were logged as exempt.

## Sources and open questions
Field result 2026-11-26: with `web_filtering` unlicensed, `allowlist enable` still produced `sslaction=exempt-allowlist` (Fastly, Microsoft, Google IPs).
Probably uses the licensed `trusted_cert_db` (not verified). Still open: whether category exemptions (31, 33) work without the web filter license;
which `sslaction` value a decrypted session shows.

Note 2026-11-26 (answer to the last point): the user browsed two small personal sites and the browser showed the Fortinet-signed certificate (decrypted).
In the traffic log those sessions had NO `sslaction` and the application was `HTTP.BROWSER_Chrome` (HTTP seen inside TLS), while exempt sessions showed
`sslaction=exempt-allowlist` and the application `HTTPS.BROWSER` (only TLS seen). So: no `sslaction` plus an `HTTP.*` application on port 443 = decrypted.
There is no explicit "deep-inspection" value in `sslaction` on this version.

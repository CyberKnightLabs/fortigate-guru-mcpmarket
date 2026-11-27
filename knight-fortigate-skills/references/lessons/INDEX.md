# Lessons (user experience rules)

Short rules the user has learned in real labs/production. They choose DEFAULTS between valid options; they are not vendor facts.
Read this index at the start of every design and config task, open the matching lesson files, apply them, and say
`[LESSON <name>]` where one changed the choice. Facts inside a lesson still carry their own `[REF ...]` tags.

Priority: live device > user cheat sheets and lessons > vendor docs for the device's version > official web > own reasoning.
If a lesson conflicts with the device (model lacks the feature, port in use), the device wins: say so and use the lesson's fallback.

## Index
| Lesson | Open when | One-line rule |
|---|---|---|
| [inter-vdom-link-prefer-npu](inter-vdom-link-prefer-npu.md) | connecting two VDOMs, VDOM to internet via root | NPU VDOM link first (VLAN pairs for more VDOMs); software `vdom-link ethernet` only as fallback |
| [emac-vlan-and-shared-ports](emac-vlan-and-shared-ports.md) | a port may be used by another VDOM, same VLAN in two VDOMs | do not move the physical port; VLAN subinterface per VDOM; EMAC VLAN when the same segment is needed twice |
| [remote-access-vpn-questions-first](remote-access-vpn-questions-first.md) | any client/remote-access VPN request | ask first: full vs split tunnel, policy method (address vs user/group, always offer user-based), client, auth, resources |
| [ikev2-multiple-dialup-tunnels](ikev2-multiple-dialup-tunnels.md) | several dialup tunnels on one interface, per-country or per-group tunnels | no tunnel may accept "any" peer ID; explicit Local ID per tunnel; same proposals; first tunnel is picked at SA_INIT |
| [selective-ssl-inspection-no-license](selective-ssl-inspection-no-license.md) | SSL deep inspection with exemptions, 40F or any box without web filter/AV/IPS licenses | `allowlist enable` plus FQDN exemptions; apex domains need FQDN address objects; check licenses first; client must trust the CA |
| [fortigate-mcp-tool-quirks](fortigate-mcp-tool-quirks.md) | any MCP tool error (404, 424, 400, params), ping or session list, REST path, clearing a field | list of broken calls and the workaround for each |
| [vpn-crypto-defaults](vpn-crypto-defaults.md) | choosing IPsec phase 1/2 proposals, DH groups, PFS | AES-GCM first, SHA-256+ CBC fallback, no SHA1/MD5/DES/3DES, DH 20/21, keep one overlap with the peer |
| [same-vlan-on-two-ports-l2-loop](same-vlan-on-two-ports-l2-loop.md) | two FW ports trunked to two switches | same VLAN on both ports = loop; split VLANs per port or use redundancy |

## Adding a lesson (automatic at the end of every task; also when the user says "add this experience / lesson to the skill", or corrects a design choice)
Claude does this on its own after each task (SKILL.md 2d "Auto-capture"): new reusable knowledge becomes a lesson or a dated note, and the final answer names the file.
1. Copy `_TEMPLATE.md` to `<slug>.md` (kebab-case, same as `name:`). Fill every section; keep it to one page.
2. State the rule as a default plus its fallback. Put the mistake or correction under "Why", with the date.
3. Mark `status`: `field-tested` (worked on a device), `partly-verified`, or `unverified`. Add `[REF ...]` only for facts you found
   in cheat sheets/docs (search first: `search_docs.py "<terms>" --book cheatsheet`).
4. No secrets, no customer names. Lab IPs only if they are needed to understand the rule.
5. Add one row to the table above. Tell the user the file path. Never delete or rewrite an existing lesson without the user's yes;
   a changed rule becomes a new dated note in that lesson.

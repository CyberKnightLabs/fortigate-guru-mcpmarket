---
name: fortigate-mcp-tool-quirks
topic: Known quirks and limits of the fortigate-* MCP tools (what fails, what to use instead)
triggers: mcp tool error, 404, 424, 400, cmdb_get params, log_get, ping, session list, diag_command allowlist, cmdb_patch clear field, rest path
models: [all]
fortios: [7.6]
status: field-tested
added: 2026-11-26
source: field use on FortiWiFi-40F FortiOS 7.6.8 through the fortigate-Forti-40F MCP server
---
## Rule
Before blaming the device, check this list. Use the workaround; do not retry the same failing call.

## Quirks and workarounds
| Tool or call | What happens | Use instead |
|---|---|---|
| `monitor_network_ping` | HTTP 404 (`diag-icmp-ping` missing on 7.6.8) | `diag_command` with `execute ping <ip>` in the right VDOM |
| `monitor_firewall_session_list` | HTTP 404 | `diag_command` `diagnose sys session list \| grep <ip>`; offload lines: `grep "npu info"` |
| `monitor_firewall_policy_stats` | HTTP 424 | read hit counts from traffic logs (`log_traffic_forward`) or the policy list |
| `diag_command` | read-only allowlist (get, diagnose sys session list, diagnose vpn ..., execute ping); `diagnose ip address list` is refused; device `grep` has no `-E` (only -i -n -v -f -c -A -B -C) | one pattern per `grep`, or filter on the Mac with `jq` after the tool saves a large result |
| `cmdb_get` with `params` | schema says string, tool then says "must be a JSON object": unusable | read the full object, or use typed list tools, then filter with `jq` |
| `log_get` with `extra_params` | validation or attribute error | use the typed log tools (`log_traffic_forward`, `log_event_vpn`, `log_event_user`) with their own filters |
| `cmdb_list` with `format_fields` | returned empty objects | read the full list, filter with `jq` from the saved file |
| `cmdb_patch` to clear a field (`""`) | reports `not_applied` (e.g. `peerid`) | change the controlling field instead (`peertype any`), or clear it in GUI/CLI (`unset`) |
| `cmdb_patch` on `vip` `portforward disable` | `extport`/`mappedport` reset to defaults (reported as unexpected change) | expected, not an error |
| REST path with dots | `config firewall wildcard-fqdn custom` is `firewall.wildcard-fqdn/custom` (the slash form returns 400) | write `a.b/c` for `config a b c` and check with `cmdb_schema` first |
| `wildcard-fqdn` object | apex domain (`cisco.com`) is invalid | FQDN address object for the apex, wildcard (`*.cisco.com`) for subdomains |
| Big results | tool saves them to a file and returns only the path | read it with `jq`; never paste secrets |
| `monitor_system_config_backup` | blocked by the guard hook (returns secrets into the chat) | see guardrails D |

## Fallback / when the rule does NOT apply
A newer server build may fix a quirk: if a call that is listed as broken works, trust the device and add a dated note here.

## Verify
After a workaround, read the result back with a second method (log line, `cmdb_exists`, a session listing).

## Sources and open questions
All entries seen live on 2026-11-26. Open: whether the `params` and `extra_params` errors are the MCP server or the model-side schema.

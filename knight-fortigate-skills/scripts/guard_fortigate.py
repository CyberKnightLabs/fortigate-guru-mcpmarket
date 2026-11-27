#!/usr/bin/env python3
"""PreToolUse hook: guard FortiGate MCP calls (Claude Code hook, reads the event JSON on stdin).

Decisions:
  deny  (exit 2)  - secrets in a payload, certificate/private-key import, config backup into chat,
                    deleting admin/API users
  ask   (JSON)    - writes to management/traffic-sensitive areas, deletes, monitor actions, POST service calls:
                    Claude Code asks the user to approve this exact call
  allow (exit 0)  - reads, dry runs, other writes (the skill still requires backup, approval and verify)
It is a safety net next to the skill's guardrails and the permission deny/ask lists.
"""
import json
import re
import sys

try:
    event = json.load(sys.stdin)
except Exception:
    sys.exit(0)

tool = event.get("tool_name", "")
# MCP tool names are mcp__<server>__<tool>. Guard every server whose name contains "fortigate"
# (fortigate-Forti-60E, knight-fortigate-multi-device, my_fortigate, ...), whatever the user named it.
_parts = tool.split("__")
_server = _parts[1].lower() if len(_parts) >= 3 and _parts[0] == "mcp" else ""
if "fortigate" not in _server:
    sys.exit(0)

name = tool.split("__")[-1]
args = event.get("tool_input", {}) or {}
blob = json.dumps(args).lower()
path = str(args.get("resource_path") or args.get("monitor_path") or args.get("service_path")
           or args.get("log_path") or args.get("path") or "").lower()


def deny(reason):
    print(f"BLOCKED by FortiGate guardrails: {reason}", file=sys.stderr)
    sys.exit(2)


def ask(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": f"FortiGate guardrails: {reason}",
    }}))
    sys.exit(0)


READ_NAMES = {"cmdb_get", "cmdb_list", "cmdb_schema", "cmdb_exists", "device_info", "monitor_get", "log_get",
              "log_search", "api_directory", "cpu_usage", "diag_command", "debug_reset",
              # debug/capture limits (CPU gates, filters, packet caps, cleanup) are enforced inside the MCP server
              "debug_flow", "debug_ike", "debug_application", "packet_capture"}
is_dry_run = (name in ("cmdb_patch", "cmdb_move", "cmdb_clone")
              and args.get("dry_run", True) not in (False, "false", "False", 0))
is_read = (name in READ_NAMES or name.endswith(("_list", "_get", "_status")) or is_dry_run
           or (name == "service_call" and str(args.get("method", "GET")).upper() == "GET"))
is_write = not is_read

# ---- ask: packet payload is user data ----------------------------------------
if name == "packet_capture" and args.get("include_payload") in (True, "true", "True", 1):
    ask("packet capture with payload shows packet contents; confirm the user approved it")

# ---- deny -----------------------------------------------------------------
# D. a config backup returned through the tool would put every secret into the chat
if name == "monitor_system_config_backup" or (name == "monitor_action" and "config/backup" in path):
    deny("config backup through MCP returns secrets into the chat; save it to a file/TFTP/USB "
         "or ask the user to download it in the GUI (System > Configuration > Backup)")

# B. admin/API users are never deleted by Claude
if name in {"system_admin_delete", "user_local_delete"} or (
        name == "cmdb_delete" and re.search(r"system/(admin|api-user)/", path)):
    deny("deleting admin/API/local users is not allowed for Claude; the user does it after two confirmations")

# B. certificates with private keys are user-only
if is_write and (re.search(r"(vpn\.certificate|vpn/certificate|certificate/)", path)
                 or any(k in blob for k in ("private-key", "pkcs12", "\"p12\"", "-----begin"))):
    deny("certificate/private-key import is a user-only action: give the GUI steps "
         "(references/user-actions/ssl-inspection-ca-certificate.md) and use the certificate by name afterwards")

# B. secret values are never typed by Claude
secret_field = re.compile(r'"(psksecret|psksecret-remote|password|passwd|secret|api-key|private-key|community|'
                          r'ppk-secret|auth-pwd|priv-pwd)\\?"\s*:')
if is_write and secret_field.search(blob):
    deny("payload sets a secret field; secrets are entered by the user, never by Claude")

if not is_write:
    sys.exit(0)

# ---- ask ------------------------------------------------------------------
sensitive_path = re.compile(
    r"system/(admin|api-user|accprofile|global|interface|ha|settings|console|sdwan|zone|vdom)"
    r"|router/(static|policy|bgp|ospf|rip|access-list|prefix-list|route-map)"
    r"|firewall/(policy|local-in-policy|central-snat-map|vip|ippool|ssl-ssh-profile)"
    r"|vpn\.ipsec|vpn/ipsec|vpn\.ssl|user/"
)
mgmt_fields = ("allowaccess", "admin-sport", "admin-ssh-port", "admin-https-redirect", "trusthost",
               "admintimeout", "admin-port", "mode\": \"static", "\"ip\":")

if name == "cmdb_move":
    ask(f"reorder {path}: rule order changes what traffic matches; confirm the order plan and approval")
if name == "cmdb_delete" or name.endswith("_delete"):
    ask(f"delete via {name} {path}; major deletions need two separate confirmations")
if name in ("monitor_action", "service_call") or name.startswith("monitor_"):
    ask(f"{name} {path} can change device state")
if any(f in blob for f in mgmt_fields):
    ask("payload changes management-access related settings; confirm the management path check was done")
if sensitive_path.search(path) or re.search(r"^(system_interface|system_admin|system_global|router_|firewall_policy|"
                                            r"vpn_|system_dns|system_ntp)", name):
    ask(f"write to a management/traffic-sensitive area ({name} {path}); confirm backup, diff and approval were done")

sys.exit(0)

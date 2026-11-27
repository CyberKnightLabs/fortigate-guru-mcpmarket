# Technical enforcement

## The safety hook (Claude Code only)

`scripts/guard_fortigate.py` is a PreToolUse hook. It runs before every FortiGate MCP tool call (any MCP server whose name contains "fortigate",
for example `fortigate-Forti-60E` or `knight-fortigate-multi-device`, whatever you named your devices). It **blocks** secrets in a payload, certificate/private-key import, a config backup into
the chat and deleting admin or API users, and it **asks you to approve** deletes, management and traffic-sensitive changes, monitor actions and
POST service calls. Reads and ordinary writes pass (the skill still requires backup, approval and verify).

**Nothing installs the hook by itself.** Until you install it, only the written rules in `SKILL.md` and `guardrails.md` apply. Install it with:

```bash
python3 scripts/install_hook.py --install                # all projects: ~/.claude/settings.json
python3 scripts/install_hook.py --install --project DIR  # or one project only: DIR/.claude/settings.json
python3 scripts/install_hook.py --status                 # check where it is installed
python3 scripts/install_hook.py --remove                 # take it out again
```

(Windows: `py -3 scripts\install_hook.py ...`.) The script keeps your other settings, backs the file up to `settings.json.bak-fortigate`, and works for any
device or server name. Start a NEW Claude session afterwards. If you move the skill folder, run `--install` again. Claude offers this once, after the
first-use setup, and installs it only after you say yes.

What the script adds (you can also paste it into a settings file yourself; use the absolute path of `guard_fortigate.py`):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "mcp__.*[Ff]orti[Gg]ate.*",
        "hooks": [{ "type": "command", "command": "python3 /ABSOLUTE/PATH/TO/knight-fortigate-skills/scripts/guard_fortigate.py" }]
      }
    ]
  }
}
```

Optional extra fence: permission `deny`/`ask` lists in the same settings file, named `mcp__<your-server-name>__<tool>` (use the server names your tool
shows). Good deny candidates: `system_admin_delete`, `user_local_delete`, `cmdb_delete`, `service_call`; good ask candidates: every `*_create`, `*_update`,
`*_move`, `monitor_action`. The hook is the safety net; deny/ask lists are the first fence. Generic tools (`cmdb_*`, `service_call`, `monitor_action`) can
touch anything, so the hook inspects their `path` and payload.

## Recommended architecture (outside the skill; the skill cannot enforce these, it can only check and advise)

The skill's rules guide Claude. Real protection comes from the systems around it:

1. **Least-privilege write account.** The user chose to let the skill configure devices, so the MCP account has write
   rights. Keep them as narrow as the tasks allow: a dedicated API user with an admin profile limited to the needed
   areas and VDOMs (not super_admin), Trusted Hosts set, token stored outside the chat. Optional stronger setup: a
   read-only account for the AI plus a separate execution service that holds the write credentials.
2. **Enforce on the server.** The execution service (or MCP server) checks every write: requester, device serial / HA cluster,
   environment, VDOM, operation and fields. Expose specific operations only; no arbitrary CLI, raw REST or scripts.
3. **Protect the management connection.** Dedicated service accounts, least-privilege admin profiles, Trusted Hosts limited
   to the execution service, verified TLS for the API. Keep an independent break-glass account and recovery path.
4. **Secrets stay out of the model.** Rotation is done inside the execution service with values from or into a vault; tool
   output returned to the model is redacted (including `ENC` values in config exports).
5. **Approval workflow.** Approvals bound to device, VDOM, diff and config revision, with requester, approver and expiry;
   two confirmations for major deletions.
6. **Blast radius and audit.** One write workflow per device/cluster, change caps, progressive rollout, audit trail
   (who, what, redacted diff, results, rollback).
7. **Kill switch.** An operator can disable all writes at the execution service even when the AI or MCP is unavailable.

What the skill does with this: on first use with a device, check (read-only) the MCP account's admin profile and Trusted
Hosts and tell the user if it is super_admin, has rights beyond the tasks, or has no Trusted Hosts; suggest the items
above that are missing. Writes themselves are allowed (guardrails A) and always go through backup, approval, verify.

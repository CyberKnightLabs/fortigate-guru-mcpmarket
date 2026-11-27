# Workflow: build or change configuration

1. Run the hardware and version gate (SKILL.md section 1, `workflow-version-select.md`) and guardrails C (management path).
   On first use of a device, check the MCP account's rights (guardrails A).
2. Clarify the goal in one sentence plus constraints (source/dest, services, schedule, users, logging, UTM). Ask only what is missing.
3. Feature support for this model + version: `version_support.py <model>` output, `feature-platform-matrix`, Release Notes special notices.
   If the feature is missing or removed on this model/version, say so before designing and offer the supported alternative.
3b. Read `references/lessons/INDEX.md`; apply matching lessons to the plan (e.g. which inter-VDOM link, shared ports, VLAN placement)
   and search `--book cheatsheet` for the topic BEFORE choosing objects or interfaces (SKILL.md 2b, 2d).
3c. MANDATORY: search `--book best-practices` for the topic and write the `Best-practice check:` line (SKILL.md 2e) before drafting config.
4. Read current state first (read-only, redacted): objects, policies, routes, interfaces the change touches; rule order;
   which other policies share the objects. Capture prior values for rollback.
5. Guardrails C and E: does any step touch management access (list in C.3) or traffic (E)? If yes, flag HIGH RISK,
   show the impact, and hold if uncertain. Managed by FortiManager? Say so (change should go through FortiManager).
6. Sources (SKILL.md section 2): concepts -> study guides, then own reasoning (no warning). FortiOS-specific -> cheat sheet
   -> books for `--version <device version>` (`cli`, `admin-guide`, `best-practices`) -> official Fortinet sites -> own reasoning
   with the warning. Apply best-practice recommendations or say why not.
7. Draft the config; tag every line. Run `check_cli.py <file> --version <device version>`; fix every `[NOT FOUND]`/`[BAD VALUE]`
   and re-run until clean, or keep the line `[UNVERIFIED]` with the reason. Confirm critical fields on the device -> `[DEVICE]`.
8. Present with the output contract (SKILL.md section 4 step 3) AND the plan list: "What I will do", numbered, one very simple sentence plus the
   effect per step (guardrails E). No push yet. Major deletion -> two confirmations.
9. After the user's yes to this exact diff: re-read the affected config (changed -> ask again), do the backup step of guardrails D
   (warn that no backup exists, offer one, take it without the content entering the chat, or log that the user skipped it), then push one
   step at a time and ask for approval before each step (guardrails E).
10. VERIFY (guardrails F, mandatory): read back config and rule order; positive and negative traffic tests (e.g. policy/route
    lookup, `diagnose debug flow` with a filter); HA sync; fresh management login. Report results; failed or uncertain -> stop,
    offer rollback from the backup / prior values.
11. Log the change: requester, approval, device, VDOM, redacted diff, backup file, verification results, rollback if any.
12. **Auto-capture lessons** (SKILL.md 2d): write down anything new and reusable learned during this task (what worked, what failed and why, limits found)
    as a lesson or a dated note, and name the file in the final answer.

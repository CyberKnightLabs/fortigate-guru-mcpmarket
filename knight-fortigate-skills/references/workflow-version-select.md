# Workflow: which FortiOS version fits this hardware (run at the start of every device task)

Goal: know, before any advice or config, which FortiOS 7.x/8.x versions the connected hardware supports,
which version it runs now, and which features that model/version combination does NOT have.

1. Read the device (read-only, via its MCP server): `system_status` -> model, serial-derived platform, FortiOS version and build.
   Never trust an MCP server's description text for the version; use the live value.
2. Run `python3 scripts/version_support.py <model>`. It reports, for every Release Notes in the skill,
   whether the exact model is in "Supported models", plus the Feature/Platform Matrix entry for its series.
3. Decide and state, with citations:
   - Running version supported by the docs? (exact model listed in that version's Release Notes)
   - Highest version in the skill that still lists the model -> upgrade ceiling known from docs.
   - Versions where the model is NOT listed -> "this model is not supported on <version>" `[REF release-notes <v>]`.
   - Versions with no Release Notes in the skill (today: 7.0, 7.2, 7.4) -> "not verified: Release Notes for <v> are not in the skill".
     Do not guess; you may check docs.fortinet.com (step 4 of the source order) and cite it as `[WEB <url>]`.
   - Sources disagree (e.g. FG-60E: listed in the 7.6.4 Feature/Platform Matrix, missing from 7.6.6/7.6.8/8.0.2 Supported models)
     -> report both and treat as unresolved; the device's real version decides what applies today.
4. Feature limits for this model: from `feature-platform-matrix/<v>/by-model.md` and Release Notes "Special notices"
   (e.g. 2 GB RAM models: most proxy features removed; Agentless/SSL VPN removed on some models).
   If the user asks for a feature the model/version does not support, say so first and offer the supported alternative
   (e.g. SSL VPN -> IPsec dial-up: `sslvpn-to-ipsec-migration`).
5. Pick the documentation version for the rest of the task = the device's major.minor (`--version 7.6`).
   Use a higher version's docs only for upgrade planning, and say so.
6. Upgrade advice: never recommend a version the docs do not list for the exact model. Check
   `release-notes/<v>/04_Upgrade_information/` (upgrade path, downgrade limits) before any upgrade plan.
   Firmware upgrades are guardrail E (explicit confirmation) and need a backup (guardrail D).

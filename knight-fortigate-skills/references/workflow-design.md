# Workflow: design (new deployment, redesign, "what is the right way to...")

1. Gate (model, version, licenses, HA, VDOMs). Model limits come from `release-notes` (supported models, 2 GB RAM limits) and `hardware-acceleration` (NP/SoC/CP offload).
2. Requirements in one list: sites, users, traffic flows, security level, availability target, management model (standalone, FortiManager, cloud), growth.
2b. Read `references/lessons/INDEX.md` and apply every matching lesson; search `--book cheatsheet` for the topic first (SKILL.md 2b, 2d).
2c. MANDATORY: search `--book best-practices` for the topic, read the matching pages, and write the `Best-practice check:` line in the answer
   (SKILL.md 2e). Do this BEFORE proposing the design, not after.
3. Collect references, in this order:
   - `best-practices` for the area (search `--book best-practices`)
   - `admin-guide` for the feature design and examples
   - `sdwan-*`, `ztna`, `new-features` when the design uses them
   - `release-notes` for removed/limited features on this model/version
   - `hardware-acceleration` when throughput or offload matters
3b. Walk every main traffic flow through `references/packet-flow.md` (section 5 checklist): DNAT -> routing -> policy
   -> UTM -> SNAT -> egress, return path, and which sessions are offloaded. Order-dependent mistakes (policy written for
   the wrong address, missing route to a VIP's mapped IP, SNAT expected before routing) are caught here.
4. Reason about options freely; present 1-3 options with trade-offs. Mark which points come from best practice `[REF best-practices pN]` and which are your judgment.
5. For the chosen option, produce: topology summary, object/policy plan, routing plan, management access plan (OOB/in-band, trusthosts), logging plan, HA plan, rollback/cut-over plan.
6. Hand config generation to `workflow-config.md` (every CLI block goes through `check_cli.py`).
7. **Auto-capture lessons** (SKILL.md 2d): after the design is built or rejected, record new reusable decisions, limits and corrections as lessons.

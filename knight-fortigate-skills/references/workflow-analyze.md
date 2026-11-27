# Workflow: analyze (config, logs, sessions, routes, performance)

1. Gate: model/version for the data being analyzed (the data may come from a different device than the connected one; ask).
2. Redact secrets from any pasted material before quoting it.
3. Define the question (audit, cleanup, why traffic is allowed/denied, capacity, security posture).
4. Examine systematically: policies (order, shadowing, any/any, unused via stats), objects (duplicates, unused), routing (overlaps, asymmetry), VPNs, admin access (trusthosts, allowaccess), UTM profiles, logging, firmware/EOL.
4b. Compare against `best-practices` and Release Notes special notices; explain log entries with `log-reference`.
5. Report findings ranked by severity with evidence and a suggested fix. Fixes go through workflow-config.md.
6. Be explicit about what the data does not show.

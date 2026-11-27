---
name: <short-kebab-case-slug, same as the file name>
topic: <one line>
triggers: <words that should make Claude open this lesson: e.g. inter-vdom, vdom link, npu_vlink>
models: [all]            # or e.g. [40F, 70G]
fortios: [all]           # or e.g. [7.6]
status: field-tested | partly-verified | unverified
added: <YYYY-MM-DD>
source: <user experience in a lab/production session, cheat sheet file, doc page>
---
## Rule
One or two sentences: what to do by default.
If the lesson is a list of QUESTIONS Claude must ask the user before drafting, put them here as a numbered list with a
recommended default for each; Claude asks them in its first message of that task (SKILL.md 2d).

## Why
The reason or the mistake this prevents. What happened when it was not followed.

## How to apply
1. Read-only checks first (what to look at on the device before choosing).
2. The choice and its order of preference.
3. Config pattern (names, order of steps, known traps).

## Fallback / when the rule does NOT apply
Conditions where another option is right, and what to say to the user.

## Verify
How to prove it worked (read-back, test traffic, offload check).

## Sources and open questions
`[REF ...]` for facts. List what is still unverified.

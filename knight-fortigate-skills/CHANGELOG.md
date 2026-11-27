# Changelog

## 0.7.1
- **Fix: the safety hook only guarded MCP servers whose name started with `fortigate-`.** A server named `knight-fortigate-multi-device` (the author's
  own) was not guarded at all. The hook now guards every MCP server whose name contains "fortigate", and `install_hook.py --status` flags an old
  matcher (run `install_hook.py --install` again to update it). `SKILL.md` and `enforcement.md` say the same.

## 0.7
- **Renamed to `knight-fortigate-skills`** (was `fortigate`): the skill name in `SKILL.md`, the install folder
  (`~/.claude/skills/knight-fortigate-skills/`), the slash command (`/knight-fortigate-skills`), the zip name and the GitHub repository.
  The skill still starts by itself whenever you talk about FortiGate. Nothing else changed.
- Upgrading: rename the old folder instead of installing a second copy (your manuals stay), then run `scripts/install_hook.py --install`
  again if you use the safety hook, and start a new session. The README has the exact commands.

## 0.6.1
- **Fix: an interrupted first-use setup is now finished next time.** Before, if the session running the setup was closed (or the computer slept)
  partway through, `fetch_docs.py --auto` treated any installed manual as a finished setup, so the remaining manuals were never installed and
  the setup was never offered again. Now the setup records its target in `.docs-state.json` before downloading and marks it completed at the
  end; `--auto` reports `STATE incomplete` with `MISSING <n> of <m>`, and Claude finishes the rest in the background without asking again.
  Older state files written by the wizard are checked against the full list of manuals.
- **Clearer first use:** before running anything, Claude now gives a short welcome that says what the skill does, the three steps it will take,
  what runs in the background (download from Fortinet's site, PDF reader, conversion), that it takes about 5 to 15 minutes, and that the session
  should stay open. While the install runs, Claude adds a progress line ("Manuals: 23 of 59 done") and says when it is done.
- The install output goes to `.install.log` (ignored by git) so progress can be reported.
- README: a clear note at the top that the first use takes about 5 to 15 minutes and what happens meanwhile, the welcome step in section 2,
  and a troubleshooting entry for a setup that stopped halfway.

## 0.6
- Fortinet manuals are no longer shipped. A guided setup downloads all 59 manuals for FortiOS 7.6 and 8.0 from Fortinet's own public site and converts them on your
  computer (one question, installs in the background; about 4 minutes on a fast connection).
- Automatic updates: a quiet weekly check for new FortiOS patch releases or re-issued manuals; updates in the background or asks once.
- You choose where the manuals are stored (`--dir`, `FORTIGATE_DOCS_DIR`, or the first-use question). The skill folder can have any name and place.
- Preflight check with fixes for macOS, Linux and Windows; Windows fixes for text encoding and the 260-character path limit.
- Works without a shell (tells you the exact command to run in your own terminal) and is written for other agents that read `SKILL.md`.
- Search now ranks the page whose title is the query first (for example `config system interface`).
- New README: quick start from zero, safety and disclaimer, what the setup does on your computer, how to read the answers.
- `SKILL.md` description fixed so strict YAML parsers accept it.
- The safety hook can now be installed: `scripts/install_hook.py` adds, checks (`--status`) or removes it in a Claude Code settings file, and Claude offers it once. The README no longer says it is active by default, and `enforcement.md` no longer contains the author's device names.
- Small fixes: `fetch_docs.py --status` says when nothing is installed, `version_support.py --help` shows the usage, `check_cli.py` tells you to install the manuals when the CLI Reference is missing, and a README cross-reference was corrected.
- The package now includes the author's cheat sheets: 260 field notes and lab guides, redacted (no screenshots, no passwords or encrypted secrets, public IPs, MAC addresses,
  serial numbers, domains and names replaced by examples; transcriptions of Fortinet slides removed), with a search index for `--book cheatsheet`.

## 0.5
- First version with lessons, playbooks, guardrails, the hardware and version gate, and the vendor books.

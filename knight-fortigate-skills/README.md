# Knight FortiGate Skills for Claude

Design, configure, analyze and troubleshoot Fortinet FortiGate firewalls (FortiOS 7.6 and 8.0) with an assistant that checks its answers against
Fortinet's own manuals and never changes a device without showing you the exact change first.
By Ehsan Emad, CyberKnightLabs. `SKILL.md` is what Claude loads; this README is for you.

## Start here

1. **Put the `knight-fortigate-skills` folder where your AI tool looks for skills.** Claude Code: `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`). Exact commands are in "Quick start from zero" below.
2. **Start Claude and talk about FortiGate.** **The first time you use the skill, it goes to Fortinet's own site, downloads the Fortinet manuals
   (59 of them, about 640 MB) and converts them to markdown on your computer.** It asks one question, then does everything in the background
   (section 2). You never have to run anything yourself.
3. **Optional: connect a real firewall** with the author's MCP server (section 3). Without it the skill is an expert advisor; with it, it can read
   the device and apply approved changes one step at a time.

> **The first use takes time: plan about 5 to 15 minutes, once.** That is how long it takes to download about 640 MB of Fortinet
> manuals, install the PDF reader (about 270 MB) and convert every manual into searchable text on your computer (about 4 minutes on a fast
> connection). Claude tells you before it starts what it is going to do, runs it in the background, tells you how far it is while you keep
> working, and tells you when it is done. **Keep the Claude session open until then.** If it is closed or interrupted, Claude finishes the
> remaining manuals the next time you use the skill; nothing is downloaded twice. Until the manuals are installed, answers are marked UNVERIFIED.

| | Manuals installed | No manuals |
|---|---|---|
| **With the MCP server** | Best: verified answers, config checked against the CLI Reference, applied step by step with your approval | Works, but facts are marked UNVERIFIED |
| **Without the MCP server** | Expert advisor with cited answers; you paste the CLI yourself | Advice from the model's own knowledge, marked UNVERIFIED |

**What is in this package and what is not.** In the package: the skill instructions, workflows, troubleshooting playbooks, guardrails, eight starter
lessons, **260 of the author's own cheat sheets and lab guides** (field notes, redacted: no screenshots, no passwords, no real addresses or names) and the scripts.
**Not** in the package: Fortinet's manuals (downloaded on first use, see above), the screenshots of the notes, and Fortinet's training study guides (they are not in
Fortinet's public library, so they are never downloaded).

The skill starts by itself whenever you talk about FortiGate, Fortinet, FortiOS, FortiWiFi, FortiClient VPN, policies, NAT, VIPs, VDOMs, IPsec,
SSL inspection, SD-WAN, HA or UTM, and whenever a FortiGate MCP tool is connected. If it does not start, say "use the knight-fortigate-skills skill".

## Quick start from zero

You need an AI tool that can run skills and commands on your computer. This skill is built and tested for **Claude Code** (Anthropic's coding agent;
the Claude desktop app has it in its Code tab). Install it first by following Anthropic's installation instructions, then:

1. **Unzip the skill into your skills folder** so that `SKILL.md` ends up at `~/.claude/skills/knight-fortigate-skills/SKILL.md`. If the zip you downloaded has another
   name than `knight-fortigate-skills.zip`, use its name.

   macOS and Linux (Terminal):

   ```bash
   mkdir -p ~/.claude/skills && unzip ~/Downloads/knight-fortigate-skills.zip -d ~/.claude/skills
   ```

   Windows 10/11 (PowerShell):

   ```powershell
   New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null; Expand-Archive "$env:USERPROFILE\Downloads\knight-fortigate-skills.zip" -DestinationPath "$env:USERPROFILE\.claude\skills"
   ```

   Check that the file is there: `ls ~/.claude/skills/knight-fortigate-skills/SKILL.md` (Windows: `dir $env:USERPROFILE\.claude\skills\knight-fortigate-skills\SKILL.md`).
   If your computer has no such folder or you prefer another place, see the skills-folder bullets in section 5 and "Where the manuals are stored" in section 1.
2. **Start a NEW Claude session** (close and reopen it). Skills are loaded when a session starts, so a session that was already open will not see it.
3. **Say what you need**, for example: `I need help with my FortiGate`, or type `/knight-fortigate-skills`. Claude loads the skill and starts the first-use setup ("Step 1 of 3"): it checks your computer, asks one question, then downloads the Fortinet manuals from Fortinet's site and converts them.
4. **Answer the one question** (section 2). The manuals install in the background, **which takes about 5 to 15 minutes**; you can keep
   working, and Claude tells you how far it is and when it is done. Keep the session open until then.
5. **Optional:** connect your firewall (section 3).

You know it works when Claude mentions "Step 1 of 3" the first time and later cites its sources, for example `[REF cli 7.6.8 p1639]`.

**Upgrading from 0.6 or older (the skill was called `fortigate`).** Rename the folder instead of installing a second copy, so your manuals stay
and nothing is downloaded again, then point the safety hook at the new place (only if you installed it) and start a new Claude session:

```bash
mv ~/.claude/skills/fortigate ~/.claude/skills/knight-fortigate-skills
python3 ~/.claude/skills/knight-fortigate-skills/scripts/install_hook.py --install
```

Windows (PowerShell): `Rename-Item "$env:USERPROFILE\.claude\skills\fortigate" knight-fortigate-skills`, then
`py -3 "$env:USERPROFILE\.claude\skills\knight-fortigate-skills\scripts\install_hook.py" --install`. Skip the second line if `--status` says the hook is not installed.

## Safety and disclaimer

- **Independent product.** This skill is not made, endorsed or supported by Fortinet. FortiGate, FortiOS, FortiWiFi, FortiClient, FortiManager and FortiAnalyzer
  are trademarks of Fortinet, Inc.; they are used here only to say what the skill works with.
- **Fortinet's manuals are Fortinet's.** They are not part of this package. The setup downloads them, on your computer and for your own use, from
  Fortinet's own public site. Their terms apply to you.
- **AI can be wrong, even with the manuals.** The skill checks CLI against the CLI Reference and marks anything unverified, but you stay responsible
  for every change to your devices. Review each change, test it in a lab first, keep a backup, and never apply something you do not understand.
- **The skill is built to be careful:** it shows each change, its impact and a rollback, asks for your approval per step, never prints secrets and never
  cuts its own management access. Inside Claude Code an optional safety hook also enforces part of this; **it is not installed automatically** (Claude offers it once, or run `python3 scripts/install_hook.py --install`). Without it, and in other tools, only the written rules apply (section 5).
- **No warranty.** The skill is provided as is, without warranty of any kind. See `LICENSE.md`.

## 1. Requirements

You need Python 3.9+, `curl`, internet access to docs.fortinet.com (and to pypi.org the first time, for the PDF reader) and about 1 GB of free
disk while the setup runs. Claude checks all of this first (`fetch_docs.py --check`), tells you exactly what is missing for your system and waits
until you have fixed it. You can run that check yourself at any time; it changes nothing.

| | macOS | Linux | Windows 10/11 |
|---|---|---|---|
| Python 3.9+ | `brew install python` or python.org | `sudo apt install python3 python3-venv python3-pip` (Debian/Ubuntu), `sudo dnf install python3 python3-pip` (Fedora/RHEL) | python.org installer (tick "Add python.exe to PATH") or `winget install Python.Python.3.12`, then open a new terminal |
| curl | built in | `sudo apt install curl` / `sudo dnf install curl` | built in (`curl.exe` in `C:\Windows\System32`); otherwise `winget install cURL.cURL` |
| Command to run a script | `python3 scripts/fetch_docs.py` | `python3 scripts/fetch_docs.py` | `py -3 scripts\fetch_docs.py` |
| PDF reader (PyMuPDF) | installed by the setup into `.venv/` | same; on Debian/Ubuntu `python3-venv` must be installed | same |

The skill folder can have any name and be anywhere you can write to. Scripts find the folder from their own location,
and `fetch_docs.py` writes the folder and the Python it used into `.docs-state.json` so the next session finds them again, even after you move or
rename the folder.

### Where the manuals are stored (you can choose)

By default the manuals, the PDF reader and the download cache live **inside the skill folder** (`references/`, `.venv/`, `.cache/`). For Claude Code that
is `~/.claude/skills/knight-fortigate-skills/`; for another tool it is wherever that tool keeps skills. If you would rather keep them somewhere else (a bigger disk,
or a computer that has no AI tool folder at all), give your own folder:

- when Claude asks during the first-use question, choose "Another folder" and type the full path; or
- in a terminal: `python3 scripts/fetch_docs.py --dir "/path/to/folder"` (Windows: `py -3 scripts\fetch_docs.py --dir "D:\fortinet-docs"`), or
- set the environment variable `FORTIGATE_DOCS_DIR`.

The choice is remembered in the small file `.docs-dir` in the skill folder, so the skill folder itself must stay writable. You need about 1 GB free in
the chosen folder while the setup runs; 150 to 200 MB stay afterwards. Changing the folder later does not delete the old one; run the setup again to
fill the new one. Search results then show full paths.

## 2. First use: what happens

Fortinet's manuals are copyright Fortinet, Inc., so this package does not contain them. For the best results the skill needs them: Claude searches
the books, quotes them and checks every CLI line against the CLI Reference. On first use it therefore fetches them from Fortinet's own public site
(docs.fortinet.com, free, no account), converts them on your computer into sectioned markdown plus a search index, and stores them in `references/`.

**What you will see** (about two minutes of your attention; the whole setup takes about 5 to 15 minutes, the rest runs by itself):

0. **A short welcome.** Before anything runs, Claude explains what the skill does, the three steps it is about to take, what will run in the
   background, how long it takes and that nothing about you is sent anywhere. It asks nothing yet.
1. **Step 1 of 3, your computer is checked.** If Python or `curl` is missing, Claude tells you the exact fix for your system and can run `winget` or
   `brew` commands for you if you say yes.
2. **Step 2 of 3, one question.** Where to store the manuals (default folder or your own), and whether to install them and keep them updated automatically (recommended), install once, or not now. If you have no
   FortiGate MCP yet, the same question also asks how you want to connect to a device. There is no question about versions: you may run several
   firewalls on different versions, so everything for FortiOS 7.6 and 8.0 is installed and the skill uses the right books for each device.
3. **Step 3 of 3, installation in the background.** All 59 manuals: about 640 MB to download and 150 to 200 MB on disk afterwards, roughly 5 to 15 minutes (it took about 4 minutes in our test on a fast connection; mostly download time). You keep working. The setup also installs the PDF reader PyMuPDF into the skill's `.venv/` (about
   270 MB). Right after it starts, Claude tells you what is running in the background and that it takes about 5 to 15 minutes. While it runs,
   Claude adds a short progress line to its answers (for example "Manuals: 23 of 59 done") and you can ask "how is the setup going?" at any
   time. It tells you in one line when it is done. From then on every answer cites the manuals and you are not asked again.
   **Keep the Claude session open until it says it is done.** Closing the session (or the computer going to sleep) stops the download; the next
   time you use the skill, Claude sees that the setup was interrupted, says how many manuals are still missing and finishes them in the
   background without asking the question again.

**If you say "not now":** the skill still works, but Claude must answer from its own training. That can be outdated or wrong for your exact version,
model or CLI syntax, so every such answer is marked UNVERIFIED and the quality is clearly lower. Say "install the Fortinet manuals" later to start
the setup. The 260 cheat sheets that ship with the skill still work without the manuals. You can add your own cheat sheets and lab guides too (section 10).

### What the setup does on your computer

Nothing is hidden. The setup (`scripts/fetch_docs.py`, plain Python you can read) does only this:

- **Contacts** `docs.fortinet.com` and `fortinetweb.s3.amazonaws.com` (Fortinet's document library and its PDF storage) to find and download the manuals, and
  `pypi.org` once, to install the PDF reader PyMuPDF (the only software it installs, into `.venv/` inside the skill or manuals folder).
- **Writes** only inside the skill folder or the manuals folder you chose: `references/` (converted manuals), `.venv/`, `.cache/` (PDFs, deleted after conversion),
  and the small files `.docs-state.json`, `.docs-dir`, `.docs-declined`, `.mcp-declined`.
- **Sends nothing about you:** no account, no login, no telemetry, no analytics. The only requests are plain downloads of public pages and files.
- **Runs** `python3` and `curl`. Claude asks your permission for commands the way your tool normally does.
- **Uninstall:** delete the skill folder (and the manuals folder if you chose another one). Nothing else was changed on your computer.

### How to read the answers

Claude marks where each fact comes from:

| Tag | Meaning |
|---|---|
| `[REF <book> <version> p<page>]` | Taken from a Fortinet manual (book, FortiOS version, page). Best source. |
| `[LESSON <name>]` | A rule from `references/lessons/` changed the choice (section 9). |
| `[REF cheatsheet <file>]` | Taken from one of the author's cheat sheets (field notes from labs). Treat commands in them as unverified until checked. |
| `[WEB <url>]` | Taken from an official Fortinet site, with the link. |
| `[DEVICE]` | Checked on your live firewall through the MCP server. |
| `[MODEL]` or `UNVERIFIED` | The model's own knowledge, not checked. Verify it before use. |

Priority when sources disagree: your live device, then your cheat sheets and lessons, then the manuals for the device's version, then Fortinet's web sites, then other versions.

## 3. Connect to a real firewall (optional)

| MCP server | Use | Link |
|---|---|---|
| Knight FortiGate Multi-Device MCP | Needed for live work. Reads and changes FortiGate config through the REST API, plus an SSH module for debug, packet capture and read-only `diagnose` commands. Device enrollment wizard; credentials kept in your OS credential store | https://github.com/CyberKnightLabs/knight-fortigate-multi-device |
| Knight Cisco Multi-Device MCP | Optional. Reads the Cisco switches next to the firewall (trunks, VLANs, neighbors) before and after a change | https://github.com/CyberKnightLabs/cisco-knight-multi-dev |

Install the server with its own wizard (see its README), enroll your device, then start Claude. The skill finds the FortiGate tools by itself. If you
have no server yet, the first-use question offers to walk you through it.

Prefer another FortiGate MCP server? Connect it: the skill uses whatever FortiGate tools are connected and applies the same guardrails, but it has
only been tested with the author's server.

With a device connected, the skill reads model, serial, FortiOS version, VDOMs and HA state first, checks what that exact model supports, shows
the change, its impact and a rollback, warns that no backup exists, and pushes **one approved step at a time**, then verifies.

## 4. Automatic updates

Fortinet publishes new FortiOS patch releases and sometimes re-issues a manual. At the start of every FortiGate task Claude runs a quick check
(`fetch_docs.py --auto`: at most one network check per week, silent when nothing changed). When something is new:

- if you chose "keep updated automatically", Claude updates in the background and tells you in one line;
- otherwise it asks once: "Update now", "Later" (asks again next week) or "Always update automatically".

Only manuals you already have are updated. New patch versions are added next to the old ones; old versions stay until you delete their folder in
`references/`. You can run it yourself: `python3 scripts/fetch_docs.py --update` (Windows: `py -3 scripts\fetch_docs.py --update`) and switch with
`--updates on` or `--updates off`.

## 5. Other AI tools, chat windows and sandboxes

- **Claude Code and Claude desktop:** everything above works. Skills folder: `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project).
- **Other agents that read `SKILL.md` (the Agent Skills format):** put the folder where that tool looks for skills (see its documentation). The skill
  text asks questions with buttons if the tool has them or with a numbered list if not, and runs the download in the background if the tool can.
  It has only been tested with Claude.
- **A plain chat window (for example the ChatGPT website) cannot run the setup,** because it cannot run Python or `curl` on your computer or write
  into a skill folder. Two ways around it: (1) run the setup yourself in a terminal, `python3 scripts/fetch_docs.py` (Windows:
  `py -3 scripts\fetch_docs.py`); it asks everything it needs and needs no AI; then give the tool the `references/` folder if it can read files;
  (2) use the skill without the manuals: read `SKILL.md` and `references/*.md` as instructions and checklists and expect UNVERIFIED answers.
  When Claude itself cannot run commands, it tells you this in its first answer, with the exact line to run.
- **Sandboxes without network or write access** (some hosted agents) behave like a plain chat window: use the terminal route on your own computer.
- **The safety hook** `scripts/guard_fortigate.py` is a Claude Code feature and is **optional and off until you install it**: Claude offers it once after the first-use setup, or run `python3 scripts/install_hook.py --install` (Windows: `py -3 scripts\install_hook.py --install`; `--status` checks, `--remove` removes; details in `references/enforcement.md`). Other agents ignore it. The guardrails in `SKILL.md` and
  `references/guardrails.md` still apply as instructions, but nothing enforces them outside Claude Code, so review every change yourself.

## 6. Troubleshooting and manual use

**Run the setup yourself** (no AI needed): `python3 scripts/fetch_docs.py` (Windows: `py -3 scripts\fetch_docs.py`). It installs everything by default, looks
up the current PDF links on docs.fortinet.com (Fortinet changes the file address on every re-issue, so a stored link is never used), shows each book with
its size, asks you to confirm, checks free disk, offers to install the PDF reader, then downloads each PDF (resumes if interrupted, checks it is a real PDF),
splits it by its bookmarks into markdown under `references/<book>/<version>/`, builds the search index and deletes the PDF. Books already installed are skipped.

Useful options: `--check` (preflight), `--dir FOLDER` (store the manuals elsewhere), `--estimate` (offline size), `--update`, `--updates on|off`, `--version 7.6.8` (only one FortiOS line; add
`--with-optional` for the model-specific books), `--yes` (no questions), `--dry-run` (look up links and sizes only), `--list` (what the setup knows),
`--status` (what is installed), `--force` (rebuild), `--keep-pdfs`. It contacts only Fortinet's servers (and pypi.org for the PDF reader).
Check what is installed with `python3 scripts/search_docs.py --books`.

Common problems:

- **The setup stopped halfway** (the session was closed, the computer slept, or the network dropped): nothing is lost. The next time you
  use the skill, Claude says that the setup was interrupted and finishes the rest in the background. To finish it yourself, run
  `python3 scripts/fetch_docs.py --all --yes` (Windows: `py -3 scripts\fetch_docs.py --all --yes`); manuals already installed are skipped.
  `python3 scripts/fetch_docs.py --auto` shows `STATE incomplete` and `MISSING <n> of <m>` while manuals are still missing.
- **PyMuPDF will not install:** the machine cannot reach pypi.org. Behind a proxy set `HTTPS_PROXY` (macOS/Linux: `export HTTPS_PROXY=http://host:port`,
  Windows PowerShell: `$env:HTTPS_PROXY='http://host:port'`), or install it yourself: `python3 -m pip install pymupdf` (Windows: `py -3 -m pip install pymupdf`).
- **docs.fortinet.com is blocked:** ask IT to allow `docs.fortinet.com` and `fortinetweb.s3.amazonaws.com`, or run the setup from another network.
  A proxy that re-signs HTTPS normally works without changes, because `curl` uses your system certificate store.
- **The skill folder is read-only:** move it to a folder you can write to, or `chmod -R u+w <folder>` (macOS/Linux).
- **The PDF reader stops working after you moved the folder:** delete the `.venv/` folder inside the skill; the setup recreates it.
- **Windows, long paths:** Windows stops at 260 characters per path. The converter shortens very long chapter names by itself; keep the skill in a short
  folder if the check warns about the path length (the default `C:\Users\<you>\.claude\skills\knight-fortigate-skills` is fine).
- **Windows, PowerShell:** if `python3` opens the Microsoft Store, use `py -3` instead.
- **A download fails (HTTP 404, "no PDF link on the page"):** Fortinet changed its site or renamed a document. Update the skill from the page you got it from, or skip that book: the
  rest still installs. You can also download the PDF yourself from docs.fortinet.com and convert it with `ingest_guide.py` (see `references/INDEX.md`).
  The maintainer refreshes the link list with `python3 scripts/build_docs_manifest.py`.
- **Study guides:** the ones listed in `references/INDEX.md` come from Fortinet's training portal, not the Document Library, so the setup cannot fetch them.
- **Not tested everywhere:** developed and tested on macOS with Claude Code. Linux and Windows are supported by design (UTF-8 handling, venv paths,
  OS-specific help) but have had less testing; if something fails, the error message names the fix.

**When the skill does not know something:** if you did something it did not cover, or it was wrong, it says so and writes a lesson for you (section 9).
You do not have to edit any file.

## 7. How the skill works

```mermaid
flowchart TD
    U["User request<br/>(build, design, analyze, troubleshoot)"] --> G

    subgraph GATE["1. Gate (every device task)"]
        G["Name the target device<br/>device_info: model, serial, FortiOS<br/>system_vdom_list, HA status"] --> VS["version_support.py<br/>which versions and features<br/>this model supports"]
        VS --> MP["Management path check<br/>(guardrails C)"]
    end

    MP --> LS

    subgraph KNOW["2. Knowledge, in fixed order"]
        LS["LESSONS INDEX<br/>references/lessons<br/>your rules and defaults"] --> BP["Best practices check<br/>search_docs.py --book best-practices<br/>(mandatory before design/config)"] --> L1["Level 1: cheat sheets<br/>search_docs.py --book cheatsheet"]
        L1 --> L2["Level 2: vendor books<br/>for the device version<br/>cli, admin-guide, best-practices,<br/>hardware-acceleration, release-notes"]
        L2 --> L3["Level 3: official Fortinet sites<br/>docs, community, fortiguard"]
        L3 --> L4["Level 4: own reasoning<br/>WARNING + UNVERIFIED tag"]
        PF["packet-flow.md<br/>DNAT, routing, policy, UTM, SNAT"] -.-> L2
    end

    L4 --> WF
    L1 --> WF

    subgraph WORK["3. Workflow (pick one or combine)"]
        WF{"Task type"} --> D["workflow-design.md"]
        WF --> C["workflow-config.md"]
        WF --> T["workflow-troubleshoot.md<br/>+ troubleshoot-router.md"]
        WF --> A["workflow-analyze.md"]
    end

    D --> C
    C --> CHK["check_cli.py<br/>every CLI line vs CLI Reference<br/>+ cmdb_schema on the device"]
    CHK --> SHOW["Show diff, impact, rollback<br/>and the plan list in simple words<br/>(output contract)"]
    SHOW --> OK{"User says yes<br/>to this exact diff?"}
    OK -- no --> SHOW
    OK -- yes --> BK["Warn: no backup exists<br/>offer one, never into the chat<br/>(guardrails D)"]
    BK --> PUSH["Push one step at a time<br/>approval before each step<br/>(guardrails E)"]
    PUSH --> VER["Verify<br/>read back, test traffic that passes<br/>and traffic that stays blocked"]
    VER --> LOG["Change log entry"]
    T --> EVID["Logs, read-only commands,<br/>then debug or capture<br/>(guardrails H)"]

    LOG --> LEARN
    EVID --> LEARN
    LEARN{"New experience or a correction<br/>of a design choice?"} -- yes --> NEWL["Add a lesson<br/>template + INDEX row"]
    NEWL --> LS

    GR["GUARDRAILS<br/>never leak secrets, backup first,<br/>approval per diff, no lockout,<br/>two confirmations for big deletes"] -.- GATE
    GR -.- WORK
```

Reading the graph:
- Top to bottom is the order Claude follows. The dotted box "guardrails" wraps every step that touches a device.
- Lessons and cheat sheets are your own field-tested sources, so they are read **before** vendor books.
- The loop at the bottom is how the skill gets smarter: every new experience goes into a lesson and is read first next time.

## 8. Where things live

| Path | What it is |
|---|---|
| `SKILL.md` | The instructions Claude loads (gate, source order, lessons rule, config flow) |
| `references/guardrails.md` | Hard rules (secrets, backup, approval, lockout, debug limits) |
| `references/workflow-*.md`, `troubleshoot-router.md`, `packet-flow.md` | How to design, configure, troubleshoot, analyze |
| `references/lessons/` | **Your experience rules** (section 9 below) |
| `references/cheatsheet/` | The author's redacted cheat sheets and lab guides (260 notes, no screenshots). Add yours next to them (section 10) |
| `references/<book>/<version>/` | Vendor books split by chapter (CLI Reference, Admin Guide, Release Notes, ...). In your own manuals folder if you chose one |
| `references/playbooks/` | Troubleshooting playbooks (`_TEMPLATE.md`) |
| `references/user-actions/` | Steps only the user may do (e.g. import a CA certificate with its key) |
| `scripts/` | `search_docs.py`, `check_cli.py`, `version_support.py`, ingest scripts, guard hook and `install_hook.py` |

## 9. Lessons: your experience rules

This package ships the author's own lessons as starting defaults (`references/lessons/`: eight of them, such as IKEv2 for remote access VPN, NPU inter-VDOM links, and
VPN crypto defaults). They are opinions from real labs, not vendor facts: read them, change them, or delete the ones you disagree with. Add your own the same way.

A lesson is a short rule that picks the **default** between valid options and says when the default does not apply.
Example: "connecting two VDOMs: NPU VDOM link first, software vdom-link ethernet only as fallback".
Lessons are not vendor facts; facts inside them keep their own `[REF ...]` tag.

- Location: `references/lessons/` (list and "open when" triggers in `references/lessons/INDEX.md`).
- Claude reads the INDEX at the start of every design and config task, opens the matching lessons, applies them and
  writes `[LESSON <name>]` where one changed the choice.
- If a lesson conflicts with the live device (feature missing, port in use), the device wins and the lesson's fallback is used.

### If something comes to mind, tell Claude
You do not have to write the file yourself. When you think of something worth keeping, say it in chat, for example:

> "lesson: for remote access VPN always use IKEv2, because FortiClient 7.4.4 and later has no IKEv1, add it to the skill"
> "add this as a lesson: ..."

Also, when you correct a choice Claude made, Claude proposes a lesson for it.

Claude then:
1. copies `lessons/_TEMPLATE.md` to `lessons/<slug>.md` and fills rule, why, how to apply, fallback, verify, sources;
2. marks `status` (field-tested, partly-verified, unverified) and adds `[REF ...]` only for facts it found in the cheat sheets or docs;
3. adds one row to `lessons/INDEX.md` and tells you the file path.

Claude never deletes or rewrites an existing lesson without your yes. No secrets and no customer names go into a lesson.

### Writing a lesson by hand
Copy `references/lessons/_TEMPLATE.md`, fill it, add a row to `references/lessons/INDEX.md`. Keep it to one page.

## 10. Other ways to extend the skill

| You want to add | Do this |
|---|---|
| A cheat sheet or lab guide | Drop the .docx in your source folder and run `python -I scripts/ingest_cheatsheet.py <folder> <skill_dir>` (needs `python-docx`: `python3 -m pip install python-docx`; the converted notes go to `references/cheatsheet/`) |
| A troubleshooting playbook | Copy `references/playbooks/_TEMPLATE.md` |
| A vendor book for a new version | Add it to `scripts/books.tsv` and run `ingest_guide.py` (see `references/INDEX.md`) |
| A rule that must never be broken | `references/guardrails.md` (ask Claude first: these are hard limits) |

## 11. License, version and support

- **License:** see `LICENSE.md` (personal license; Fortinet's manuals are not covered by it).
- **Version:** 0.7. What changed is in `CHANGELOG.md`. The version is also in the `SKILL.md` header.
- **Author:** Ehsan Emad, CyberKnightLabs.
- **Questions and problems:** use the contact options on this skill's page where you got it. Say your tool, your operating system, the step you were on and the exact message.

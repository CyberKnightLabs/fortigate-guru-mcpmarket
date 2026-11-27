#!/usr/bin/env python3
"""Check every CLI command in the user's cheat sheets against the CLI Reference index.

Usage: python3 check_cheatsheets.py [--version 8.0.2]
Writes references/cheatsheet/user/COMMAND_CHECK.md (report only; never edits notes).
A [NOT FOUND] here does not mean the note is wrong: the note may be for another
FortiOS version, or be output text. It means: verify on the device.
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile

ap = argparse.ArgumentParser()
ap.add_argument("--version", default=None)
a = ap.parse_args()

skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
user = os.path.join(skill, "references", "cheatsheet", "user")
checker = os.path.join(skill, "scripts", "check_cli.py")
FIRST = {"config", "set", "unset", "edit", "next", "end", "diagnose", "diag", "execute", "exec"}
PROMPT = re.compile(r"^\s*(?:[\w().-]+(?:\s\w+)?\s*(?:\(\S+\))?\s*[#$]\s+|#\s+)")

total = found = 0
issues = []
for dp, _, fs in os.walk(user):
    for fn in sorted(fs):
        if not fn.endswith(".md") or fn == "COMMAND_CHECK.md":
            continue
        p = os.path.join(dp, fn)
        cmds = []
        for line in open(p, encoding="utf-8").read().splitlines():
            s = PROMPT.sub("", line.replace(" ", " ")).strip().strip("`")
            w = s.split()
            # CLI is lowercase; "Next packet arrives..." is prose
            if w and w[0] in FIRST and not s.endswith(":"):
                # one-line form "config x y set a b end" -> separate lines
                parts = re.split(r"\s+(?=(?:set|unset|edit|next|end|config)\b)", s) if w[0] == "config" else [s]
                cmds.extend(parts)
        if not cmds:
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as t:
            t.write("\n".join(cmds) + "\n")
        args = [sys.executable, "-I", checker, t.name] + (["--version", a.version] if a.version else [])
        r = subprocess.run(args, capture_output=True, text=True)
        os.unlink(t.name)
        for out in r.stdout.splitlines():
            if out.startswith("#"):
                continue
            if "[REF" in out:
                total += 1
                found += 1
            elif "[NOT FOUND" in out or "[BAD VALUE" in out:
                total += 1
                issues.append((os.path.relpath(p, user), out.strip()))

with open(os.path.join(user, "COMMAND_CHECK.md"), "w", encoding="utf-8") as f:
    f.write("# Cheat sheet command check (report only)\n\n"
            f"Checked {total} command lines against the CLI Reference index: {found} found, {len(issues)} not found or bad value.\n"
            "Not found does not mean wrong: the note may target another FortiOS version, or the line may be output text.\n"
            "Treat these as [UNVERIFIED] until checked on the device.\n\n| File | Kind | Line and result |\n|---|---|---|\n")
    fmg = re.compile(r"diagnose (cdb|dvm|fmupdate|fwmanager)|execute fmpolicy|system dm\b")
    for fp, line in sorted(issues, key=lambda x: (bool(fmg.search(x[1])), x[0])):
        kind = "FortiManager CLI (not in FortiGate reference)" if fmg.search(line) else "verify on device"
        f.write(f"| {fp} | {kind} | `{line.replace('|', '/')}` |\n")
print(f"checked {total}, found {found}, issues {len(issues)}")

#!/usr/bin/env python3
"""Validate FortiOS CLI lines against the CLI Reference index.

Usage: python3 check_cli.py <file-with-cli | -> [--version 8.0.2]
Each line is tagged:
  [REF p<page>]   found in the CLI Reference of that version
  [NOT FOUND]     path/parameter/command not in the reference -> treat as [UNVERIFIED]
  [BAD VALUE]     parameter exists but the value is not one of the listed options
  [-]             structural line (edit/next/end/comments) or not checkable
This checks against documentation only. A device running another version or
model can differ: confirm on the device (CLI '?' or API schema) -> [DEVICE].
"""
import argparse
import glob
import os
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import re
import sqlite3
import sys

ap = argparse.ArgumentParser()
ap.add_argument("file")
ap.add_argument("--version", default=None)
a = ap.parse_args()

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import SKILL as skill, ref_roots, shown  # noqa: E402
def vkey(p):
    return tuple(int(x) for x in re.findall(r"\d+", os.path.basename(os.path.dirname(p))))


cands = sorted({c for r in ref_roots() for c in glob.glob(os.path.join(r, "references", "cli", "*", "cli_index.sqlite"))}, key=vkey)
avail = [os.path.basename(os.path.dirname(c)) for c in cands]
if a.version:
    # exact version if indexed, else the newest index with the same major.minor (7.6.6 -> 7.6.8)
    want = tuple(int(x) for x in re.findall(r"\d+", a.version))
    exact = [c for c in cands if vkey(c) == want]
    cands = exact or [c for c in cands if vkey(c)[:2] == want[:2]]
    if cands and not exact:
        print(f"# NOTE: no CLI index for {a.version}; using {os.path.basename(os.path.dirname(cands[-1]))} (same major.minor). "
              "Patch-level differences are possible: confirm critical lines on the device.")
else:
    if avail:
        print(f"# WARNING: no --version given; using newest index. Pass the device version (available: {', '.join(avail)})")
if not avail:
    raise SystemExit("The Fortinet CLI Reference is not installed, so CLI lines cannot be checked. "
                     "Install the manuals first: python3 scripts/fetch_docs.py (mark every CLI line UNVERIFIED until then).")
if not cands:
    raise SystemExit(f"no CLI index for version {a.version} (available: {', '.join(avail)})")
dbp = cands[-1]
ver = os.path.basename(os.path.dirname(dbp))
db = sqlite3.connect(dbp)

paths = {r[0]: r[1] for r in db.execute("SELECT title, page FROM sections WHERE kind='config'")}
cmds = {r[0]: r[1] for r in db.execute("SELECT path, page FROM commands WHERE kind IN ('diagnose','execute')")}

def lookup_param(path, sub, param):
    return db.execute("SELECT syntax, page FROM commands WHERE kind='config' AND path=? AND sub=? AND param=?",
                      (path, sub, param)).fetchone()

def options(syntax):
    m = re.fullmatch(r"\[([^\]]+)\]", syntax.strip())
    if not m or "..." in m.group(1):
        return None
    return set(m.group(1).split("|"))

def split_values(rest):
    return re.findall(r'"[^"]*"|\S+', rest)

text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
top, subs, stats = None, [], {"ok": 0, "bad": 0}
print(f"# checked against FortiOS {ver} CLI Reference ({shown(dbp)})")
for raw in text.splitlines():
    s = raw.strip()
    tag = "[-]"
    if not s or s.startswith("#"):
        print(raw)
        continue
    # drop output pipes ("| grep x") and CLI help ("?")
    s = re.split(r"\s\|\s", s)[0].strip()
    if s.endswith("?"):
        s = s[:-1].strip()
    w = s.split()
    if not w:
        print(raw)
        continue
    if w[0] == "config":
        full = s
        if full in paths and top is not None:
            # a full top-level path cannot be a nested block: previous block was not closed
            top, subs = None, []
        if top is None:
            if full in paths:
                top, tag = full, f"[REF p{paths[full]}]"
            else:
                # VDOM/global wrappers are fine
                if full in ("config vdom", "config global"):
                    tag = "[-]"
                else:
                    top, tag = full, "[NOT FOUND]"
        else:
            subs.append(" ".join(w[1:]))
            hit = db.execute("SELECT 1 FROM commands WHERE path=? AND sub LIKE ? LIMIT 1",
                             (top, " > ".join(subs) + "%")).fetchone()
            tag = "[REF]" if hit else "[NOT FOUND]"
    elif w[0] == "end":
        if subs:
            subs.pop()
        else:
            top = None
    elif w[0] in ("edit", "next", "show", "get", "append", "select", "unselect", "purge", "abort", "move", "rename", "clone"):
        tag = "[-]"
    elif w[0] in ("set", "unset") and not top:
        tag = "[NO CONTEXT: no 'config' line above]"
    elif w[0] in ("set", "unset") and top and len(w) >= 2:
        r = lookup_param(top, " > ".join(subs), w[1])
        if not r:
            tag = "[NOT FOUND]"
        elif w[0] == "set" and len(w) >= 3 and (opts := options(r[0])) is not None:
            vals = split_values(" ".join(w[2:]))
            bad = [v for v in vals if v.strip('"') not in opts]
            tag = f"[BAD VALUE: allowed {'|'.join(sorted(opts))}]" if bad else f"[REF p{r[1]}]"
        else:
            tag = f"[REF p{r[1]}]"
    elif w[0] in ("diagnose", "diag", "execute", "exec"):
        norm = ["diagnose" if w[0] in ("diag", "diagnose") else "execute"] + w[1:]
        best = None
        for n in range(len(norm), 1, -1):
            c = " ".join(norm[:n])
            if c in cmds:
                best = (c, cmds[c], n)
                break
        if not best:
            tag = "[NOT FOUND]"
        else:
            c, page, n = best
            children = {k.split()[n] for k in cmds if k.startswith(c + " ") and len(k.split()) > n}
            nxt = norm[n] if len(norm) > n else None
            is_arg = nxt is not None and (nxt[0] in "<[{\"'-" or re.match(r"^[\d.:/]+$", nxt))
            if nxt is not None and children and nxt not in children and not is_arg:
                # matched only a command group; the next word is not a known subcommand
                tag = f"[NOT FOUND: '{nxt}' is not a subcommand of '{c}']"
            else:
                tag = f"[REF p{page}: {c}]"
    else:
        tag = "[NOT FOUND]"
    if tag.startswith("[REF"):
        stats["ok"] += 1
    elif tag != "[-]" and not tag.startswith("[NO CONTEXT"):
        stats["bad"] += 1
    print(f"{raw}    {tag}")
print(f"# summary: {stats['ok']} found, {stats['bad']} not found or bad")
sys.exit(1 if stats["bad"] else 0)

#!/usr/bin/env python3
"""Which FortiOS versions (in this skill's Release Notes) support a hardware model,
and which features the Feature/Platform Matrix lists for it.

Usage: python3 version_support.py <model>      e.g. FG-60E, FortiGate-60E, 60E, FWF-40F, FortiWiFi-40F
Reads references/release-notes/<version>/02_*/01_Supported_models*.md and
references/feature-platform-matrix/<version>/by-model.md. Report only.
"""
import glob
import os
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import re
import sys

if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
    raise SystemExit(__doc__)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import SKILL as skill, ref_roots, shown  # noqa: E402

refs_list = [os.path.join(r, "references") for r in ref_roots()]


def norm(m):
    m = m.upper().replace("FORTIGATE", "FG").replace("FORTIWIFI", "FWF").replace("_", "-").replace(" ", "")
    m = re.sub(r"^(FGT|FG|FWF|FGR|FFW)-?", lambda x: {"FGT": "FG"}.get(x.group(1), x.group(1)) + "-", m)
    if not re.match(r"^(FG|FWF|FGR|FFW)-", m):
        m = "FG-" + m
    return m


want = norm(sys.argv[1])
base = re.sub(r"^(FG|FWF|FGR|FFW)-", "", want)          # 60E
series = re.match(r"\d+[A-Z]", base).group(0) if re.match(r"\d+[A-Z]", base) else base  # 60E


def vkey(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


print(f"# Model: {want}  (series {series})\n")
print("## Release Notes: is the model in 'Supported models'?")
found_any = False
rows = []
for f in [x for r in refs_list for x in glob.glob(os.path.join(r, "release-notes", "*", "02_*", "01_Supported_models*.md"))]:
    ver = f.split(os.sep)[-3]
    t = open(f, encoding="utf-8").read()
    t = re.sub(r"-\n", "-", t)                  # FG-\n70G -> FG-70G
    t = re.sub(r"(?<=[A-Z0-9])\n(?=[A-Z0-9-]+[,\n])", "", t)
    tokens = set(re.findall(r"\b(?:FG|FWF|FGR|FFW)-[A-Z0-9-]+", t))
    exact = want in tokens
    same_series = sorted(x for x in tokens if re.sub(r"^(FG|FWF|FGR|FFW)-", "", x).startswith(series))
    rows.append((ver, exact, same_series, shown(f)))
for ver, exact, same, f in sorted(rows, key=lambda r: vkey(r[0])):
    found_any |= exact
    mark = "YES" if exact else "NO "
    print(f"- {ver:7} {mark}  same series listed: {', '.join(same) or 'none'}   [{f}]")
if not rows:
    print("- no Release Notes in the skill")
have = sorted({r[0] for r in rows}, key=vkey)
print(f"\nRelease Notes available: {', '.join(have)}. Not covered: any other version "
      "(add its Release Notes to decide; until then say it is not verified).")

print("\n## Feature/Platform Matrix")
for f in sorted(x for r in refs_list for x in glob.glob(os.path.join(r, "feature-platform-matrix", "*", "by-model.md"))):
    ver = f.split(os.sep)[-2]
    t = open(f, encoding="utf-8").read()
    blocks = re.split(r"(?m)^## ", t)
    hit = [b for b in blocks if re.search(r"\b" + re.escape(series) + r"\b", b.split("\n", 1)[0])]
    if not hit:
        print(f"- {ver}: series {series} not in the matrix")
        continue
    for b in hit:
        head, body = b.split("\n", 1)
        print(f"- {ver}: column '{head.strip()}'  [{shown(f)}]")
        for line in body.strip().splitlines():
            if line.startswith(("Supported:", "Not supported")):
                k, v = line.split(":", 1)
                print(f"  {k}:")
                for item in v.split(";"):
                    if item.strip():
                        print(f"    - {item.strip()}")
print("\nNote: the matrix is per series and per FortiOS version; check notes in brackets (e.g. '61E only').")

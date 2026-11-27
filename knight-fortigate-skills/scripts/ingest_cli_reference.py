#!/usr/bin/env python3
"""Split a FortiOS CLI Reference PDF into markdown sections + a SQLite index.

Usage: python -I ingest_cli_reference.py <CLI_Reference.pdf> <version> <skill_dir>
Writes:
  <skill_dir>/references/cli/<version>/{config,diagnose,execute,other}/*.md
  <skill_dir>/references/cli/<version>/cli_index.sqlite
Needs PyMuPDF (pip install pymupdf). Read-only on the PDF.
"""
import os
import re
import sqlite3
import sys

import pymupdf

pdf, version, skill = sys.argv[1], sys.argv[2], sys.argv[3]
out = os.path.join(skill, "references", "cli", version)
doc = pymupdf.open(pdf)
toc = doc.get_toc()

FOOTER = re.compile(r"FortiOS [\d.]+ CLI Reference\n\d+\nFortinet Inc\.\n?")

# Full text with page start offsets
page_start, parts, pos = [], [], 0
for p in doc:
    t = FOOTER.sub("", p.get_text())
    page_start.append(pos)
    parts.append(t)
    pos += len(t)
full = "".join(parts)

# Assign each TOC entry a parent group (level-1 title) and level-2 title
entries, l1, l2 = [], "", ""
for lvl, title, page in toc:
    title = title.strip()
    if lvl == 1:
        l1 = title
    elif lvl == 2:
        l2 = title
    entries.append((lvl, title, page, l1, l2))

# Locate each heading in the text, searching forward from its page
located, cursor = [], 0
for lvl, title, page, g1, g2 in entries:
    start = max(cursor, page_start[page - 1] if 0 < page <= len(page_start) else cursor)
    m = re.compile(r"(?m)^" + re.escape(title) + r"\s*$").search(full, start)
    if m:
        located.append((m.start(), lvl, title, page, g1, g2))
        cursor = m.start() + 1

def kind_of(g1):
    if g1.startswith("CLI configuration"):
        return "config"
    if g1.startswith("CLI diagnose"):
        return "diagnose"
    if g1.startswith("CLI execute"):
        return "execute"
    return "other"

def slug(s):
    return re.sub(r"[^a-zA-Z0-9._-]+", "_", s).strip("_")[:120] or "x"

# Decide the unit of a file: config -> level 3 entry; diagnose/execute -> level 2 group; other -> level 1/2
units = {}
for i, (off, lvl, title, page, g1, g2) in enumerate(located):
    end = located[i + 1][0] if i + 1 < len(located) else len(full)
    k = kind_of(g1)
    if k == "config":
        key = title if lvl == 3 else None
    elif k in ("diagnose", "execute"):
        key = g2 if lvl >= 2 else None
    else:
        key = g1 if lvl == 1 else g2
    if not key:
        continue
    u = units.setdefault((k, key), {"page": page, "chunks": [], "titles": []})
    u["chunks"].append(full[off:end])
    u["titles"].append((title, page))

os.makedirs(out, exist_ok=True)
dbp = os.path.join(out, "cli_index.sqlite")
if os.path.exists(dbp):
    os.remove(dbp)
db = sqlite3.connect(dbp)
db.executescript("""
CREATE TABLE commands(kind TEXT, path TEXT, sub TEXT, param TEXT, syntax TEXT, file TEXT, page INT);
CREATE TABLE sections(kind TEXT, title TEXT, file TEXT, page INT);
CREATE VIRTUAL TABLE fts USING fts5(title, body, file UNINDEXED, page UNINDEXED);
""")

SET = re.compile(r"^\s*(set|unset)\s+(\S+)\s*(.*)$")
for (k, key), u in units.items():
    body = "\n".join(u["chunks"]).strip()
    if k == "config":
        parts_ = key.split()  # config firewall policy
        rel = os.path.join(k, slug(parts_[1] if len(parts_) > 1 else key), slug("_".join(parts_[2:]) or parts_[-1]) + ".md")
    else:
        rel = os.path.join(k, slug(key) + ".md")
    fp = os.path.join(out, rel)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(f"---\ntopic: {key}\nfortios: [{version}]\nmodels: [all]\nsource: FortiOS {version} CLI Reference, p{u['page']}\nverified: no\n---\n\n")
        f.write(f"# {key}\n\n```\n{body}\n```\n")
    relp = os.path.join("references", "cli", version, rel).replace(os.sep, "/")
    db.execute("INSERT INTO sections VALUES(?,?,?,?)", (k, key, relp, u["page"]))
    db.execute("INSERT INTO fts VALUES(?,?,?,?)", (key, body, relp, u["page"]))

    if k == "config":
        # parse the syntax block: track nested "config <sub>" ... "end"
        stack = []
        for line in body.splitlines():
            s = line.strip()
            if s == key:
                stack = []
                continue
            if s.startswith("config ") and len(s.split()) >= 2 and s != key:
                stack.append(s[len("config "):])
                continue
            if s == "end" and stack:
                stack.pop()
                continue
            m = SET.match(s)
            if m and m.group(1) == "set":
                db.execute("INSERT INTO commands VALUES(?,?,?,?,?,?,?)",
                           (k, key, " > ".join(stack), m.group(2), m.group(3), relp, u["page"]))
    else:
        for t, tp in u["titles"]:
            db.execute("INSERT INTO commands VALUES(?,?,?,?,?,?,?)", (k, t, "", "", "", relp, tp))

# Long diagnose/execute titles wrap over two lines in the PDF text and are not
# located; their text is still inside the level-2 group file. Index them there.
have = {r[0] for r in db.execute("SELECT path FROM commands")}
group_file = {r[0]: (r[1], r[2]) for r in db.execute("SELECT title, file, page FROM sections")}
for lvl, title, page, g1, g2 in entries:
    k = kind_of(g1)
    if k in ("diagnose", "execute") and lvl >= 3 and title not in have and g2 in group_file:
        db.execute("INSERT INTO commands VALUES(?,?,?,?,?,?,?)", (k, title, "", "", "", group_file[g2][0], page))

db.commit()
c = db.execute("SELECT kind, count(*) FROM sections GROUP BY kind").fetchall()
n = db.execute("SELECT count(*) FROM commands").fetchone()[0]
print("sections:", c, "| command rows:", n, "| located headings:", len(located), "of", len(entries))

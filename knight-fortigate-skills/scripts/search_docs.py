#!/usr/bin/env python3
"""Full-text search over the skill's indexed references.

Usage: python3 search_docs.py "<query>" [--book a,b] [--version 7.6] [--limit 5] [--all]
  --version  the device's version, e.g. 7.6.6 (best) or 7.6. Per book, one version is searched: the exact one
             if the skill has it (release-notes 7.6.6), else the newest 7.6.x (admin-guide 7.6.8). ALWAYS pass it.
  --book     only these books (slugs = folder names under references/, e.g. cli,admin-guide,best-practices)
  --all      include model-specific books (fortigate-7000f, hyperscale, carrier, cellular-*),
             which are skipped by default so they are not applied to other models
  --books    list books and exit
Query uses SQLite FTS5 syntax: words are ANDed; "quotes" for phrases, OR, prefix*.
Hyphenated/dotted terms are quoted automatically.
Prints per book: title | file | page | snippet. Read the matched file for detail.
"""
import argparse
import glob
import os
import sys
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import re
import sqlite3

MODEL_SPECIFIC = ("fortigate-7000f", "fortigate-6000f", "hyperscale", "carrier", "cellular-modem",
                  "cellular-modem-upgrade", "vmware-esxi")

ap = argparse.ArgumentParser()
ap.add_argument("query", nargs="?")
ap.add_argument("--book")
ap.add_argument("--version")
ap.add_argument("--limit", type=int, default=5)
ap.add_argument("--all", action="store_true")
ap.add_argument("--books", action="store_true")
a = ap.parse_args()

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import SKILL as skill, ref_roots  # noqa: E402

roots = [os.path.join(r, "references") for r in ref_roots()]
dbs = sorted({p for r in roots for p in glob.glob(os.path.join(r, "*", "*", "*.sqlite"))})


def root_of(p):
    return next(r for r in roots if os.path.abspath(p).startswith(os.path.abspath(r) + os.sep))


def book_of(p):
    return os.path.relpath(p, root_of(p)).split(os.sep)[0]


def meta(p):
    bm = os.path.join(os.path.dirname(p), "BOOK.md")
    if os.path.exists(bm):
        m = re.search(r"^models: (.*)$", open(bm, encoding="utf-8").read(), re.M)
        return m.group(1) if m else ""
    return "[all]"


if a.books:
    for p in dbs:
        print(f"{book_of(p):28} {os.path.basename(os.path.dirname(p)):8} models={meta(p)}")
    raise SystemExit
if not a.query:
    raise SystemExit("query required")

want = set(a.book.split(",")) if a.book else None
sel = []
for p in dbs:
    b = book_of(p)
    if want is not None and b not in want:
        continue
    if want is None and not a.all and b in MODEL_SPECIFIC:
        continue
    sel.append(p)


def vt(v):
    return tuple(int(x) for x in re.findall(r"\d+", v))


if a.version:
    # Per book keep ONE version: exact match (7.6.6) if present, else the newest with the same major.minor
    # (7.6.x), else drop the book. Version-less books (user notes, n_a) always kept. Training study guides
    # are kept even for another major.minor (concept knowledge): newest one, version printed.
    want_v = vt(a.version)
    mm = want_v[:2]
    by_book = {}
    for p in sel:
        by_book.setdefault(book_of(p), []).append(p)
    chosen = []
    for b, ps in by_book.items():
        vs = {p: os.path.basename(os.path.dirname(p)) for p in ps}
        free = [p for p in ps if vs[p] in ("user", "n_a")]
        if free:
            chosen += free
            continue
        exact = [p for p in ps if vt(vs[p]) == want_v]
        same = [p for p in ps if vt(vs[p])[:2] == mm and vt(vs[p])[:len(want_v)] == want_v[:len(vt(vs[p]))]]
        same = same or [p for p in ps if vt(vs[p])[:2] == mm]
        if exact:
            chosen.append(exact[0])
        elif same:
            chosen.append(max(same, key=lambda p: vt(vs[p])))
        elif b.startswith("study-guide"):
            chosen.append(max(ps, key=lambda p: vt(vs[p])))
    sel = sorted(chosen)
if not sel:
    raise SystemExit("no index matches those filters (see --books)")

q = " ".join(t if t.startswith('"') or t in ("OR", "AND", "NOT") or not re.search(r"[-./:]", t)
             else f'"{t}"' for t in re.findall(r'"[^"]+"|\S+', a.query))

for dbp in sel:
    db = sqlite3.connect(dbp)
    try:
        rows = db.execute(
            "SELECT title, file, page, snippet(fts, 1, '[', ']', ' ... ', 18) "
            "FROM fts WHERE fts MATCH ? ORDER BY bm25(fts, 10.0, 1.0) LIMIT ?", (q, max(a.limit * 6, 80))).fetchall()
        # bm25 punishes long pages, so the exact page (for example "config vpn ipsec phase1-interface") can rank behind short
        # pages that only mention the words. Put pages whose TITLE contains every query word first, keep bm25 order otherwise.
        words = [w for w in re.findall(r"[a-z0-9_.:-]+", a.query.lower()) if w not in ("or", "and", "not")]
        if words:
            whole = " ".join(words)

            def rank(r):  # exact title first, then titles holding every word (shortest title = closest), then bm25 order
                t = r[0].lower()
                hit = all(w in t for w in words)
                return (t != whole, not hit, len(t) if hit else 0)
            rows = sorted(rows, key=rank)
        rows = rows[:a.limit]
    except sqlite3.OperationalError as e:
        raise SystemExit(f"bad query {q!r}: {e}")
    if not rows:
        continue
    ver = os.path.basename(os.path.dirname(dbp))
    print(f"## {book_of(dbp)} {ver}  models={meta(dbp)}  ({len(rows)} hits)")
    for t, f, p, s in rows:
        fp = f if os.path.dirname(root_of(dbp)) == skill else os.path.join(os.path.dirname(root_of(dbp)), f)  # absolute when the manuals are outside the skill folder
        print(f"- {t} | {fp} | p{p}\n    {' '.join(s.split())}")

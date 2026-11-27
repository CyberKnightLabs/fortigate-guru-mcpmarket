#!/usr/bin/env python3
"""Split a Fortinet guide PDF (Admin Guide, Release Notes, ...) into markdown
sections by its bookmarks, plus a SQLite FTS5 index.

Usage: python -I ingest_guide.py <pdf> <version> <book-slug> <skill_dir> [--max-pages 12]
Writes:
  <skill_dir>/references/<book-slug>/<version>/<NN_chapter>/<NN_section>/<NN_topic>.md
  <skill_dir>/references/<book-slug>/<version>/index.sqlite   (table fts: title, body, file, page)
Leaf sections longer than --max-pages are split into parts.
Needs PyMuPDF. Read-only on the PDF.
"""
import argparse
import os
import re
import shutil
import sqlite3

import pymupdf

ap = argparse.ArgumentParser()
ap.add_argument("pdf")
ap.add_argument("version")
ap.add_argument("book")
ap.add_argument("skill")
ap.add_argument("--max-pages", type=int, default=12)
ap.add_argument("--models", default="all", help='comma list for front matter, e.g. "FG-7000F"')
a = ap.parse_args()
models_fm = "[" + ", ".join(m.strip() for m in a.models.split(",")) + "]"

out = os.path.join(a.skill, "references", a.book, a.version)
if os.path.isdir(out):
    shutil.rmtree(out)  # regenerated output only
os.makedirs(out)

doc = pymupdf.open(a.pdf)
toc = [(l, t.strip(), p) for l, t, p in doc.get_toc() if p > 0]
if not toc:  # no bookmarks: one entry for the whole document (split into parts by --max-pages)
    toc = [(1, (doc.metadata.get("title") or os.path.splitext(os.path.basename(a.pdf))[0]).strip(), 1)]
# page footer: "<book title>\n<page no>\nFortinet Inc." (title varies per book)
FOOTER = re.compile(r"(?m)^[^\n]{3,90}\n\d+\nFortinet Inc\.\s*$\n?")
title_meta = (doc.metadata.get("title") or a.book).strip()
# training study guides: slide boilerplate and "<lesson>\n<guide title>\n<page>" footers
SLIDE_NOISE = re.compile(r"(?m)^(DO NOT REPRINT|© FORTINET|© Fortinet Inc\. All Rights Reserved\.)\s*$\n?")
GUIDE_FOOTER = re.compile(r"(?m)^" + re.escape(title_meta) + r"\s*\n\d+\s*$\n?") if title_meta else None


def clean_page(t):
    t = FOOTER.sub("", t)
    t = SLIDE_NOISE.sub("", t)
    if GUIDE_FOOTER:
        t = GUIDE_FOOTER.sub("", t)
    return t


pages = [clean_page(p.get_text()) for p in doc]


def slug(s, n=60):
    return re.sub(r"[^a-zA-Z0-9]+", "_", s).strip("_")[:n] or "x"


def locate(title, page, min_off=0):
    """Offset of the heading inside its page text (searching from min_off), or min_off."""
    truncated = title.endswith("...")
    words = re.sub(r"\.\.\.$", "", title).split()
    if truncated and len(words) > 1:
        words = words[:-1]  # last word was cut by the bookmark
    if not words:
        return min_off
    # headings wrap over lines and may use non-breaking spaces
    rx = re.compile(r"(?m)^" + r"[\s ]+".join(re.escape(w) for w in words))
    m = rx.search(pages[page - 1], min_off)
    if not m and len(words) >= 2:
        # long tokens (e.g. LOG_ID_..._NAME) break mid-word: match the first two words only
        m = re.search(r"(?m)^" + re.escape(words[0]) + r"[\s ]+" + re.escape(words[1][:12]),
                      pages[page - 1][min_off:])
        if m:
            return min_off + m.start()
    return m.start() if m else min_off


# Build entries with breadcrumb and start position
entries, crumb = [], {}
for l, t, p in toc:
    crumb[l] = t
    for k in list(crumb):
        if k > l:
            del crumb[k]
    prev = entries[-1] if entries else None
    min_off = prev["off"] + 1 if prev and prev["page"] == p else 0
    entries.append({"lvl": l, "title": t, "page": p, "off": locate(t, p, min_off),
                    "crumb": [crumb[k] for k in sorted(crumb)]})


def text_between(s, e):
    """Text from entry s start to entry e start (e may be None = end)."""
    p0, o0 = s["page"], s["off"]
    if e is None:
        p1, o1 = len(pages), len(pages[-1])
    else:
        p1, o1 = e["page"], e["off"]
    if p1 < p0 or (p1 == p0 and o1 <= o0):
        p1, o1 = p0, len(pages[p0 - 1])
    if p0 == p1:
        return [(p0, pages[p0 - 1][o0:o1])]
    chunks = [(p0, pages[p0 - 1][o0:])]
    chunks += [(p, pages[p - 1]) for p in range(p0 + 1, p1)]
    chunks.append((p1, pages[p1 - 1][:o1]))
    return chunks


def shorten_rel(rel, book, version):
    """Windows allows 260 characters per path by default. Only when a section path would be long, cut each
    folder/file name (the NN_ order prefix and a _partN suffix are kept, so names stay unique)."""
    full = os.path.join("references", book, version, rel)
    if len(full) <= 120:
        return rel
    comps = rel.split(os.sep)
    lim = max(16, 100 // len(comps))

    def cut(c):
        if len(c) <= lim:
            return c
        stem, ext = os.path.splitext(c)
        m = re.search(r"_part\d+$", stem)
        tail = m.group(0) if m else ""
        stem = stem[:len(stem) - len(tail)]
        return stem[:max(4, lim - len(tail) - len(ext))] + tail + ext
    return os.path.join(*[cut(c) for c in comps])


db = sqlite3.connect(os.path.join(out, "index.sqlite"))
db.executescript("CREATE VIRTUAL TABLE fts USING fts5(title, body, file UNINDEXED, page UNINDEXED);"
                 "CREATE TABLE sections(title TEXT, file TEXT, page INT, pages INT);")

counters, nfiles = {}, 0
for i, e in enumerate(entries):
    nxt = entries[i + 1] if i + 1 < len(entries) else None
    # number each level for stable ordering
    counters[e["lvl"]] = counters.get(e["lvl"], 0) + 1
    for k in list(counters):
        if k > e["lvl"]:
            del counters[k]
    dirs = []
    for lv, name in enumerate(e["crumb"][:-1], start=1):
        dirs.append(f"{counters.get(lv, 0):02d}_{slug(name)}")
    base = f"{counters[e['lvl']]:02d}_{slug(e['title'])}"
    chunks = [c for c in text_between(e, nxt) if c[1].strip()]
    if not chunks:
        continue
    # split into parts by page count
    parts = [chunks[j:j + a.max_pages] for j in range(0, len(chunks), a.max_pages)]
    for pi, part in enumerate(parts, start=1):
        name = base + (f"_part{pi}" if len(parts) > 1 else "") + ".md"
        rel = os.path.join(*dirs, name) if dirs else name
        rel = shorten_rel(rel, a.book, a.version)
        fp = os.path.join(out, rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        first, last = part[0][0], part[-1][0]
        crumbs = " > ".join(e["crumb"])
        body = "\n".join(f"<!-- p{p} -->\n{t.strip()}" for p, t in part)
        with open(fp, "w", encoding="utf-8") as f:
            f.write("---\n"
                    f"topic: \"{crumbs.replace(chr(34), '')}\"\n"
                    f"fortios: [{a.version}]\n"
                    f"models: {models_fm}\n"
                    f"source: \"{title_meta} {a.version}, p{first}-{last}\"\n"
                    "verified: no\n---\n\n"
                    f"# {e['title']}" + (f" (part {pi}/{len(parts)})" if len(parts) > 1 else "") + "\n\n"
                    f"{body}\n")
        relp = os.path.join("references", a.book, a.version, rel).replace(os.sep, "/")
        db.execute("INSERT INTO fts VALUES(?,?,?,?)", (crumbs, body, relp, first))
        db.execute("INSERT INTO sections VALUES(?,?,?,?)", (crumbs, relp, first, last - first + 1))
        nfiles += 1

db.commit()
with open(os.path.join(out, "BOOK.md"), "w", encoding="utf-8") as f:
    f.write(f"---\nbook: {a.book}\ntitle: \"{title_meta}\"\nfortios: [{a.version}]\nmodels: {models_fm}\n"
            f"source_pdf: \"{os.path.basename(a.pdf)}\"\npages: {doc.page_count}\nfiles: {nfiles}\n---\n")
print(f"{a.book} {a.version}: {len(entries)} bookmarks -> {nfiles} files")

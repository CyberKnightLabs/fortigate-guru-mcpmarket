#!/usr/bin/env python3
"""Convert a FortiOS Feature/Platform Matrix PDF (tables, no bookmarks) to markdown.

Usage: python -I ingest_platform_matrix.py <matrix.pdf> <version> <skill_dir>
Writes references/feature-platform-matrix/<version>/:
  matrix.md        full table per page (feature x model, "yes"/"-"/note)
  by-model.md      per model: supported / not supported features
  index.sqlite     FTS5 (one row per model + one per page)
Needs PyMuPDF. Read-only on the PDF.
"""
import os
import re
import shutil
import sqlite3
import sys

import pymupdf

pdf, version, skill = sys.argv[1], sys.argv[2], sys.argv[3]
out = os.path.join(skill, "references", "feature-platform-matrix", version)
if os.path.isdir(out):
    shutil.rmtree(out)
os.makedirs(out)
doc = pymupdf.open(pdf)


def clean(s):
    return re.sub(r"\s+", " ", (s or "").replace(" ", " ")).strip()


def cell_text(page, cell):
    return clean(page.get_textbox(pymupdf.Rect(cell))) if cell else ""


# pass 1: read all pages; a row is a section header only if it is empty on EVERY page
raw_pages = []
for pno, page in enumerate(doc, start=1):
    tabs = page.find_tables().tables
    if not tabs:
        continue
    rows = tabs[0].rows
    header = [cell_text(page, c) for c in rows[0].cells]
    body = [[cell_text(page, c) for c in r.cells] for r in rows[1:]]
    raw_pages.append((pno, header[1:], body))
nonempty = set()
for _, _, body in raw_pages:
    for vals in body:
        if any(vals[1:]):
            nonempty.add(vals[0])
SECTION = {vals[0] for _, _, body in raw_pages for vals in body if vals[0] and vals[0] not in nonempty}

models, features, section = {}, [], ""
sections = {}
pages_md = []
for pno, cols, body in raw_pages:
    section = ""
    lines = [f"## Page {pno}", "", "| Feature | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for vals in body:
        feat, cells = vals[0], vals[1:]
        if feat in SECTION:  # section header row
            section = feat
            lines.append(f"| **{feat}** |" + " |" * len(cols))
            continue
        if not feat:
            continue
        key = f"{section} > {feat}" if section else feat
        if key not in features:
            features.append(key)
            sections[key] = section
        norm = []
        for m, v in zip(cols, cells):
            v2 = v.replace("•", "yes").strip() or "-"
            if v2.upper() in ("N/A", "NA"):
                v2 = "-"
            models.setdefault(m, {})[key] = v2
            norm.append(v2)
        lines.append(f"| {feat} | " + " | ".join(norm) + " |")
    pages_md.append("\n".join(lines))

fm = ("---\ntopic: \"FortiOS {v} Feature/Platform Matrix\"\nfortios: [{v}]\nmodels: [per model]\n"
      "source: \"{src}\"\nverified: no\n---\n\n").format(v=version, src=os.path.basename(pdf))
legend = ("Legend: `yes` = supported, `-` = not supported / not listed, other text = note from the matrix "
          "(e.g. a limit). Model columns are series (FG/FWF = FortiGate and FortiWiFi).\n\n")
with open(os.path.join(out, "matrix.md"), "w", encoding="utf-8") as f:
    f.write(fm + f"# FortiOS {version} Feature/Platform Matrix\n\n" + legend + "\n\n".join(pages_md) + "\n")

by = [fm, f"# FortiOS {version} features by model\n\n", legend]
db = sqlite3.connect(os.path.join(out, "index.sqlite"))
db.execute("CREATE VIRTUAL TABLE fts USING fts5(title, body, file UNINDEXED, page UNINDEXED)")
rel_by = os.path.join("references", "feature-platform-matrix", version, "by-model.md")
for m, feats in models.items():
    yes = [f"{k}" + ("" if v == "yes" else f" ({v})") for k, v in feats.items() if v != "-"]
    no = [k for k, v in feats.items() if v == "-"]
    block = (f"## {m}\n\nSupported: " + "; ".join(yes) + "\n\nNot supported / not listed: " +
             ("; ".join(no) if no else "none") + "\n")
    by.append(block + "\n")
    db.execute("INSERT INTO fts VALUES(?,?,?,?)", (f"Feature/Platform Matrix: {m}", block, rel_by, 0))
with open(os.path.join(out, "by-model.md"), "w", encoding="utf-8") as f:
    f.write("".join(by))
for i, p in enumerate(pages_md, start=1):
    db.execute("INSERT INTO fts VALUES(?,?,?,?)", (f"Feature/Platform Matrix page {i}", p,
               os.path.join("references", "feature-platform-matrix", version, "matrix.md"), i))
db.commit()
with open(os.path.join(out, "BOOK.md"), "w", encoding="utf-8") as f:
    f.write(f"---\nbook: feature-platform-matrix\ntitle: \"FortiOS {version} Feature/Platform Matrix\"\n"
            f"fortios: [{version}]\nmodels: [per model]\nsource_pdf: \"{os.path.basename(pdf)}\"\n---\n")
print(f"models {len(models)}, features {len(features)}")

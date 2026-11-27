#!/usr/bin/env python3
"""Convert the user's .docx cheat sheets to markdown + FTS5 index.

Usage: python -I ingest_cheatsheet.py <cheatsheet_root> <skill_dir> [--only "name1,name2"]
Writes references/cheatsheet/user/<folder>/<slug>.md, images to .../img/,
and references/cheatsheet/user/index.sqlite. Read-only on the source.
Images are kept and marked "TRANSCRIBE"; their text is added later by reading
each image (see references/cheatsheet/README.md). Existing transcriptions
(lines between <!-- img-text:N --> and <!-- /img-text:N -->) are preserved on rebuild.
Needs python-docx.
"""
import argparse
import os
import re
import sqlite3

import docx
from docx.oxml.ns import qn

ap = argparse.ArgumentParser()
ap.add_argument("root")
ap.add_argument("skill")
ap.add_argument("--only", default="")
a = ap.parse_args()

out = os.path.join(a.skill, "references", "cheatsheet", "user")
os.makedirs(out, exist_ok=True)
only = {s.strip() for s in a.only.split(",") if s.strip()}

CMD = re.compile(r"^\s*(diag(nose)?|exec(ute)?|get|show|config|set|unset|edit|next|end|fnsysctl|sys|"
                 r"debug|#|FGT\S*\s*[#$]|\S+\s*#\s)\b", re.I)
MONO = ("courier", "consolas", "menlo", "monaco", "mono", "lucida console")


def slug(s):
    return re.sub(r"[^a-zA-Z0-9]+", "_", s).strip("_")[:80] or "x"


def is_code(par):
    style = (par.style.name or "").lower() if par.style is not None else ""
    if "code" in style or "preformatted" in style:
        return True
    runs = [r for r in par.runs if r.text.strip()]
    if runs and all(any(m in (r.font.name or "").lower() for m in MONO) for r in runs):
        return True
    return bool(CMD.match(par.text))


def heading_level(par):
    style = (par.style.name or "") if par.style is not None else ""
    m = re.match(r"Heading (\d)", style)
    if m:
        return int(m.group(1))
    return 0


def old_transcripts(path):
    if not os.path.exists(path):
        return {}
    t = open(path, encoding="utf-8").read()
    return {m.group(1): m.group(2) for m in re.finditer(r"<!-- img-text:(\d+) -->\n(.*?)\n<!-- /img-text:\1 -->", t, re.S)}


def convert(src, folder):
    name = os.path.splitext(os.path.basename(src))[0].strip()
    s = slug(name)
    d = docx.Document(src)
    md_dir = os.path.join(out, slug(folder))
    img_dir = os.path.join(md_dir, "img")
    os.makedirs(img_dir, exist_ok=True)
    md_path = os.path.join(md_dir, s + ".md")
    keep = old_transcripts(md_path)

    lines, code, nimg = [], [], 0

    def flush():
        if code:
            lines.append("```")
            lines.extend(code)
            lines.append("```")
            code.clear()

    body = d.element.body
    for el in body.iterchildren():
        if el.tag == qn("w:p"):
            par = docx.text.paragraph.Paragraph(el, d)
            # inline images in this paragraph
            for blip in el.iter(qn("a:blip")):
                rid = blip.get(qn("r:embed"))
                part = d.part.related_parts.get(rid)
                if part is None:
                    continue
                flush()
                nimg += 1
                ext = os.path.splitext(part.partname)[1] or ".png"
                fn = f"{s}_{nimg}{ext}"
                with open(os.path.join(img_dir, fn), "wb") as f:
                    f.write(part.blob)
                lines.append(f"![image {nimg}](img/{fn})")
                lines.append(f"<!-- img-text:{nimg} -->")
                lines.append(keep.get(str(nimg), "TRANSCRIBE"))
                lines.append(f"<!-- /img-text:{nimg} -->")
            text = par.text.rstrip()
            if not text.strip():
                continue
            lvl = heading_level(par)
            if lvl:
                flush()
                lines.append("#" * min(lvl + 1, 6) + " " + text.strip())
            elif is_code(par):
                code.append(text)
            else:
                flush()
                style = (par.style.name or "").lower() if par.style is not None else ""
                lines.append(("- " if "list" in style else "") + text.strip())
        elif el.tag == qn("w:tbl"):
            flush()
            tbl = docx.table.Table(el, d)
            rows = [[c.text.strip().replace("\n", "<br>").replace("|", "\\|") for c in r.cells] for r in tbl.rows]
            if rows:
                lines.append("| " + " | ".join(rows[0]) + " |")
                lines.append("|" + "---|" * len(rows[0]))
                lines.extend("| " + " | ".join(r) + " |" for r in rows[1:])
    flush()

    todo = sum(1 for l in lines if l == "TRANSCRIBE")
    rel_src = os.path.relpath(src, a.root)
    fm = ("---\n"
          f"topic: \"{name.replace(chr(34), '')}\"\n"
          "fortios: [unknown]\n"
          "models: [all]\n"
          f"source: \"user cheat sheet: {rel_src}\"\n"
          "priority: user (wins over vendor docs; report disagreements)\n"
          f"images: {nimg}\n"
          f"images_to_transcribe: {todo}\n"
          "verified: no\n---\n\n")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(fm + f"# {name}\n\n" + "\n".join(lines) + "\n")
    return md_path, nimg, todo


def convert_txt(src, folder):
    name = os.path.splitext(os.path.basename(src))[0].strip()
    md_dir = os.path.join(out, slug(folder))
    os.makedirs(md_dir, exist_ok=True)
    md_path = os.path.join(md_dir, slug(name) + "_txt.md")
    body = open(src, encoding="utf-8", errors="replace").read().rstrip()
    rel_src = os.path.relpath(src, a.root)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("---\n"
                f"topic: \"{name}\"\n"
                "fortios: [unknown]\nmodels: [all]\n"
                f"source: \"user cheat sheet: {rel_src}\"\n"
                "priority: user (wins over vendor docs; report disagreements)\n"
                "images: 0\nimages_to_transcribe: 0\nverified: no\n---\n\n"
                f"# {name}\n\n```\n{body}\n```\n")
    return md_path, 0, 0


done = []
for dp, _, fs in os.walk(a.root):
    for fn in sorted(fs):
        if fn.lower().endswith((".txt", ".conf", ".cfg")) and not fn.startswith("."):
            if not only or os.path.splitext(fn)[0].strip() in only:
                done.append(convert_txt(os.path.join(dp, fn), os.path.relpath(dp, a.root)))
            continue
        if not fn.lower().endswith(".docx") or fn.startswith("~$"):
            continue
        if only and os.path.splitext(fn)[0].strip() not in only:
            continue
        folder = os.path.relpath(dp, a.root)
        done.append(convert(os.path.join(dp, fn), folder))

# rebuild index over everything in out/
dbp = os.path.join(out, "index.sqlite")
if os.path.exists(dbp):
    os.remove(dbp)
db = sqlite3.connect(dbp)
db.execute("CREATE VIRTUAL TABLE fts USING fts5(title, body, file UNINDEXED, page UNINDEXED)")
for dp, _, fs in os.walk(out):
    for fn in fs:
        if fn.endswith(".md"):
            p = os.path.join(dp, fn)
            t = open(p, encoding="utf-8").read()
            title = re.search(r'^topic: "(.*)"$', t, re.M)
            db.execute("INSERT INTO fts VALUES(?,?,?,?)",
                       (title.group(1) if title else fn, t, os.path.relpath(p, a.skill), 0))
db.commit()
with open(os.path.join(out, "BOOK.md"), "w", encoding="utf-8") as f:
    f.write("---\nbook: cheatsheet\ntitle: \"User cheat sheets\"\nfortios: [unknown]\nmodels: [all]\n"
            "priority: user\n---\n")
print(f"converted {len(done)} files, images {sum(d[1] for d in done)}, to transcribe {sum(d[2] for d in done)}")
for p, n, t in done[:10]:
    print(f"  {os.path.relpath(p, a.skill)}  images={n} todo={t}")

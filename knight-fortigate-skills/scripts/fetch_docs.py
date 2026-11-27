#!/usr/bin/env python3
"""Download the Fortinet documents the fortigate skill uses and turn them into markdown.

The skill does NOT ship Fortinet's books (they are (c) Fortinet, Inc.). This wizard downloads the PDFs
from Fortinet's own Document Library (docs.fortinet.com, public, no login), splits each one into the
markdown + SQLite index layout under references/, and deletes the PDF afterwards.

  python3 scripts/fetch_docs.py                     interactive wizard (asks version, books, confirms size)
  python3 scripts/fetch_docs.py --version 7.6.8     pick a FortiOS version, still asks to confirm
  python3 scripts/fetch_docs.py --version 8.0.2 --yes --with-optional
  python3 scripts/fetch_docs.py --list              show what the manifest knows (no network)
  python3 scripts/fetch_docs.py --status            show what is already installed (no network)
  python3 scripts/fetch_docs.py --version 7.6.8 --dry-run   resolve links + sizes only, download nothing

Needs: Python 3.9+, curl (macOS, Linux and Windows 10+ have it) and PyMuPDF (the wizard offers to install it
into <skill>/.venv). Nothing is sent to anyone except Fortinet's servers.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time

if hasattr(sys.stdout, "reconfigure"):  # Windows consoles are not UTF-8 by default
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
MANIFEST = os.path.join(HERE, "docs_manifest.tsv")
sys.path.insert(0, HERE)
from _paths import docs_root, POINTER  # noqa: E402

DOCS = docs_root()  # where the manuals, the PDF reader and the download cache live (default: the skill folder)
CACHE = os.path.join(DOCS, ".cache", "pdf")
VENV = os.path.join(DOCS, ".venv")
STATE = os.path.join(SKILL, ".docs-state.json")
DECLINED = os.path.join(SKILL, ".docs-declined")
MCP_DECLINED = os.path.join(SKILL, ".mcp-declined")
CHECK_EVERY = 7 * 86400  # automatic update check: at most once a week
BASE = "https://docs.fortinet.com"
PDF_RE = re.compile(r"https://fortinetweb\.s3\.amazonaws\.com/[^\"' <>]+\.pdf")
MULTI = {"release-notes"}  # every patch release of the chosen major.minor is useful


# ---------------------------------------------------------------- network (curl only)
def curl(args, timeout=60):
    exe = shutil.which("curl")
    if not exe:
        sys.exit("curl was not found. Install curl (it ships with macOS, Linux and Windows 10+) and retry.")
    return subprocess.run([exe, "-sL", "-m", str(timeout), "-A", "Mozilla/5.0"] + args,
                          capture_output=True)


def http_get(url, tries=3):
    for _ in range(tries):
        r = curl(["-w", "\n%{http_code}", url])
        if r.returncode == 0:
            body, _, code = r.stdout.rpartition(b"\n")
            return int(code or 0), body
    return 0, b""


def http_head(url):
    r = curl(["-I", "-w", "\n%{http_code}", url], timeout=30)
    code = int(r.stdout.rpartition(b"\n")[2] or 0) if r.returncode == 0 else 0
    size = ""
    for line in r.stdout.decode("latin1").splitlines():
        if line.lower().startswith("content-length:"):
            size = line.split(":", 1)[1].strip()
    return code, size


def resolve_pdf(page, want_name=""):
    """Fortinet's PDF links carry a UUID that changes on every re-issue, so read it from the page."""
    code, body = http_get(BASE + page)
    if code != 200:
        return None, "page HTTP %s" % code
    found = sorted(set(PDF_RE.findall(body.decode("utf8", "ignore"))))
    if not found:
        return None, "no PDF link on the page"
    if want_name:
        for u in found:
            if u.rsplit("/", 1)[-1].lower() == want_name.lower():
                return u, ""
    return found[0], ""


# ---------------------------------------------------------------- manifest
def load_manifest():
    rows = []
    with open(MANIFEST, encoding="utf8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            rows.append(dict(book=p[0], version=p[1], mode=p[2], page=p[3], models=p[4],
                             pdf=p[5], size=int(p[6]) if len(p) > 6 and p[6].isdigit() else 0))
    return rows


def mm(v):
    return ".".join(v.split(".")[:2])


def vkey(v):
    return tuple(int(x) if x.isdigit() else 0 for x in re.split(r"[.]", v))


def is_optional(r):
    return not r["models"].lower().startswith("all") or r["version"] in ("n_a",) or r["mode"] == "matrix"


def pick(rows, version, with_optional, only_books):
    chosen = [r for r in rows if mm(r["version"]) == mm(version) or r["version"] in ("n_a", "7.0.0")]
    if only_books:
        chosen = [r for r in chosen if r["book"] in only_books]
    by_book = {}
    for r in chosen:
        by_book.setdefault(r["book"], []).append(r)
    out = []
    for book, items in by_book.items():
        items.sort(key=lambda r: vkey(r["version"]))
        if book in MULTI:
            out += items
            continue
        exact = [r for r in items if r["version"] == version]
        lower = [r for r in items if vkey(r["version"]) <= vkey(version)]
        out.append((exact or lower or items)[-1] if (exact or lower) else items[-1])
    if not with_optional:
        out = [r for r in out if not is_optional(r)]
    return sorted(out, key=lambda r: (r["book"], vkey(r["version"])))


def installed(r):
    base = os.path.join(DOCS, "references", r["book"], r["version"])
    return os.path.exists(os.path.join(base, "cli_index.sqlite" if r["mode"] == "cli" else "BOOK.md"))


def mb(n):
    if not n:
        return "?"
    return "%.0f MB" % (n / 1048576) if n >= 1048576 else "%d KB" % max(1, n // 1024)


def ask(prompt, default=""):
    """input() that never blocks when there is no terminal (CI, Claude Code): returns the default."""
    if not sys.stdin.isatty():
        print(prompt + " -> (no terminal) " + (default or "n"))
        return default
    return input(prompt)


# ---------------------------------------------------------------- preflight (per-OS help)
WIN = os.name == "nt"
MAC = sys.platform == "darwin"


def py_cmd():
    return "py -3" if WIN else "python3"


def fix(key):
    """One short, OS-specific instruction for a missing prerequisite."""
    osn = "win" if WIN else "mac" if MAC else "linux"
    t = {
        "python": {
            "win": "Install Python 3.9+ from https://www.python.org/downloads/windows/ (tick 'Add python.exe to PATH') "
                   "or run: winget install Python.Python.3.12 . Then open a NEW terminal and run: py -3 scripts\\fetch_docs.py",
            "mac": "Install Python 3.9+: brew install python (or https://www.python.org/downloads/macos/), then run: python3 scripts/fetch_docs.py",
            "linux": "Install Python 3.9+: sudo apt install python3 python3-venv  (Debian/Ubuntu) or sudo dnf install python3  (Fedora/RHEL)",
        },
        "curl": {
            "win": "curl.exe ships with Windows 10 (1803+) and 11 in C:\\Windows\\System32. If it is missing: winget install cURL.cURL "
                   "or update Windows. Open a new terminal afterwards.",
            "mac": "curl ships with macOS. If it is missing: xcode-select --install  or  brew install curl",
            "linux": "sudo apt install curl  (Debian/Ubuntu)  or  sudo dnf install curl  (Fedora/RHEL)",
        },
        "venv": {
            "win": "Reinstall Python from https://www.python.org/downloads/windows/ and keep 'pip' ticked in the installer.",
            "mac": "Reinstall Python (brew install python, or python.org) so that venv and pip are included.",
            "linux": "sudo apt install python3-venv python3-pip  (Debian/Ubuntu)  or  sudo dnf install python3-pip  (Fedora/RHEL)",
        },
        "network": {
            "win": "Cannot reach https://docs.fortinet.com. Check internet, VPN and proxy. Behind a proxy, in PowerShell run: "
                   "$env:HTTPS_PROXY='http://host:port' and retry. If your company blocks it, ask IT to allow docs.fortinet.com and "
                   "fortinetweb.s3.amazonaws.com, or run the wizard from another network.",
            "mac": "Cannot reach https://docs.fortinet.com. Check internet, VPN and proxy. Behind a proxy run: export HTTPS_PROXY=http://host:port "
                   "and retry. If your company blocks it, ask IT to allow docs.fortinet.com and fortinetweb.s3.amazonaws.com, "
                   "or run the wizard from another network.",
            "linux": "Cannot reach https://docs.fortinet.com. Check internet, VPN and proxy. Behind a proxy run: export HTTPS_PROXY=http://host:port "
                     "and retry. If your company blocks it, ask IT to allow docs.fortinet.com and fortinetweb.s3.amazonaws.com, "
                     "or run the wizard from another network.",
        },
        "pip": {
            k: "pip could not install PyMuPDF. Check access to pypi.org (behind a proxy set HTTPS_PROXY), or install it yourself with: "
               + ("py -3" if k == "win" else "python3") + " -m pip install pymupdf  and run the wizard again."
            for k in ("win", "mac", "linux")
        },
        "write": {
            "win": "The skill folder is read-only. Move the skill folder to a place you can write to (for example C:\\Users\\<you>\\skills\\fortigate), "
                   "or right-click it, choose Properties and clear 'Read-only'.",
            "mac": "The skill folder is read-only. Move it to a place you can write to (for example your home folder) or run: chmod -R u+w <skill folder>",
            "linux": "The skill folder is read-only. Move it to a place you can write to (for example your home folder) or run: chmod -R u+w <skill folder>",
        },
        "path": {
            "win": "The skill folder path is long, and Windows stops at 260 characters. Move the skill to a shorter folder "
                   "(for example C:\\skills\\fortigate) or enable long paths (registry LongPathsEnabled=1, needs admin).",
            "mac": "", "linux": "",
        },
    }
    return t[key][osn]


def preflight(network=True):
    """Return [(level, name, message)], level is OK, WARN or FAIL. Never changes anything."""
    out = []
    v = sys.version_info
    if v < (3, 9):
        out.append(("FAIL", "python", "Python %d.%d is too old (need 3.9+). %s" % (v[0], v[1], fix("python"))))
    else:
        out.append(("OK", "python", "Python %d.%d.%d (%s)" % (v[0], v[1], v[2], sys.executable)))
    if shutil.which("curl"):
        out.append(("OK", "curl", shutil.which("curl")))
    else:
        out.append(("FAIL", "curl", "curl was not found. " + fix("curl")))
    py = python_with_pymupdf()
    if py:
        out.append(("OK", "pymupdf", "PyMuPDF found (%s)" % py))
    else:
        import importlib.util
        if importlib.util.find_spec("venv") is None or importlib.util.find_spec("ensurepip") is None:
            out.append(("FAIL", "pymupdf", "PyMuPDF is missing and this Python cannot create a virtual environment. " + fix("venv")))
        else:
            out.append(("WARN", "pymupdf", "PyMuPDF is not installed. The wizard will offer to install it into .venv "
                        "(about 270 MB, needs access to pypi.org)."))
    for folder in sorted({SKILL, DOCS}):
        try:
            os.makedirs(folder, exist_ok=True)
            probe = os.path.join(folder, ".write-test")
            open(probe, "w").close()
            os.remove(probe)
        except OSError:
            out.append(("FAIL", "write", fix("write").replace("<skill folder>", folder).replace("The skill folder", "The folder " + folder)))
    if DOCS != SKILL:
        out.append(("OK", "folder", "manuals will be stored in %s" % DOCS))
    free = shutil.disk_usage(DOCS if os.path.isdir(DOCS) else SKILL).free
    if free < 1.5 * 1024 ** 3:
        out.append(("WARN", "disk", "Only %s free here; the books, the index and the PDF reader need about 1 GB." % mb(free)))
    else:
        out.append(("OK", "disk", "%s free" % mb(free)))
    if WIN and len(DOCS) > 90:
        out.append(("WARN", "path", fix("path")))
    if network and shutil.which("curl"):
        code, _ = http_get(BASE + "/product/fortigate")
        out.append(("OK", "network", "docs.fortinet.com reachable") if code == 200
                   else ("FAIL", "network", "docs.fortinet.com answered HTTP %s. %s" % (code, fix("network"))))
    return out


def run_preflight(show_all):
    res = preflight()
    for lvl, name, msg in res:
        if show_all or lvl != "OK":
            print("%-5s %-8s %s" % (lvl, name, msg))
    return not any(l == "FAIL" for l, _, _ in res)


# ---------------------------------------------------------------- PyMuPDF
def python_with_pymupdf():
    for py in (sys.executable, os.path.join(VENV, "bin", "python"), os.path.join(VENV, "Scripts", "python.exe")):
        if os.path.exists(py) and subprocess.run([py, "-I", "-c", "import pymupdf"],
                                                 capture_output=True).returncode == 0:
            return py
    return None


def ensure_pymupdf(assume_yes):
    py = python_with_pymupdf()
    if py:
        return py
    print("\nPyMuPDF (the PDF reader used to build the markdown) is not installed.")
    if not assume_yes and ask("Install it into %s ? [y/N] " % VENV).strip().lower() != "y":
        sys.exit("Cannot convert PDFs without PyMuPDF. Run: %s -m pip install pymupdf  and retry." % py_cmd())
    r = subprocess.run([sys.executable, "-m", "venv", VENV])
    if r.returncode != 0:
        sys.exit("Could not create a virtual environment. " + fix("venv"))
    vpy = os.path.join(VENV, "Scripts", "python.exe") if WIN else os.path.join(VENV, "bin", "python")
    r = subprocess.run([vpy, "-m", "pip", "install", "--quiet", "--disable-pip-version-check", "pymupdf"])
    if r.returncode != 0:
        sys.exit(fix("pip"))
    return vpy


# ---------------------------------------------------------------- download + ingest
def download(url, dest, expect):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    part = dest + ".part"
    for _ in range(3):
        r = curl(["-f", "-C", "-", "-o", part, url], timeout=3600)
        if r.returncode == 0:
            break
    else:
        return "download failed"
    with open(part, "rb") as f:
        if f.read(5) != b"%PDF-":
            os.remove(part)
            return "not a PDF"
    if expect and os.path.getsize(part) != expect:
        return "size mismatch (%s != %s)" % (os.path.getsize(part), expect)
    os.replace(part, dest)
    return ""


def ingest(py, r, pdf):
    s = os.path.join(HERE, {"guide": "ingest_guide.py", "cli": "ingest_cli_reference.py",
                            "matrix": "ingest_platform_matrix.py"}[r["mode"]])
    if r["mode"] == "guide":
        cmd = [py, "-X", "utf8", "-I", s, pdf, r["version"], r["book"], DOCS, "--models", r["models"]]
    elif r["mode"] == "cli":
        cmd = [py, "-X", "utf8", "-I", s, pdf, r["version"], DOCS]
    else:
        cmd = [py, "-X", "utf8", "-I", s, pdf, r["version"], DOCS]
    return subprocess.run(cmd).returncode == 0


# ---------------------------------------------------------------- manuals folder
def set_docs_dir(path):
    """Use another folder for the manuals, the PDF reader and the download cache. Returns (ok, message)."""
    global DOCS, CACHE, VENV
    new = os.path.abspath(os.path.expanduser(path))
    try:
        os.makedirs(new, exist_ok=True)
        probe = os.path.join(new, ".write-test")
        open(probe, "w").close()
        os.remove(probe)
    except OSError as e:
        return False, "Cannot write to %s (%s). Choose a folder you can write to." % (new, e.strerror or e)
    try:
        with open(POINTER, "w", encoding="utf-8") as f:
            f.write("" if new == SKILL else new)
    except OSError:
        return False, fix("write")
    DOCS, CACHE, VENV = new, os.path.join(new, ".cache", "pdf"), os.path.join(new, ".venv")
    st = load_state()
    if st.get("installed"):  # keep only what exists in the new place; the rest will be offered again
        st["installed"] = {k: e for k, e in st["installed"].items() if installed(e)}
    st["docs_dir"] = new
    save_state(st)
    return True, new


# ---------------------------------------------------------------- state + automatic updates
def load_state():
    try:
        with open(STATE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_state(st):
    st["skill_dir"] = SKILL          # remembered so any agent can find the skill again, wherever it was put
    st["python"] = sys.executable    # and the Python that worked
    st["docs_dir"] = DOCS            # and where the manuals are
    try:
        with open(STATE, "w", encoding="utf-8") as f:
            json.dump(st, f, indent=1, sort_keys=True)
        return True
    except OSError:
        return False  # read-only folder: updates just fall back to a full check next time


def skey(r):
    return "%s|%s" % (r["book"], r["version"])


def record(st, r, url):
    st.setdefault("installed", {})[skey(r)] = dict(
        book=r["book"], version=r["version"], mode=r["mode"], models=r["models"], page=r["page"],
        url=url, date=time.strftime("%Y-%m-%d"))


_listing_cache = {}


def newest_page(page):
    """Fortinet publishes new patch releases as new pages (7.6.8 -> 7.6.9). Find the newest page for the same
    document inside the same major.minor, using the product listing."""
    m = re.match(r"/document/([^/]+)/(\d+\.\d+\.\d+)/(.+)$", page)
    if not m:
        return page
    prod, ver, slug = m.groups()
    k = (prod, mm(ver))
    if k not in _listing_cache:
        code, body = http_get("%s/product/%s/%s" % (BASE, prod, mm(ver)))
        _listing_cache[k] = body.decode("utf8", "ignore") if code == 200 else ""
    found = set(re.findall(r'href="/document/%s/(\d+\.\d+\.\d+)/%s"' % (re.escape(prod), re.escape(slug)),
                           _listing_cache[k]))
    found = [v for v in found if mm(v) == mm(ver) and vkey(v) > vkey(ver)]
    return "/document/%s/%s/%s" % (prod, max(found, key=vkey), slug) if found else page


def find_updates(st):
    """Compare what is installed with Fortinet's site. Returns [(kind, row, url, size)]. Changes nothing but
    the baseline URL of books that were installed before this state file existed."""
    changes = []
    for k, e in sorted(st.get("installed", {}).items()):
        r = dict(e)
        if not installed(r):
            continue
        old_ver = re.match(r"/document/[^/]+/(\d+\.\d+\.\d+)/", e["page"])
        old_ver = old_ver.group(1) if old_ver else ""
        want = ""
        if e.get("url"):
            want = e["url"].rsplit("/", 1)[-1]
        # only the newest installed version of a book moves forward; older ones (for example the Release Notes of
        # earlier patches) are separate documents and are only checked for a re-issue
        older = any(o["book"] == e["book"] and mm(o["version"]) == mm(e["version"]) and vkey(o["version"]) > vkey(e["version"])
                    for o in st["installed"].values() if installed(o))
        if not e.get("url"):  # baseline: installed before updates existed, take today's file as the reference
            u0, _ = resolve_pdf(e["page"], e.get("pdf", ""))
            if u0:
                e["url"] = u0
                st["installed"][k] = e
            continue
        page = e["page"] if older else newest_page(e["page"])
        new_ver = re.match(r"/document/[^/]+/(\d+\.\d+\.\d+)/", page).group(1) if page != e["page"] else ""
        if new_ver and want and old_ver:
            want = want.replace(old_ver, new_ver)
        url, err = resolve_pdf(page, want)
        if not url:
            continue
        if page != e["page"]:
            patch_keyed = re.fullmatch(r"\d+\.\d+\.\d+", e["version"]) is not None
            row = dict(e, page=page, pdf=url.rsplit("/", 1)[-1], size=0)
            if patch_keyed:
                row["version"] = new_ver
            kind = "NEW" if patch_keyed else "REISSUE"
        elif url != e["url"]:
            row, kind = dict(e, pdf=url.rsplit("/", 1)[-1], size=0), "REISSUE"
        else:
            continue
        code, cl = http_head(url)
        changes.append((kind, dict(row, old_version=e["version"]), url, int(cl) if code == 200 and cl.isdigit() else 0))
    return changes


def have_any_docs(rows):
    return [r for r in rows if installed(r)]


def setup_target(rows, st):
    """The manifest rows the last setup aimed at (see setup_missing)."""
    setup = st.get("setup")
    if setup:
        want = set(setup.get("keys", []))
        return [r for r in rows if skey(r) in want]
    return list(rows)


def setup_missing(rows, st):
    """Books of an interrupted setup that are still not installed (empty list when the setup ran to its end).

    A setup records its target in st["setup"] before downloading and sets "completed" when install_items returns,
    so a run that was killed (closed session, sleep, Ctrl-C) leaves "completed" unset and is resumed next time.
    Books that failed in a run that did complete are not reported again: that run already printed them.
    State from before this field existed: the wizard (which sets auto_update and always uses --all) is treated
    as aiming at the whole manifest."""
    setup = st.get("setup")
    if (setup and setup.get("completed")) or (not setup and "auto_update" not in st):
        return []
    return [r for r in setup_target(rows, st) if not installed(r)]


def mark_setup(keys, completed=False):
    """Record that a run aims at `keys` (completed=False, before downloading) or that a run over `keys` has ended.

    An unfinished earlier setup is merged in, so a smaller run (for example --books X) never hides it, and the
    setup only counts as completed when every book it aims at is installed or was part of the run that just ended."""
    st = load_state()
    old = st.get("setup") or {}
    want = set(keys)
    if old and not old.get("completed"):
        want |= set(old.get("keys", []))
    setup = dict(keys=sorted(want), started=old.get("started") if old and not old.get("completed") else time.strftime("%Y-%m-%d %H:%M"))
    if completed and want <= set(keys) | set(st.get("installed", {})):
        setup["completed"] = time.strftime("%Y-%m-%d %H:%M")
    st["setup"] = setup
    save_state(st)


def cmd_auto(force):
    """Quick, quiet status for Claude to read at the start of a task. First line is always STATE <word>."""
    if os.path.exists(DECLINED):
        print("STATE declined")
        return
    rows = load_manifest()
    st = load_state()
    for r in have_any_docs(rows):  # docs installed by hand or by an older wizard: adopt them as the baseline
        st.setdefault("installed", {}).setdefault(skey(r), dict(
            book=r["book"], version=r["version"], mode=r["mode"], models=r["models"], page=r["page"], pdf=r["pdf"],
            url="", date=""))
    if not st.get("installed"):
        print("STATE needs-setup")
        return
    missing = setup_missing(rows, st)
    if missing:
        print("STATE incomplete")
        print("MISSING %d of %d" % (len(missing), len(setup_target(rows, st))))
        print("AUTO %s" % ("on" if st.get("auto_update") else "off"))
        return
    if not force and time.time() - st.get("last_check", 0) < CHECK_EVERY:
        print("STATE ok")
        return
    if not shutil.which("curl") or http_get(BASE + "/product/fortigate")[0] != 200:
        print("STATE offline")
        return
    changes = find_updates(st)
    st["last_check"] = time.time()
    save_state(st)
    if not changes:
        print("STATE ok")
        return
    print("STATE updates")
    for kind, r, url, size in changes:
        print("%s %s %s -> %s %s" % (kind, r["book"], r["old_version"], r["version"], mb(size)))
    print("TOTAL %s" % mb(sum(c[3] for c in changes)))
    print("AUTO %s" % ("on" if st.get("auto_update") else "off"))


def cmd_update(assume_yes, keep_pdfs):
    st = load_state()
    print("Checking Fortinet's site for new or re-issued documents ...")
    changes = find_updates(st)
    save_state(st)
    if not changes:
        print("Everything is up to date.")
        return
    for kind, r, url, size in changes:
        print("  %-8s %-30s %s -> %s  %s" % (kind, r["book"], r["old_version"], r["version"], mb(size)))
    if not assume_yes and ask("Download and convert these now? [y/N] ").strip().lower() != "y":
        sys.exit("Cancelled. Nothing was changed.")
    py = ensure_pymupdf(assume_yes)
    items = [(r, url, size, "") for _, r, url, size in changes]
    done, failed = install_items(items, py, keep_pdfs)
    st = load_state()
    st["last_check"] = time.time()
    save_state(st)
    print("\nUpdated %d of %d books." % (done, len(items)))
    for f in failed:
        print("  failed: %s %s: %s" % f)


def install_items(items, py, keep_pdfs):
    """Download, convert and record each (row, url, size, err). Returns (done, failed)."""
    st = load_state()
    done, failed = 0, []
    for r, url, size, _ in items:
        name = url.rsplit("/", 1)[-1]
        dest = os.path.join(CACHE, name)
        print("\n[%d/%d] %s %s  (%s)" % (done + len(failed) + 1, len(items), r["book"], r["version"], mb(size)))
        sys.stdout.flush()
        err = download(url, dest, size)
        if err:
            failed.append((r["book"], r["version"], err))
            print("  FAILED:", err)
            continue
        if ingest(py, r, dest):
            done += 1
            record(st, r, url)
            save_state(st)
            if not keep_pdfs:
                os.remove(dest)
        else:
            failed.append((r["book"], r["version"], "conversion failed (PDF kept in .cache/pdf/)"))
    return done, failed


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--all", action="store_true",
                    help="everything in the manifest: all books for FortiOS 7.6 and 8.0 (and the older reference books), no questions about versions")
    ap.add_argument("--version", help="FortiOS version, e.g. 7.6.8 or 8.0.2")
    ap.add_argument("--books", help="comma list of book slugs (default: all that apply)")
    ap.add_argument("--with-optional", action="store_true",
                    help="also model-specific books (6000F/7000F, hyperscale, carrier, modem, VM) and the feature matrix")
    ap.add_argument("--yes", action="store_true", help="do not ask for confirmation")
    ap.add_argument("--force", action="store_true", help="rebuild books that are already installed")
    ap.add_argument("--keep-pdfs", action="store_true", help="keep the PDFs in .cache/pdf/")
    ap.add_argument("--dry-run", action="store_true", help="resolve links and sizes only, download nothing")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--auto", action="store_true",
                    help="quick quiet status for Claude: STATE needs-setup | incomplete | declined | ok | offline | updates (checks Fortinet at most weekly)")
    ap.add_argument("--update", action="store_true", help="download and convert new or re-issued documents of what is installed")
    ap.add_argument("--updates", choices=["on", "off"], help="remember: update the documents automatically (on) or ask (off)")
    ap.add_argument("--estimate", action="store_true", help="offline: number of books and size for --version, nothing contacted")
    ap.add_argument("--dir", metavar="FOLDER",
                    help="store the manuals, the PDF reader and the download cache in FOLDER instead of the skill folder (remembered)")
    ap.add_argument("--decline", choices=["docs", "mcp"],
                    help="remember that the user said no to the manuals or to the device-connection offer (so it is never asked again)")
    ap.add_argument("--accept", choices=["docs", "mcp"], help="forget an earlier 'no' (the setup will be offered again)")
    ap.add_argument("--check", action="store_true",
                    help="check Python, curl, PyMuPDF, disk and network, and print OS-specific fixes; changes nothing")
    a = ap.parse_args()
    rows = load_manifest()
    only_setting = bool(a.updates or a.dir) and not (a.version or a.all or a.books or a.update or a.auto or a.estimate)
    if not a.version:
        a.all = True  # no version given: install everything (7.6 and 8.0), the right books are chosen per device later

    if a.list:
        for r in rows:
            print("%-30s %-7s %-7s %6s  %s" % (r["book"], r["version"], r["mode"], mb(r["size"]), r["models"]))
        return
    if a.status:
        found = False
        for r in rows:
            if installed(r):
                found = True
                print("installed  %-30s %s" % (r["book"], r["version"]))
        if not found:
            print("No Fortinet manuals are installed yet. Run: python3 scripts/fetch_docs.py")
        return
    if a.decline or a.accept:
        f = DECLINED if (a.decline or a.accept) == "docs" else MCP_DECLINED
        try:
            if a.decline:
                open(f, "w").close()
            elif os.path.exists(f):
                os.remove(f)
        except OSError:
            sys.exit(fix("write"))
        print("%s: %s" % (os.path.basename(f), "set" if a.decline else "removed"))
        return
    if a.dir:
        ok_dir, msg = set_docs_dir(a.dir)
        if not ok_dir:
            sys.exit(msg)
        if only_setting and not a.updates:
            print("Manuals folder: %s" % DOCS)
            return
    if a.updates:
        st = load_state()
        st["auto_update"] = a.updates == "on"
        saved = save_state(st)
        if only_setting:
            print("Automatic updates: %s" % a.updates if saved else
                  "Could not save the setting: the skill folder is read-only. Move the skill to a folder you can write to.")
            return
    if a.auto:
        cmd_auto(a.dry_run)  # --auto --dry-run forces a check now
        st = load_state()
        if st and (st.get("skill_dir") != SKILL or st.get("python") != sys.executable):
            save_state(st)  # the folder was moved or renamed, or another Python ran: remember the new place
        print("SKILL_DIR %s" % SKILL)
        print("DOCS_DIR %s" % DOCS)
        print("PYTHON %s" % sys.executable)
        return
    if a.estimate:
        if not a.version and not a.all:
            sys.exit("--estimate needs --all or --version, for example --version 7.6.8")
        sel = list(rows) if a.all else pick(rows, a.version, a.with_optional, set(a.books.split(",")) if a.books else None)
        print("ESTIMATE version=%s books=%d size_mb=%d" % ("all" if a.all else a.version, len(sel),
                                                          sum(r["size"] for r in sel) // 1048576))
        return
    if a.check:
        ok = run_preflight(True)
        print("\nReady." if ok else "\nFix the FAIL lines above, then run the wizard again.")
        sys.exit(0 if ok else 1)
    if a.update:
        if not run_preflight(False):
            sys.exit("\nFix the FAIL lines above, then try again.")
        cmd_update(a.yes, a.keep_pdfs)
        return
    if not a.yes and not a.dir and DOCS == SKILL and not os.environ.get("FORTIGATE_DOCS_DIR") and sys.stdin.isatty():
        ans = ask("Where should the manuals be stored? Press Enter for the default (%s) or type a folder: " % SKILL).strip()
        if ans:
            ok_dir, msg = set_docs_dir(ans)
            if not ok_dir:
                sys.exit(msg)
    if not run_preflight(False):
        sys.exit("\nFix the FAIL lines above, then run the wizard again (check anytime with: %s scripts/fetch_docs.py --check)." % py_cmd())

    if a.all:
        version = "all"
        sel = [r for r in rows if not a.books or r["book"] in set(a.books.split(","))]
    else:
        versions = sorted({r["version"] for r in rows if re.fullmatch(r"\d+\.\d+\.\d+", r["version"])
                           and r["book"] in ("admin-guide", "cli")}, key=vkey)
        version = a.version
        if not version:
            print("Fortinet documents for the fortigate skill.\nFortiOS versions with full coverage: %s" % ", ".join(versions))
            version = ask("Which FortiOS version do you run (e.g. %s)? " % versions[-1], versions[-1]).strip()
        if not re.fullmatch(r"\d+\.\d+(\.\d+)?", version):
            sys.exit("Version must look like 7.6.8")
        if not any(mm(v) == mm(version) for v in versions):
            sys.exit("No manifest entries for FortiOS %s. Known: %s" % (mm(version), ", ".join(versions)))

        with_opt = a.with_optional
        if not a.books and not with_opt and not a.yes:
            with_opt = ask("Also model-specific books (FortiGate 6000F/7000F, hyperscale, carrier, cellular modem, "
                           "VM) and the feature/platform matrix? [y/N] ").strip().lower() == "y"
        sel = pick(rows, version, with_opt, set(a.books.split(",")) if a.books else None)
    target = [skey(r) for r in sel]
    if not a.force:
        sel = [r for r in sel if not installed(r)]
    if not sel:
        if not a.dry_run:
            mark_setup(target, completed=True)
        print("Nothing to do: everything for %s is already installed (use --force to rebuild)." % ("all FortiOS versions" if a.all else "FortiOS " + version))
        return

    print("\nResolving links on docs.fortinet.com ...")
    plan, total = [], 0
    for r in sel:
        url, err = resolve_pdf(r["page"], r["pdf"])
        size = 0
        if url:
            code, cl = http_head(url)
            size = int(cl) if code == 200 and cl.isdigit() else 0
            err = "" if code == 200 else "HTTP %s" % code
        plan.append((r, url, size, err))
        total += size
        print("  %-30s %-7s %7s  %s" % (r["book"], r["version"], mb(size), err or "ok"))
    ok = [p for p in plan if p[1] and not p[3]]
    print("\n%d of %d books reachable, %s to download." % (len(ok), len(plan), mb(total)))
    if a.dry_run:
        return
    if not ok:
        sys.exit("No reachable documents. Check your connection or open https://docs.fortinet.com in a browser.")
    free = shutil.disk_usage(DOCS if os.path.isdir(DOCS) else SKILL).free
    need = 2 * max(p[2] for p in ok) + total // 3 + 300 * 1048576  # biggest PDF twice, converted text, PDF reader
    if free < need:
        sys.exit("Not enough free disk space (%s free, about %s needed). Free some space and run it again." % (mb(free), mb(need)))
    print("The documents are copyright Fortinet, Inc. and are downloaded from Fortinet's own site for your own use.")
    if not a.yes and ask("Download and convert them now? [y/N] ").strip().lower() != "y":
        sys.exit("Cancelled. Nothing was downloaded.")
    py = ensure_pymupdf(a.yes)

    mark_setup(target)  # before downloading: if this run is killed, --auto reports STATE incomplete next time
    done, failed = install_items(ok, py, a.keep_pdfs)
    mark_setup(target, completed=True)
    print("\nDone: %d books converted into references/." % done)
    for f in failed:
        print("  failed: %s %s: %s" % f)
    print("Check with: %s scripts/search_docs.py --books" % py_cmd())


if __name__ == "__main__":
    main()

"""Where the Fortinet manuals live. Shared by every script; reads nothing but two tiny places.

Default: inside the skill folder (references/<book>/<version>/...). The user can choose another folder
(for example a bigger disk): `python3 scripts/fetch_docs.py --dir "D:\\fortinet-docs"`, or set the
environment variable FORTIGATE_DOCS_DIR. The choice is remembered in the file `.docs-dir` in the skill folder.
"""
import os

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POINTER = os.path.join(SKILL, ".docs-dir")


def docs_root():
    d = os.environ.get("FORTIGATE_DOCS_DIR", "").strip()
    if not d:
        try:
            with open(POINTER, encoding="utf-8") as f:
                d = f.read().strip()
        except OSError:
            d = ""
    return os.path.abspath(os.path.expanduser(d)) if d else SKILL


def ref_roots():
    """Folders that contain a references/ directory with books: the manuals folder first, then the skill itself
    (user cheat sheets and study guides live there)."""
    roots = [docs_root()]
    if SKILL not in roots:
        roots.append(SKILL)
    return roots


def shown(path):
    """Path to print: relative to the skill folder when inside it, absolute otherwise."""
    return os.path.relpath(path, SKILL) if os.path.abspath(path).startswith(SKILL + os.sep) else os.path.abspath(path)

#!/usr/bin/env python3
"""Maintainer tool: (re)build scripts/docs_manifest.tsv, the list fetch_docs.py reads.

For each (book, version) the skill uses, it records the Document Library page, resolves the PDF link live
from that page and HEAD-checks it (nothing is downloaded). The PDF URL itself is NOT stored because Fortinet
changes its UUID on every re-issue; fetch_docs.py resolves it again at install time.

  python3 scripts/build_docs_manifest.py            write scripts/docs_manifest.tsv
  python3 scripts/build_docs_manifest.py --check    only report (no write)
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fetch_docs as fd  # noqa: E402

F, P = "fortigate", "fortigate-private-cloud"
GUIDE = "guide"
# (book slug, our version) -> (product, page version, Fortinet slug, mode)
M = {}


def add(book, ver, prod, pver, slug, mode=GUIDE):
    M[(book, ver)] = (prod, pver, slug, mode)


for v in ["7.6.0", "7.6.1", "7.6.2", "7.6.3", "7.6.4", "7.6.5", "7.6.6", "7.6.7", "7.6.8", "8.0.2"]:
    add("release-notes", v, F, v, "fortios-release-notes")
for v in ["7.6.8", "8.0.2"]:
    add("admin-guide", v, F, v, "administration-guide")
    add("log-reference", v, F, v, "fortios-log-message-reference")
    add("hardware-acceleration", v, F, v, "hardware-acceleration")
    add("cli", v, F, v, "cli-reference", "cli")
for v in ["7.6.0", "8.0.0"]:
    add("best-practices", v, F, v, "best-practices")
    add("new-features", v, F, v, "new-features")
    add("ports", v, F, v, "fortios-ports")
for ours, v in [("7.6", "7.6.0"), ("8.0", "8.0.0")]:
    add("troubleshooting-cheatsheet", ours, F, v, "cli-troubleshooting-cheat-sheet")
    add("ztna", ours, F, v, "ztna-reference-guide")
    add("sdwan-new-features", ours, F, v, "sd-wan-new-features")
    add("sdwan-mssp-deploy", ours, F, v, "sd-wan-deployment-for-mssps")
add("sdwan-mssp-architecture", "8.0", F, "8.0.0", "sd-wan-sd-branch-architecture-for-mssps")
add("carrier", "8.0.2", F, "8.0.2", "fortios-carrier")
for v in ["7.6.6", "8.0.0", "8.0.2"]:
    add("fortigate-7000f", v, F, v, "fortigate-7000f-administration-guide")
add("fortigate-6000f", "7.6.6", F, "7.6.6", "fortigate-6000-administration-guide")
for v in ["7.6.6", "7.6.8", "8.0.0", "8.0.2"]:
    add("hyperscale", v, F, v, "hyperscale-firewall-guide")
add("cellular-modem", "n_a", F, "8.0.0", "cellular-modem-operators-manual")
add("cellular-modem-upgrade", "n_a", F, "8.0.0", "cellular-modem-firmware-upgrade-guide")
add("firmware-upgrade", "7.0.0", F, "7.0.0", "firmware-upgrade-guide")
add("vmware-esxi", "8.0", P, "8.0.0", "vmware-esxi-administration-guide")
add("vmware-esxi", "7.2", P, "7.2.0", "vmware-esxi-administration-guide")
add("sdwan-enterprise-architecture", "7.6", F, "7.6.0", "sd-wan-architecture-for-enterprise")
add("sdwan-concept", "7.6", F, "7.6.0", "sd-wan-sd-branch-concept-guide")
add("sdwan-service-bundle", "7.6", F, "7.6.0", "sd-wan-service-bundle-example-guide")
add("ztna-web-apps", "7.6", F, "7.6.3", "ztna-deployment")
add("sslvpn-to-ipsec-migration", "7.6.0", F, "7.6.0", "ssl-vpn-to-ipsec-vpn-migration")
add("ips-architecture", "7.6", F, "7.6.0", "ips-architecture-guide")
add("ngfw-atp-concept", "7.6", F, "7.6.0", "ngfw-atp-concept-guide")
add("amp-architecture", "7.6.0", F, "7.6.0", "amp-architecture-guide")
add("client-web-security", "7.6", F, "7.6.0", "client-web-security-architecture")
add("parallel-path-processing", "7.6.0", F, "7.6.0", "parallel-path-processing-life-of-a-packet")
for v in ["7.6.1", "7.6.4"]:
    add("feature-platform-matrix", v, F, v, "fortios-feature-platform-matrix", "matrix")


def books_tsv():
    """(book, version) -> (models, expected pdf name) from books.tsv."""
    out = {}
    with open(os.path.join(HERE, "books.tsv"), encoding="utf8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            out[(p[1], p[2])] = (p[3], os.path.basename(p[0]))
    return out


def main():
    meta = books_tsv()
    rows, bad = [], []
    for (book, ver), (prod, pver, slug, mode) in sorted(M.items()):
        page = "/document/%s/%s/%s" % (prod, pver, slug)
        models, expect = meta.get((book, ver), ("all", ""))
        if book == "feature-platform-matrix":
            models = "per model"
        url, err = fd.resolve_pdf(page, expect)
        name, size = "", ""
        if url:
            code, cl = fd.http_head(url)
            name = url.rsplit("/", 1)[-1]
            size = cl if code == 200 else ""
            err = "" if code == 200 else "HTTP %s" % code
        flag = "" if (not expect or name.lower() == expect.lower()) else "  (name differs from books.tsv: %s)" % expect
        print("%-30s %-7s %-6s %9s  %s%s" % (book, ver, mode, size or "-", name or err, flag), flush=True)
        if err:
            bad.append((book, ver, err))
        rows.append((book, ver, mode, page, models, name, size))
        time.sleep(0.3)
    if "--check" not in sys.argv:
        with open(fd.MANIFEST, "w", encoding="utf8") as f:
            f.write("# book\tfortios\tmode\tdocument page on docs.fortinet.com\tmodels\tpdf name\tsize bytes\n")
            f.write("# generated by build_docs_manifest.py; the PDF URL is resolved from the page at install time\n")
            for r in rows:
                f.write("\t".join(r) + "\n")
        print("\nwrote", fd.MANIFEST, "(%d rows)" % len(rows))
    if bad:
        print("PROBLEMS:", bad)
        sys.exit(1)


if __name__ == "__main__":
    main()

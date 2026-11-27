#!/usr/bin/env python3
"""Install, check or remove the FortiGate safety hook in a Claude Code settings.json.

The hook (scripts/guard_fortigate.py) runs before every FortiGate MCP tool call (any MCP server whose name
contains "fortigate", for example fortigate-Forti-60E or knight-fortigate-multi-device). It blocks secrets in payloads, config backups into the chat and deleting admin users, and
asks you to approve deletes, management changes and other risky calls. Nothing installs it by itself:
run this script (or ask Claude to run it, after you say yes).

Usage:
  python3 scripts/install_hook.py --status                 show where the hook is installed (no changes)
  python3 scripts/install_hook.py --install                add it to ~/.claude/settings.json (all projects)
  python3 scripts/install_hook.py --install --project DIR  add it to DIR/.claude/settings.json (one project)
  python3 scripts/install_hook.py --install --settings FILE   use another settings file
  python3 scripts/install_hook.py --remove [same options]  remove it again
  python3 scripts/install_hook.py --decline                remember "no, do not offer again" (.hook-declined)

The settings file is backed up to settings.json.bak-fortigate before every change. Other settings are kept.
If you move the skill folder, run --install again (it updates the path). Windows: use `py -3 scripts\\install_hook.py`.
"""
import argparse
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
GUARD = os.path.join(HERE, "guard_fortigate.py")
MATCHER = "mcp__.*[Ff]orti[Gg]ate.*"   # any MCP server with "fortigate" in its name; guard_fortigate.py does the exact check
MARK = "guard_fortigate.py"
DECLINED = os.path.join(SKILL, ".hook-declined")


def command():
    return '"%s" "%s"' % (sys.executable or "python3", GUARD)


def settings_path(a):
    if a.settings:
        return os.path.abspath(os.path.expanduser(a.settings))
    if a.project:
        return os.path.join(os.path.abspath(os.path.expanduser(a.project)), ".claude", "settings.json")
    return os.path.join(os.path.expanduser("~"), ".claude", "settings.json")


def load(p):
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        text = f.read()
    if not text.strip():
        return {}
    try:
        data = json.loads(text)
    except ValueError as e:
        sys.exit("Cannot read %s as JSON (%s). Fix or move it, then run this again. Nothing was changed." % (p, e))
    if not isinstance(data, dict):
        sys.exit("%s is not a JSON object. Nothing was changed." % p)
    return data


def entries(data):
    """(index, entry) of every PreToolUse entry that runs our guard script."""
    pre = (data.get("hooks") or {}).get("PreToolUse") or []
    return [(i, e) for i, e in enumerate(pre)
            if any(MARK in str(h.get("command", "")) for h in (e.get("hooks") or []))]


def save(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.exists(p):
        shutil.copy2(p, p + ".bak-fortigate")
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, p)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--status", action="store_true")
    g.add_argument("--install", action="store_true")
    g.add_argument("--remove", action="store_true")
    g.add_argument("--decline", action="store_true")
    ap.add_argument("--project", metavar="DIR")
    ap.add_argument("--settings", metavar="FILE")
    a = ap.parse_args()

    if a.decline:
        open(DECLINED, "w").close()
        print(".hook-declined: set (the skill will not offer the hook again)")
        return

    if a.status:
        places = [os.path.join(os.path.expanduser("~"), ".claude", "settings.json")]
        if a.project or a.settings:
            places.insert(0, settings_path(a))
        else:
            places.insert(0, os.path.join(os.getcwd(), ".claude", "settings.json"))
        found = False
        for p in dict.fromkeys(places):
            try:
                data = load(p)
            except SystemExit as e:
                print("unreadable  %s  (%s)" % (p, e))
                continue
            es = entries(data)
            if es:
                found = True
                old = [e for _, e in es if e.get("matcher") != MATCHER]
                print("installed  %s%s" % (p, "  (OLD matcher: run --install again to update)" if old else ""))
        if not found:
            print("HOOK not-installed" + ("  (declined earlier)" if os.path.exists(DECLINED) else ""))
        return

    p = settings_path(a)
    data = load(p)
    hooks = data.setdefault("hooks", {})
    pre = hooks.setdefault("PreToolUse", [])
    found = entries(data)
    if a.remove:
        if not found:
            print("Nothing to remove in %s" % p)
            return
        for i, _ in reversed(found):
            del pre[i]
        if not pre:
            del hooks["PreToolUse"]
        if not hooks:
            del data["hooks"]
        save(p, data)
        print("Removed the FortiGate safety hook from %s (backup: %s.bak-fortigate)" % (p, p))
        return

    if not os.path.exists(GUARD):
        sys.exit("guard_fortigate.py not found next to this script: %s" % GUARD)
    entry = {"matcher": MATCHER, "hooks": [{"type": "command", "command": command()}]}
    if found:
        for i, _ in reversed(found):
            del pre[i]
        verb = "Updated"
    else:
        verb = "Installed"
    pre.append(entry)
    save(p, data)
    if os.path.exists(DECLINED):
        os.remove(DECLINED)
    print("%s the FortiGate safety hook in %s" % (verb, p))
    print("It takes effect in a NEW Claude session. Check it any time: python3 scripts/install_hook.py --status")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Static checks that run anywhere python3 runs (CI, Windows, the target machine).

Standard library only. Exits non-zero on the first class of problems it finds and says where.

    python3 tools/check.py

What it checks:
  1. the palette is valid JSON with every colour as #rrggbb
  2. no source file under src/ writes a colour by hand: colours come from the palette as {{tokens}}
  3. the build runs, and a second build gives byte-identical output (install.sh relies on that)
  4. every generated JSON, SVG, XML and desktop/INI-style file parses
  5. no {{token}} is left unsubstituted in the build output

It cannot check how the theme looks: that needs Plasma (see README, "Development").
"""

import configparser
import hashlib
import json
import os
import re
import subprocess
import sys
import xml.dom.minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
HEX = re.compile(r"#[0-9a-fA-F]{6}\b")
TOKEN = re.compile(r"\{\{[a-z_]+\}\}")
TEXT_EXT = (".css", ".qml", ".js", ".svg", ".json", ".xml", ".desktop", ".theme", ".colors", ".conf")

problems = []


def fail(msg):
    problems.append(msg)


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def walk(top):
    for root, _, files in os.walk(top):
        for f in sorted(files):
            yield os.path.join(root, f)


def check_palette():
    path = os.path.join(ROOT, "palette", "my-kde.json")
    with open(path, encoding="utf-8") as f:
        p = json.load(f)
    sets = [("", p)] + [("variants.%s." % n, v) for n, v in p.get("variants", {}).items()]
    for where, v in sets:
        for k, val in v["colors"].items():
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", val):
                fail("%s: %scolors.%s is not #rrggbb: %r" % (rel(path), where, k, val))
        for kind in ("normal", "bright"):
            if len(v["ansi"][kind]) != 8 or not all(re.fullmatch(r"#[0-9a-fA-F]{6}", x) for x in v["ansi"][kind]):
                fail("%s: %sansi.%s needs 8 #rrggbb colours" % (rel(path), where, kind))
        if set(v["colors"]) != set(p["colors"]):
            fail("%s: %scolors must have the same keys as colors" % (rel(path), where))
        for role, token in v.get("roles", {}).items():
            if token not in v["colors"]:
                fail("%s: %sroles.%s names no colour: %r" % (rel(path), where, role, token))


def check_sources():
    # the wallpaper's SOURCE.md and the fonts' licences are prose, not theme sources
    for path in walk(os.path.join(ROOT, "src")):
        if not path.endswith(TEXT_EXT):
            continue
        with open(path, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                m = HEX.search(line)
                if m:
                    fail("%s:%d: colour written by hand (%s); use a palette {{token}}" % (rel(path), n, m.group()))


def digest_build():
    h = {}
    for path in walk(BUILD):
        with open(path, "rb") as f:
            h[rel(path)] = hashlib.sha256(f.read()).hexdigest()
    return h


def build():
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build.py")], capture_output=True, text=True)
    if r.returncode != 0:
        fail("tools/build.py failed:\n" + r.stdout + r.stderr)
        return None
    return digest_build()


def check_output():
    for path in walk(BUILD):
        name = rel(path)
        if not path.endswith(TEXT_EXT) and not name.endswith(("colorscheme", "profile")):
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if TOKEN.search(text):
            fail("%s: unsubstituted %s" % (name, TOKEN.search(text).group()))
        try:
            if path.endswith(".json") or text.lstrip().startswith("{"):  # Kate's .theme is JSON
                json.loads(text)
            elif path.endswith((".svg", ".xml")):
                xml.dom.minidom.parseString(text.encode("utf-8"))
            elif path.endswith((".desktop", ".theme", ".colors", ".colorscheme", ".profile")):
                cp = configparser.RawConfigParser(strict=False, interpolation=None)
                cp.optionxform = str
                cp.read_string(text)
        except Exception as e:  # noqa: BLE001 - any parse error is the finding
            fail("%s: does not parse: %s" % (name, e))


def main():
    check_palette()
    check_sources()
    first = build()
    if first is not None:
        second = build()
        if second is not None and first != second:
            changed = sorted(k for k in set(first) | set(second) if first.get(k) != second.get(k))
            fail("build is not deterministic, these differ between two runs: " + ", ".join(changed[:10]))
        check_output()
    if problems:
        print("check: %d problem(s)" % len(problems))
        for p in problems:
            print("  - " + p)
        return 1
    print("check: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Konsole without its toolbars (option A of the Konsole layout canvas, 2026-12-16, the user:
"not professional"): the title bar, the tabs when there are two or more, and the terminal.

    konsole_ui.py apply    write our copies of Konsole's konsoleui.rc and sessionui.rc (a file the
                           user made is left alone); install.sh records ours, --uninstall removes them

Konsole keeps whether a toolbar shows inside each window's saved state, which an open window writes
back when it closes, so a setting would not hold. The toolbars are taken out of Konsole's own XMLGUI
files instead: they are read from Konsole's library (Qt resources, zstd frames), every <ToolBar>
is cut out and the rest is kept as it is, at the same version, in ~/.local/share/kxmlgui5/konsole/,
which KXMLGUI reads before the built-in file. When a Konsole update raises a file's version, KXMLGUI
takes the newer built-in one (the toolbars come back, nothing breaks) until the next install
writes our copy again. The menus stay: Ctrl+Shift+M or the terminal's right-click shows the menu bar.

Prints one line per result for install.sh: "own<TAB>path" (ours, keep in the manifest),
"write<TAB>path", "warn<TAB>message". Standard library only (compression.zstd: Python 3.14+).
"""
import glob
import os
import re
import sys

HOME = os.path.expanduser("~")
DATA = os.environ.get("XDG_DATA_HOME") or os.path.join(HOME, ".local/share")
DIR = os.path.join(DATA, "kxmlgui5", "konsole")
FILES = {"konsole": "konsoleui.rc", "session": "sessionui.rc"}
MARK = "<!-- my-kde: Konsole's own file without its toolbars, written by install.sh (src/konsole/konsole_ui.py) -->"
LIBS = ("/usr/lib64/libkonsoleprivate.so.*", "/usr/lib/libkonsoleprivate.so.*",
        "/usr/lib/*-linux-gnu/libkonsoleprivate.so.*")


def builtin():
    """{gui name: text} for Konsole's main window and session files, from its library"""
    try:
        from compression import zstd
    except ImportError:
        return None
    libs = [p for pat in LIBS for p in glob.glob(pat) if not os.path.islink(p)]
    found = {}
    for lib in libs:
        data = open(lib, "rb").read()
        for m in re.finditer(rb"\x28\xb5\x2f\xfd", data):
            try:
                text = zstd.ZstdDecompressor().decompress(data[m.start():m.start() + (1 << 20)])
            except Exception:
                continue
            g = re.search(rb'<gui name="(\w+)" version="\d+"', text[:400])
            if g and g.group(1).decode() in FILES:
                found[g.group(1).decode()] = text.decode("utf-8")
        if len(found) == len(FILES):
            break
    return found


def ours(path):
    try:
        return MARK in open(path, encoding="utf-8").read()
    except OSError:
        return False


def apply():
    files = builtin()
    if files is None:
        print("warn\tKonsole keeps its toolbars: this Python has no compression.zstd (3.14+)")
        return
    if len(files) < len(FILES):
        print("warn\tKonsole keeps its toolbars: its XMLGUI files were not found in its library")
        return
    os.makedirs(DIR, exist_ok=True)
    for name, text in files.items():
        path = os.path.join(DIR, FILES[name])
        if os.path.exists(path) and not ours(path):
            print("warn\t%s is your own (toolbars edited in Konsole): left as it is" % path)
            continue
        cut = re.sub(r"\n[ \t]*<ToolBar\b.*?</ToolBar>[ \t]*", "", text, flags=re.S)
        cut = cut.replace('<!DOCTYPE gui SYSTEM "kpartgui.dtd">', '<!DOCTYPE gui SYSTEM "kpartgui.dtd">\n' + MARK, 1)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if cut != old:
            with open(path, "w", encoding="utf-8") as f:
                f.write(cut)
            print("write\t%s" % path)
        print("own\t%s" % path)


if __name__ == "__main__":
    {"apply": apply}[sys.argv[1]]()

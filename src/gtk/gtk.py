#!/usr/bin/env python3
"""Put my-kde's GTK layer into the user's gtk.css, or take it out again.

KDE writes ~/.config/gtk-{3,4}.0/gtk.css as one line, @import 'colors.css', and only rewrites
colors.css when the colour scheme changes; rules after the import are left alone and loaded by
every GTK app at user priority, over Breeze GTK. Our rules sit between two marker lines, so
applying again replaces them and removing takes out exactly those lines.

    gtk.py apply FILE.css   write FILE.css's rules into both gtk.css files (prints "changed")
    gtk.py remove           take our rules out; a gtk.css left empty is deleted
"""
import os
import sys

BEGIN = "/* my-kde: begin (written by install.sh, removed by ./install.sh --uninstall) */"
END = "/* my-kde: end */"
IMPORT = "@import 'colors.css';"


def targets():
    conf = os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.path.expanduser("~"), ".config")
    return [os.path.join(conf, d, "gtk.css") for d in ("gtk-3.0", "gtk-4.0")]


def strip(text):
    """The file without our block (and the blank line we put before it)."""
    if BEGIN not in text:
        return text
    head, rest = text.split(BEGIN, 1)
    tail = rest.split(END, 1)[1] if END in rest else ""
    return head.rstrip("\n") + ("\n" if head.strip() else "") + tail.lstrip("\n")


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None


def save(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def apply(css):
    with open(css, encoding="utf-8") as f:
        block = f.read().strip("\n")
    changed = False
    for path in targets():
        old = read(path)
        base = strip(old) if old is not None else IMPORT + "\n"
        new = base.rstrip("\n") + "\n\n" + BEGIN + "\n" + block + "\n" + END + "\n"
        if new != old:
            save(path, new)
            changed = True
    if changed:
        print("changed")


def remove():
    for path in targets():
        old = read(path)
        if old is None or BEGIN not in old:
            continue
        new = strip(old)
        if new.strip():
            save(path, new)
        else:
            os.remove(path)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "apply":
        apply(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] == "remove":
        remove()
    else:
        sys.exit(__doc__)

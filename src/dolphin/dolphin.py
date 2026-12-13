#!/usr/bin/env python3
"""Dolphin as a developer's commander: the parts that are not single config keys.

    dolphin.py apply   STATE_DIR   save what it changes (once) to STATE_DIR/dolphin, then change it
    dolphin.py restore STATE_DIR   put the saved values back

What it changes:
  - keyboard shortcuts, Midnight/Total Commander style, through Dolphin's own ui.rc override
    (~/.local/share/kxmlgui5/dolphin/dolphinui.rc, ActionProperties). A file the user already has is
    edited in place, so their toolbar customisations stay.
  - the view button (icons / compact / details, zoom, sort) leaves the toolbar. It is a split button
    with an arrow (its icon part switches the mode, only the arrow opens the menu), and the hamburger
    menu takes in every action the toolbar does not show: the view choices then open from there with
    one click, no arrow (the user's pick, 2026-12-11). Only in Dolphin's own full copy of the file, which it writes on its first start
    after the shortcuts are merged: on a fresh system the install starts Dolphin once off screen for it.
  - up goes after forward, into the empty space left of the path (the path stays aligned with the file
    view, so that space is otherwise bare; the user's pick, 2026-12-11). Home went with it at first and
    was dropped once the places panel closed: the path's own places button already starts with home.
  - the Remote and Recent sections of the places list are hidden (~/.local/share/user-places.xbel,
    shared with the file dialogs).

  - the places panel starts closed, once: the window gets all its width for the two panes, and F9 brings
    the panel back (the user's pick, 2026-12-12; navigation is back/forward/up/home and Ctrl+L). Done
    once, so a panel the user opens later stays open across install runs. It edits Dolphin's saved
    window state (~/.local/state/dolphinstaterc), which exists only after Dolphin's first start and
    which Dolphin rewrites on quit: with Dolphin running this step waits for the next run. Where
    Dolphin never ran, it is started once off screen first so that file (and the full ui.rc the
    toolbar change needs) exists, and a new user's first Dolphin is already ours.

  - every folder's view (details, folders first, dot files, the four columns): Dolphin's global view
    properties. Dolphin 24.05+ keeps them in an extended attribute of
    ~/.local/share/dolphin/view_properties/global (user.kde.fm.viewproperties#1) and moves an old
    .directory file there, deleting the file; a .directory written next to it is then ignored. This
    edits the attribute, or the .directory file where the file system has no extended attributes.
    The value it replaces is saved once and put back on restore.

The other side panels stay as Dolphin has them: the folder tree on Shift+F7 and the terminal on F4, both
closed until asked for (the user tried the tree and dropped it twice, 2026-12-11 and 2026-12-12).

Standard library only. Dolphin must be restarted to see the changes.
"""
import base64
import configparser
import errno
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

HOME = os.path.expanduser("~")
DATA = os.environ.get("XDG_DATA_HOME") or os.path.join(HOME, ".local/share")
UI_RC = os.path.join(DATA, "kxmlgui5/dolphin/dolphinui.rc")
PLACES = os.path.join(DATA, "user-places.xbel")
STATE_RC = os.path.join(os.environ.get("XDG_STATE_HOME") or os.path.join(HOME, ".local/state"),
                        "dolphinstaterc")

# Commander keys. Dolphin's own uses of these keys move: reload stays on Ctrl+R, the location bar on
# Ctrl+L, the folder panel goes to Shift+F7. F2 rename, F3 split, F4 terminal and F9 places are
# Dolphin's defaults already.
SHORTCUTS = {
    "copy_to_inactive_split_view": "F5; Shift+F5",
    "move_to_inactive_split_view": "F6; Shift+F6",
    "create_dir": "F7; F10",
    "movetotrash": "F8; Del",
    "focus_inactive_split_view": "Tab",
    "view_redisplay": "Ctrl+R",
    "replace_location": "Ctrl+L",
    "editable_location": "",
    "show_folders_panel": "Shift+F7",
}

HIDDEN_GROUPS = ("Remote", "RecentlySaved")

def _ui_values():
    """name -> shortcut attribute (None when absent) for our actions, as the file is now."""
    if not os.path.exists(UI_RC):
        return None
    vals = {n: None for n in SHORTCUTS}
    for p in ET.parse(UI_RC).getroot().findall("ActionProperties"):
        if p.get("scheme", "Default") == "Default":
            for a in p.findall("Action"):
                if a.get("name") in vals:
                    vals[a.get("name")] = a.get("shortcut")
    return vals


def _places_values():
    if not os.path.exists(PLACES):
        return None
    text = open(PLACES, encoding="utf-8", newline="").read()
    vals = {}
    for g in HIDDEN_GROUPS:
        m = re.search(r"<GroupState-%s-IsHidden>([^<]*)</" % g, text)
        vals[g] = m.group(1) if m else None
    return vals


def backup(state):
    """Save, once and before the first change, only what we change: the shortcut of each action we
    set and the hidden flag of each places section. Everything else the user does
    later (toolbar edits, new places) survives an uninstall."""
    d = os.path.join(state, "dolphin")
    if os.path.isdir(d):
        return
    os.makedirs(d)
    with open(os.path.join(d, "values.json"), "w") as f:
        json.dump({"ui": _ui_values(), "places": _places_values()}, f)


def restore(state):
    d = os.path.join(state, "dolphin")
    if not os.path.isdir(d):
        return
    vals = json.load(open(os.path.join(d, "values.json")))
    if any(os.path.exists(os.path.join(d, f)) for f in ("toolbar-moved", "toolbar-added")):
        _toolbar_back(state)
    if os.path.exists(os.path.join(d, "places-closed")):
        _dock("placesDock", True)
    _viewprops_back(state)
    if os.path.exists(UI_RC):
        if vals["ui"] is None:
            # the file was ours from the start: drop our actions, keep whatever Dolphin added
            vals["ui"] = {n: None for n in SHORTCUTS}
        tree = ET.parse(UI_RC)
        for p in tree.getroot().findall("ActionProperties"):
            for a in list(p.findall("Action")):
                n = a.get("name")
                if n not in vals["ui"]:
                    continue
                if vals["ui"][n] is None:
                    a.attrib.pop("shortcut", None)
                    if len(a.attrib) == 1:
                        p.remove(a)
                else:
                    a.set("shortcut", vals["ui"][n])
        gui = tree.getroot()
        if all(c.tag == "ActionProperties" and len(c) == 0 for c in gui):
            os.remove(UI_RC)  # only our empty shell is left: Dolphin never wrote into it
        else:
            _write_ui(tree)
    if vals["places"] and os.path.exists(PLACES):
        text = open(PLACES, encoding="utf-8", newline="").read()
        for g, v in vals["places"].items():
            tag = "GroupState-%s-IsHidden" % g
            if v is None:
                text = re.sub(r"\s*<%s>[^<]*</%s>" % (tag, tag), "", text)
            else:
                text = re.sub(r"<%s>[^<]*</%s>" % (tag, tag), "<%s>%s</%s>" % (tag, v, tag), text)
        with open(PLACES, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    shutil.rmtree(d)


def _write_ui(tree):
    os.makedirs(os.path.dirname(UI_RC), exist_ok=True)
    ET.indent(tree, " ")
    with open(UI_RC, "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0"?>\n<!DOCTYPE gui SYSTEM "kpartgui.dtd">\n')
        f.write(ET.tostring(tree.getroot(), encoding="unicode") + "\n")


def shortcuts():
    if os.path.exists(UI_RC):
        tree = ET.parse(UI_RC)
        gui = tree.getroot()
    else:
        # A lower version than Dolphin's own: KXMLGUI keeps Dolphin's menus and toolbar and merges in
        # only these action properties (it then rewrites the file as a full copy).
        gui = ET.Element("gui", {"name": "dolphin", "version": "1"})
        tree = ET.ElementTree(gui)
    props = None
    for p in gui.findall("ActionProperties"):
        if p.get("scheme", "Default") == "Default":
            props = p
    if props is None:
        props = ET.SubElement(gui, "ActionProperties", {"scheme": "Default"})
    have = {a.get("name"): a for a in props.findall("Action")}
    changed = False
    for name, keys in SHORTCUTS.items():
        a = have.get(name)
        if a is None:
            a = ET.SubElement(props, "Action", {"name": name})
        if a.get("shortcut") != keys:
            a.set("shortcut", keys)
            changed = True
    if changed:
        _write_ui(tree)
    return changed


def _toolbar(tree):
    for tb in tree.getroot().findall("ToolBar"):
        if tb.get("name") == "mainToolBar":
            return tb
    return None


VIEW_DIR = os.path.join(DATA, "dolphin/view_properties/global")
VIEW_ATTR = "user.kde.fm.viewproperties#1"
VIEW_FILE = os.path.join(VIEW_DIR, ".directory")
VIEWPROPS = {
    ("Dolphin", "ViewMode"): "1",
    ("Dolphin", "ZoomLevel"): "0",
    ("Dolphin", "SortFoldersFirst"): "true",
    ("Dolphin", "VisibleRoles"):
        "Details_text,Details_size,Details_modificationtime,Details_permissions,CustomizedDetails",
    ("Settings", "HiddenFilesShown"): "true",
}


def _xattr_get():
    """The attribute's text; '' when unset; None when the file system has no extended attributes."""
    try:
        return os.getxattr(VIEW_DIR, VIEW_ATTR).decode("utf-8")
    except AttributeError:  # not Linux
        return None
    except OSError as e:
        if e.errno in (errno.ENODATA, getattr(errno, "ENOATTR", errno.ENODATA)):
            return ""
        if e.errno in (errno.ENOTSUP, errno.EOPNOTSUPP):
            return None
        raise


def _ini(text):
    cp = configparser.RawConfigParser(strict=False, interpolation=None, delimiters=("=",))
    cp.optionxform = str
    cp.read_string(text)
    return cp


def _ini_text(cp):
    out = io.StringIO()
    cp.write(out, space_around_delimiters=False)
    return out.getvalue().rstrip("\n") + "\n"


def viewprops(state):
    """Set the global view properties (VIEWPROPS) where Dolphin reads them."""
    os.makedirs(VIEW_DIR, exist_ok=True)
    attr = _xattr_get()
    have_file = os.path.exists(VIEW_FILE)
    file_text = open(VIEW_FILE, encoding="utf-8").read() if have_file else None
    saved = os.path.join(state, "dolphin", "viewprops.json")
    if not os.path.exists(saved):
        with open(saved, "w") as f:
            json.dump({"attr": attr, "file": file_text}, f)
    # Dolphin reads the attribute when it is set, else the file (and moves it into the attribute)
    base = attr if attr else (file_text or "")
    cp = _ini(base)
    for (group, key), value in VIEWPROPS.items():
        if not cp.has_section(group):
            cp.add_section(group)
        cp.set(group, key, value)
    if attr is None:
        if _ini_text(_ini(base)) == _ini_text(cp) and have_file:
            return False
        with open(VIEW_FILE, "w", encoding="utf-8") as f:
            f.write(_ini_text(cp))
        return True
    if attr and _ini_text(_ini(attr)) == _ini_text(cp):
        return False
    os.setxattr(VIEW_DIR, VIEW_ATTR, _ini_text(cp).encode("utf-8"))
    return True


def _viewprops_back(state):
    saved = os.path.join(state, "dolphin", "viewprops.json")
    if not os.path.exists(saved):
        return
    old = json.load(open(saved))
    if old["attr"] is not None:
        if old["attr"]:
            os.setxattr(VIEW_DIR, VIEW_ATTR, old["attr"].encode("utf-8"))
        elif _xattr_get():
            os.removexattr(VIEW_DIR, VIEW_ATTR)
    if old["file"] is not None:
        with open(VIEW_FILE, "w", encoding="utf-8") as f:
            f.write(old["file"])
    elif old["attr"] is None and os.path.exists(VIEW_FILE):
        os.remove(VIEW_FILE)


# Buttons put into the gap between forward and the path (Dolphin keeps the path aligned with the file
# view, so the space left of it is empty otherwise): up a folder. Home was here too until the places
# panel closed (2026-12-12): Dolphin then puts a places button, home first, at the start of each path.
ADDED = ("go_up",)


def toolbar(state):
    """Take the view button off the toolbar and put up and home after forward. Each change is
    flagged in STATE_DIR so an uninstall undoes only what was done here."""
    if not os.path.exists(UI_RC):
        return False
    tree = ET.parse(UI_RC)
    tb = _toolbar(tree)
    if tb is None:
        return False
    d = os.path.join(state, "dolphin")
    acts = {c.get("name"): c for c in tb if c.tag == "Action"}
    changed = False
    if "view_settings" in acts:
        tb.remove(acts["view_settings"])
        open(os.path.join(d, "toolbar-moved"), "w").close()
        changed = True
    path = os.path.join(d, "toolbar-added")
    old = open(path).read().split() if os.path.exists(path) else []
    gone = [n for n in old if n not in ADDED]
    if gone:
        # buttons an earlier version added and this one no longer does
        for n in gone:
            if n in acts:
                tb.remove(acts.pop(n))
        old = [n for n in old if n in ADDED]
        with open(path, "w") as f:
            f.write(" ".join(old) + "\n")
        changed = True
    if "go_forward" in acts:
        at = list(tb).index(acts["go_forward"]) + 1
        added = []
        for name in ADDED:
            el = acts.get(name)
            if el is None:  # an Element with no children is falsy: compare with None
                el = ET.Element("Action", {"name": name})
                tb.insert(at, el)
                added.append(name)
            at = list(tb).index(el) + 1
        if added:
            with open(path, "w") as f:
                f.write(" ".join(sorted(set(old + added))) + "\n")
            changed = True
    if changed:
        _write_ui(tree)
    return changed


def _toolbar_back(state):
    """Undo toolbar(): drop the buttons it added, put the view button back after forward."""
    if not os.path.exists(UI_RC):
        return
    tree = ET.parse(UI_RC)
    tb = _toolbar(tree)
    if tb is None:
        return
    d = os.path.join(state, "dolphin")
    path = os.path.join(d, "toolbar-added")
    added = open(path).read().split() if os.path.exists(path) else []
    for c in [c for c in tb if c.tag == "Action" and c.get("name") in added]:
        tb.remove(c)
    acts = [c for c in tb if c.tag == "Action"]
    names = [a.get("name") for a in acts]
    if (os.path.exists(os.path.join(d, "toolbar-moved")) and "view_settings" not in names
            and "go_forward" in names):
        view = ET.Element("Action", {"name": "view_settings"})
        tb.insert(list(tb).index(acts[names.index("go_forward")]) + 1, view)
    _write_ui(tree)


def _dock(name, shown):
    """Set a dock's shown flag in the saved window state (QMainWindow::saveState: each dock is its
    object name as a QString, then a flags byte, 1 = shown). Returns True when the flag changed."""
    if not os.path.exists(STATE_RC):
        return False
    text = open(STATE_RC, encoding="utf-8", newline="").read()
    m = re.search(r"^State=(\S+)$", text, re.M)
    if not m:
        return False
    data = bytearray(base64.b64decode(m.group(1)))
    key = name.encode("utf-16-be")
    i = data.find(key)
    if i < 0:
        return False
    i += len(key)
    if data[i] == int(shown):
        return False
    data[i] = int(shown)
    text = text[:m.start(1)] + base64.b64encode(bytes(data)).decode() + text[m.end(1):]
    with open(STATE_RC, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return True


def _running():
    try:
        return subprocess.run(["pgrep", "-x", "dolphin"], stdout=subprocess.DEVNULL).returncode == 0
    except OSError:
        return False


def _primed():
    """Dolphin has written its own files: the full ui.rc (with the toolbar) and the window state."""
    if not os.path.exists(STATE_RC) or not os.path.exists(UI_RC):
        return False
    try:
        return _toolbar(ET.parse(UI_RC)) is not None
    except ET.ParseError:
        return False


def prime():
    """On a system where Dolphin never ran, the toolbar and the places panel exist only after its
    first start (it then turns our ui.rc stub into a full copy and saves its window state), so the
    first Dolphin a new user opened still had Dolphin's own toolbar and panel. Start it once,
    off screen, until both files are there, then stop it: everything applies in the same run."""
    if _primed() or _running() or not shutil.which("dolphin"):
        return False
    env = dict(os.environ, QT_QPA_PLATFORM="offscreen")
    proc = subprocess.Popen(["dolphin", "--new-window", HOME], env=env,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(100):
            if _primed():
                break
            time.sleep(0.1)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
    return _primed()


def panel(state):
    """Close the places panel, once. 'later' when Dolphin runs (it would write its state back)."""
    flag = os.path.join(state, "dolphin", "places-closed")
    if os.path.exists(flag) or not os.path.exists(STATE_RC):
        return False
    if _running():
        return "later"
    _dock("placesDock", False)
    open(flag, "w").close()
    return True


def places():
    if not os.path.exists(PLACES):
        return False
    text = open(PLACES, encoding="utf-8", newline="").read()
    changed = False
    for g in HIDDEN_GROUPS:
        tag = "GroupState-%s-IsHidden" % g
        new, n = re.subn(r"<%s>[^<]*</%s>" % (tag, tag), "<%s>true</%s>" % (tag, tag), text)
        if n == 0:
            # the group state lives next to the other ones, in the root's KDE metadata
            m = re.search(r"(\s*)<GroupState-[A-Za-z]+-IsHidden>", text)
            if not m:
                continue
            new = text[:m.start()] + "%s<%s>true</%s>" % (m.group(1), tag, tag) + text[m.start():]
        if new != text:
            text, changed = new, True
    if changed:
        with open(PLACES, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    return changed


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("apply", "restore"):
        sys.exit(__doc__)
    state = sys.argv[2]
    if sys.argv[1] == "restore":
        restore(state)
        return
    backup(state)
    done = []
    # shortcuts first: prime() needs the ui.rc stub for Dolphin to turn into a full copy
    for n, f in (("shortcuts", shortcuts), ("places", places), ("first start", prime),
                 ("toolbar", lambda: toolbar(state)),
                 ("panel", lambda: panel(state)), ("views", lambda: viewprops(state))):
        r = f()
        if r == "later":
            done.append("places panel waits: quit Dolphin and run again")
        elif r:
            done.append(n)
    print(", ".join(done))


if __name__ == "__main__":
    main()

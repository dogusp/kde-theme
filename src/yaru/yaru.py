#!/usr/bin/env python3
"""Ubuntu's Yaru icons for my-kde (standard library only).

    yaru.py unpack DEB CACHE_DIR   unpack Ubuntu 26.04's own icon package (kept in the repository,
                                   checked against its sha256) once; prints the folder holding Yaru, ...
    yaru.py layer ICONS_DIR OUT    write the symbolic layer (my-kde-symbolic) for the Yaru themes
                                   in ICONS_DIR into OUT
    yaru.py apps ICONS_DIR THEME   give a variant's icon theme (THEME, an index.theme folder) Yaru's
                                   app icons under the names KDE's own apps ask for (APP_NAMES)

The theme draws no icons of its own: every icon is Yaru's. Two things keep Yaru whole under KDE.

Yaru's monochrome icons are grey files that GTK repaints in the text colour; KDE does that only for
icons that carry its ColorScheme-Text class. The layer holds each of them again with that class.

KDE applications ask for plain names (edit-copy, tab-new) where GNOME ones ask for -symbolic names,
and Yaru draws most actions only as -symbolic. The layer gives those plain names Yaru's symbolic
drawing, and does so too where Yaru's plain action icon is a legacy full-colour one, so a toolbar
reads as Ubuntu's own applications do. KDE looks an icon up theme by theme and, inside each,
shortens a missing name (window-close, then window), so a short name in the layer would answer for
a longer one Yaru has: such names are left out.
"""

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

VERSION = "26.04.5.1ubuntu"
DEB = "yaru-theme-icon_%s_all.deb" % VERSION
SHA256 = "d0269daa895d85a72948995497a0848ab3bd6138df59b52c21a814ccf4c7b0a6"
LAYER = "my-kde-symbolic"
# contexts whose plain icons are toolbar actions: there Yaru's symbolic drawing is the one Ubuntu shows
ACTION_CONTEXTS = {"actions", "ui", "legacy"}
# KDE names Yaru has no icon for (or only a legacy full-colour action one), given the Yaru drawing
# that means the same (KDE name: Yaru name, without -symbolic)
KDE_NAMES = {
    "view-right-close": "window-close", "view-left-close": "window-close", "view-close": "window-close",
    "tab-close": "window-close", "view-left-new": "sidebar-show",
    "view-split-left-right": "sidebar-show-right", "view-right-new": "sidebar-show-right",
    "view-split-top-bottom": "sidebar-show-right",
    # Yaru has no top-bottom split, and its view-dual is a book (two-page reading)
    "edit-clear-locationbar-ltr": "edit-clear", "edit-clear-locationbar-rtl": "edit-clear-rtl",
    "edit-clear-history": "edit-clear-all", "view-filter": "nautilus-search-filters",
    "bookmarks": "user-bookmarks", "dialog-ok": "object-select", "dialog-ok-apply": "object-select",
    "dialog-cancel": "process-stop", "dialog-close": "window-close",
    "view-list-details": "view-list", "view-list-icons": "view-grid", "view-list-tree": "view-list",
    "view-preview": "image-x-generic", "view-hidden": "view-reveal", "view-visible": "view-reveal",
    "document-open-folder": "folder-open", "configure": "emblem-system",
    "configure-shortcuts": "preferences-desktop-keyboard-shortcuts", "configure-toolbars": "view-more",
    "application-menu": "open-menu", "help-contents": "help-browser", "edit-rename": "document-edit",
    "go-parent-folder": "go-up",
    # Dolphin and KIO (2026-12-14, the names its toolbar and menus asked Breeze for)
    "trash-empty": "user-trash", "dialog-scripts": "utilities-terminal", "show-menu": "open-menu",
    "view-sort": "view-sort-ascending", "view-choose": "view-grid", "view-group": "view-list-bullet",
    "swap-panels": "object-flip-horizontal", "tab-detach": "window-new", "emblem-warning": "dialog-warning",
    "data-warning": "dialog-warning", "error": "dialog-error", "object-locked": "changes-prevent",
    "object-unlocked": "changes-allow", "media-mount": "drive-harddisk", "open-for-editing": "document-edit",
    "view-sidetree": "view-sidebar", "zoom-fit-width": "zoom-fit-best", "zoom-fit-height": "zoom-fit-best",
    "zoom-fit-page": "zoom-fit-best", "view-calendar": "x-office-calendar",
    "view-calendar-day": "x-office-calendar", "rating-unrated": "non-starred",
    "dialog-icon-preview": "image-x-generic",
    # the tray and the panel
    "update-none": "software-updates", "update-low": "software-update-available",
    "update-medium": "software-update-available", "update-high": "software-update-urgent",
    "klipper": "edit-paste", "brightness-high": "display-brightness", "brightness-low": "display-brightness",
    "video-display-brightness": "display-brightness", "arrow-down": "pan-down", "arrow-up": "pan-up",
    "arrow-left": "pan-start", "arrow-right": "pan-end", "notifications": "preferences-system-notifications",
    "edit-delete-remove": "list-remove",
    # Plasma's own tray icons, by the names its applets ask for (2026-12-15: the bell, Bluetooth and
    # night light fell through to Breeze's thin line drawings beside Yaru's, the user saw two sets).
    # Notifications: Yaru draws one bell, for every state; Plasma counts unread ones on it.
    "notification-active": "preferences-system-notifications",
    "notification-inactive": "preferences-system-notifications",
    "notification-progress-active": "preferences-system-notifications",
    "notification-progress-inactive": "preferences-system-notifications",
    # Bluetooth: on (with or without a device) and off, as Ubuntu's top bar shows them. The popup's
    # header asks for preferences-system-bluetooth-symbolic; the plain name stays Yaru's Settings icon
    "network-bluetooth": "bluetooth-active", "network-bluetooth-activated": "bluetooth-active",
    "network-bluetooth-inactive": "bluetooth-disabled", "preferences-system-bluetooth": "bluetooth-active",
    # night light: on, off, and on but resting through the day (a sun, as Breeze draws it)
    "redshift-status-on": "night-light", "redshift-status-off": "night-light-disabled",
    "redshift-status-day": "weather-clear",
    # the network (plasma-nm): wired, flight mode and Wi-Fi by its signal in steps of twenty, the
    # tray's -connected- names and the list's own, -locked for a secured network
    "network-wired-activated": "network-wired", "network-unavailable": "network-offline",
    "network-wireless-disconnected": "network-wireless-offline", "network-wireless-on": "network-wireless",
    "network-wireless-off": "network-wireless-disabled", "network-flightmode-on": "airplane-mode",
    "network-flightmode-off": "airplane-mode-disabled",
}
_SIGNAL = {0: "none", 20: "weak", 40: "ok", 60: "good", 80: "excellent", 100: "excellent"}
KDE_NAMES.update({"network-wireless-connected-%s" % ("00" if n == 0 else n): "network-wireless-signal-" + s
                  for n, s in _SIGNAL.items()})
KDE_NAMES.update({"network-wireless-%d" % n: "network-wireless-signal-" + s for n, s in _SIGNAL.items()})
KDE_NAMES.update({"network-wireless-%d-locked" % n: "network-wireless-signal-%s-secure" % s
                  for n, s in _SIGNAL.items()})
# Plasma's battery (BatteryIcon.qml) asks for battery-NNN in steps of ten, -charging while on AC and
# -profile-<profile> when it shows the power profile; Yaru draws the same states as
# battery-level-N[-charging]. Without these every state shortened to the plain "battery" Yaru draws
# under devices, so plugged in and on battery looked the same (2026-12-14). Fully charged on AC with
# a profile, Plasma asks for battery-profile-<profile> alone: Ubuntu's charged battery.
PROFILES = ("", "-profile-balanced", "-profile-performance", "-profile-powersave")
KDE_NAMES.update({"battery-%03d%s%s" % (n, plug, profile): "battery-level-%d%s" % (n, plug)
                  for n in range(0, 101, 10) for plug in ("", "-charging") for profile in PROFILES})
KDE_NAMES.update({"battery" + profile: "battery-level-100-charged" for profile in PROFILES[1:]})
# KDE applications Ubuntu ships its own drawing for, under the name each asks for: the dock, the
# launcher, the task bar and Alt+Tab then show Ubuntu's (2026-12-14, the user asked for the dock's
# apps to be Yaru's like the terminal and Downloads). Dolphin was KDE's own dolphin, System Settings
# Breeze's. The drawing is taken from the variant's own Yaru, so Files' folder is in its accent.
APP_NAMES = {
    "org.kde.dolphin": "org.gnome.Nautilus",
    "systemsettings": "org.gnome.Settings",
}

# Session actions KDE asks for by their plain names in menus (the desktop's right click, KRunner),
# beside monochrome actions. Yaru draws some of them only as a colour Settings category (an orange
# padlock for system-lock-screen, in every accent): they take Yaru's symbolic drawing (2026-12-14).
SESSION = ("system-lock-screen", "system-log-out", "system-shutdown", "system-reboot", "system-suspend",
           "system-hibernate", "system-switch-user")

GREY = re.compile(r'(fill|stroke)="(gray|grey|#808080|#bebebe|#666666|#666)"', re.I)
CONTEXTS = {"actions": "Actions", "apps": "Applications", "categories": "Categories", "devices": "Devices",
            "emblems": "Emblems", "emotes": "Emotes", "mimetypes": "MimeTypes", "places": "Places",
            "status": "Status", "ui": "Actions", "legacy": "Actions"}


def unpack(deb, cache):
    """Unpack the package's icon themes (once per version); return the icons folder."""
    out = os.path.join(cache, "yaru-" + VERSION)
    icons = os.path.join(out, "icons")
    if os.path.isfile(os.path.join(out, ".complete")):
        return icons
    if _sha256(deb) != SHA256:
        raise SystemExit("yaru: %s does not match its checksum" % deb)
    os.makedirs(cache, exist_ok=True)
    data = _deb_member(deb, "data.tar.zst")
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(icons)
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        tar_path = os.path.join(tmp, "data.tar")
        _unzstd(data, tar_path)
        with tarfile.open(tar_path) as t:
            members = [m for m in t.getmembers() if m.name.lstrip("./").startswith("usr/share/icons/Yaru")]
            t.extractall(tmp, members=members, filter="data")
        src = os.path.join(tmp, "usr", "share", "icons")
        for theme in sorted(os.listdir(src)):
            shutil.move(os.path.join(src, theme), os.path.join(icons, theme))
    open(os.path.join(out, ".complete"), "w").close()
    return icons


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _deb_member(deb, name):
    """A member of a .deb (an ar archive) as bytes."""
    with open(deb, "rb") as f:
        data = f.read()
    if data[:8] != b"!<arch>\n":
        raise SystemExit("yaru: %s is not a Debian package" % deb)
    pos = 8
    while pos < len(data):
        head = data[pos:pos + 60]
        member, size = head[:16].decode().strip().rstrip("/"), int(head[48:58])
        if member == name:
            return data[pos + 60:pos + 60 + size]
        pos += 60 + size + (size & 1)
    raise SystemExit("yaru: %s has no %s" % (deb, name))


def _unzstd(data, out):
    try:
        from compression import zstd   # Python 3.14 and later
        with open(out, "wb") as f:
            f.write(zstd.decompress(data))
    except ImportError:
        with open(out, "wb") as f:
            subprocess.run(["zstd", "-dc"], input=data, stdout=f, check=True)


def _names(theme_dir):
    """{icon name: {context folder, ...}} for every icon file in a theme."""
    found = {}
    for root, _, files in os.walk(theme_dir):
        ctx = os.path.basename(root)
        for fname in files:
            base, ext = os.path.splitext(fname)
            if ext in (".svg", ".png"):
                found.setdefault(base, set()).add(ctx)
    return found


# Yaru fills a charging or plugged-in battery in green (its "success" class); in the bar it stood
# out as the one coloured icon among white ones (2026-12-15, the user asked for it white). The bolt
# already says it charges, so the fill takes the text colour like the rest. A low battery keeps its
# red and amber: those warn.
SUCCESS = re.compile(r'class="success"([^>]*?)fill="#[0-9a-fA-F]{3,8}"')
# Discover's "important updates" in the tray (update-high, Yaru's software-update-urgent) was the
# one amber icon left there once the battery turned white (2026-12-15). An update waiting is no
# warning: Yaru's badge with its "!" stays, so it still differs from the plain arrow, in the text
# colour.
WARNING = re.compile(r'class="warning"([^>]*?)fill="#[0-9a-fA-F]{3,8}"')
UPDATE = re.compile(r"^(?:update-high|software-update-urgent)(?:-symbolic)?$")


def _recolour(text, name=""):
    """Yaru's grey ink as KDE's text colour: the loader repaints ColorScheme-Text."""
    style = ('<style type="text/css" id="current-color-scheme">.ColorScheme-Text{color:#808080;}</style>')
    text = GREY.sub(r'\1="currentColor" class="ColorScheme-Text"', text)
    if name.startswith("battery"):
        text = SUCCESS.sub(r'class="ColorScheme-Text"\1fill="currentColor"', text)
    if UPDATE.match(name):
        text = WARNING.sub(r'class="ColorScheme-Text"\1fill="currentColor"', text)
    return re.sub(r"(<svg\b[^>]*>)", r"\1" + style, text, count=1)


# The battery while it charges: Yaru draws its bolt beside the battery, and in the bar that read
# as two icons (2026-12-15, the user asked for the bolt inside). Built from Yaru's own pieces, the
# battery of battery-level-N and the bolt of battery-level-N-charging, the bolt set in the middle:
# one path with the level's fill, even-odd, so the bolt is cut out where the battery is full and
# solid where it is empty (QtSvg draws no masks). Plasma asks for battery-NNN-charging and, full on
# AC with a power profile, battery-profile-<profile>.
CHARGING = re.compile(r"^battery-(?:(\d{3})-charging(?:-profile-\w+)?|profile-\w+)(?:-symbolic)?$")
BOLT = "M3 3l-3 6h2v5l3-6h-2z"          # Yaru's bolt (battery-level-*-charging), at its own place
BOLT_BOX = (0, 3, 5, 14)
BOLT_SCALE = 0.62


def _paths(svg):
    return re.findall(r'<path\b[^>]*\bd="([^"]+)"', svg)


def _bolt_inside(icons, level):
    base = os.path.join(icons, "Yaru", "scalable", "status")
    with open(os.path.join(base, "battery-level-100-symbolic.svg"), encoding="utf-8") as f:
        body = _paths(f.read())[0]
    with open(os.path.join(base, "battery-level-%d-symbolic.svg" % level), encoding="utf-8") as f:
        fill = _paths(f.read())[1:]
    x0, y0, x1, y1 = BOLT_BOX
    tx = 8 - (x0 + x1) / 2 * BOLT_SCALE           # the battery's inside is centred on (8, 8)
    ty = 8 - (y0 + y1) / 2 * BOLT_SCALE
    pts, out, i = re.findall(r"[MlhvzL]|-?\d+(?:\.\d+)?", BOLT), [], 0
    # the bolt in absolute coordinates, scaled about the origin and moved into the battery
    x = y = 0.0
    while i < len(pts):
        c = pts[i]; i += 1
        if c == "M":
            x, y = float(pts[i]), float(pts[i + 1]); i += 2
        elif c == "l":
            x, y = x + float(pts[i]), y + float(pts[i + 1]); i += 2
        elif c == "h":
            x += float(pts[i]); i += 1
        elif c == "v":
            y += float(pts[i]); i += 1
        elif c == "z":
            out.append("Z"); continue
        out.append("%s%.3f %.3f" % ("M" if not out else "L", x * BOLT_SCALE + tx, y * BOLT_SCALE + ty))
    ink = 'fill="currentColor" class="ColorScheme-Text"'
    return ('<svg version="1.1" viewBox="0 0 16 16" xmlns="http://www.w3.org/2000/svg">'
            '<style type="text/css" id="current-color-scheme">.ColorScheme-Text{color:#808080;}</style>\n'
            ' <path d="%s" %s/>\n <path d="%s %s" fill-rule="evenodd" %s/>\n</svg>\n'
            % (body, ink, " ".join(fill), "".join(out), ink))


def layer(icons, out):
    themes = sorted(d for d in os.listdir(icons) if d.startswith("Yaru") and os.path.isdir(os.path.join(icons, d)))
    if "Yaru" not in themes:
        raise SystemExit("yaru: no Yaru theme in %s" % icons)
    every = {}
    for t in themes:
        for name, ctxs in _names(os.path.join(icons, t)).items():
            every.setdefault(name, set()).update(ctxs)
    files = {}   # (context, name) -> source path
    base = os.path.join(icons, "Yaru", "scalable")
    for ctx in sorted(os.listdir(base)):
        d = os.path.join(base, ctx)
        if not os.path.isdir(d) or ctx not in CONTEXTS:
            continue
        for fname in sorted(os.listdir(d)):
            if not fname.endswith("-symbolic.svg"):
                continue
            path = os.path.realpath(os.path.join(d, fname))
            if not os.path.isfile(path):
                continue
            symbolic = fname[:-4]
            plain = symbolic[:-len("-symbolic")]
            files[(ctx, symbolic)] = path
            # the plain name: where Yaru has none, or only a legacy full-colour action icon
            if plain not in every or every[plain] <= ACTION_CONTEXTS or plain in SESSION:
                files[(ctx, plain)] = path
    # KDE's own names for things Yaru draws under another name. The drawing may sit in an app's own
    # folder (Nautilus' filter, org.gnome.Nautilus/): it then goes under actions
    by_name = {name: (ctx, path) for (ctx, name), path in files.items()}
    for ctx in sorted(os.listdir(base)):
        d = os.path.join(base, ctx)
        if ctx in CONTEXTS or not os.path.isdir(d):
            continue
        for fname in sorted(os.listdir(d)):
            path = os.path.realpath(os.path.join(d, fname))
            if fname.endswith("-symbolic.svg") and os.path.isfile(path):
                by_name.setdefault(fname[:-4], ("actions", path))
    for kde, yaru in sorted(KDE_NAMES.items()):
        src = by_name.get(yaru + "-symbolic")
        for name in (kde, kde + "-symbolic"):
            if src and (name not in every or every[name] <= ACTION_CONTEXTS) and (src[0], name) not in files:
                files[(src[0], name)] = src[1]
    ours = {name for _, name in files}
    # a short name here would answer for a longer one Yaru draws in colour (folder for folder-open):
    # such names are left out. Longer legacy action icons may take the short symbolic one.
    for name in sorted(n for n in ours if not n.endswith("-symbolic")):
        if any(o.startswith(name + "-") and o not in ours and not every[o] <= ACTION_CONTEXTS for o in every):
            for key in [k for k in files if k[1] == name]:
                del files[key]
    if os.path.isdir(out):
        shutil.rmtree(out)
    dirs = sorted({"scalable/" + ctx for ctx, _ in files})
    for (ctx, name), path in sorted(files.items()):
        charging = CHARGING.match(name)
        if charging:
            text = _bolt_inside(icons, int(charging.group(1) or 100))
        else:
            with open(path, encoding="utf-8") as f:
                text = _recolour(f.read(), name)
        target = os.path.join(out, "scalable", ctx, name + ".svg")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    lines = ["[Icon Theme]", "Name=My KDE (Yaru, symbolic)",
             "Comment=Yaru's monochrome icons in the text colour, also under the plain names KDE asks for",
             "Hidden=true", "FollowsColorScheme=true", "Directories=" + ",".join(dirs), ""]
    for d in dirs:
        lines += ["[%s]" % d, "Size=16", "MinSize=8", "MaxSize=512", "Type=Scalable",
                  "Context=%s" % CONTEXTS[d.split("/")[1]], ""]
    with open(os.path.join(out, "index.theme"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    return len(files)


def _index(path):
    """index.theme as [(section, [(key, value), ...]), ...], in file order."""
    sections = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith("[") and line.endswith("]"):
                sections.append((line[1:-1], []))
            elif "=" in line and sections:
                k, v = line.split("=", 1)
                sections[-1][1].append((k.strip(), v.strip()))
    return sections


def apps(icons, theme):
    """Copy Yaru's app icons named in APP_NAMES into THEME under KDE's names, size by size, from the
    first Yaru theme THEME inherits that has them, and list their folders in its index.theme."""
    index = os.path.join(theme, "index.theme")
    sections = _index(index)
    head = dict(sections[0][1])
    chain = [t for t in head.get("Inherits", "").split(",") if t.startswith("Yaru")]
    added = {}   # folder -> its section in the Yaru theme that had it
    for kde, yaru in sorted(APP_NAMES.items()):
        done = set()
        for t in chain:
            tdir = os.path.join(icons, t)
            if not os.path.isfile(os.path.join(tdir, "index.theme")):
                continue
            tsec = dict(_index(os.path.join(tdir, "index.theme")))
            for folder in sorted(tsec):
                if folder in done or not folder.endswith("/apps"):
                    continue
                for ext in (".png", ".svg"):
                    src = os.path.join(tdir, folder, yaru + ext)
                    if os.path.isfile(src):
                        dst = os.path.join(theme, folder, kde + ext)
                        os.makedirs(os.path.dirname(dst), exist_ok=True)
                        shutil.copyfile(os.path.realpath(src), dst)
                        added.setdefault(folder, tsec[folder])
                        done.add(folder)
                        break
    have = [d for d in head.get("Directories", "").split(",") if d]
    new = [d for d in sorted(added) if d not in have]
    out = []
    for name, items in sections:
        if name == sections[0][0]:
            items = [(k, ",".join(have + new) if k == "Directories" else v) for k, v in items]
        out.append("[%s]" % name)
        out += ["%s=%s" % kv for kv in items]
        out.append("")
    for d in new:
        out.append("[%s]" % d)
        out += ["%s=%s" % kv for kv in added[d]]
        out.append("")
    with open(index, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    return len(added)


def main(argv):
    if len(argv) == 3 and argv[0] == "unpack":
        print(unpack(argv[1], argv[2]))
    elif len(argv) == 3 and argv[0] == "layer":
        print(layer(argv[1], argv[2]))
    elif len(argv) == 3 and argv[0] == "apps":
        print(apps(argv[1], argv[2]))
    else:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

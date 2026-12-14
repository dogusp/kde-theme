#!/usr/bin/env python3
"""Build every my-kde component from palette/my-kde.json into build/.

Standard library only. Output is deterministic: the same palette and sources
always give byte-identical files, so install.sh can skip unchanged ones.

    python3 tools/build.py            # build everything
    python3 tools/build.py colors     # only the named components
    python3 tools/build.py --list     # list components
"""

import hashlib
import json
import re
import math
import os
import shutil
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
BUILD = os.path.join(ROOT, "build")


# --------------------------------------------------------------------------
# helpers

VARIANTS = ("dark", "light")
LNF_ID = "org.mykde.desktop"


def load_palette(variant="dark"):
    """The palette for one variant. Dark is the palette's own colours; another variant replaces
    colours, ANSI and roles and gets its own package name (my-kde-light) and look-and-feel id.
    Roles name a colour by its job (editor: the terminal and text editor surface)."""
    with open(os.path.join(ROOT, "palette", "my-kde.json"), encoding="utf-8") as f:
        p = json.load(f)
    p["variant"] = variant
    p["lnf_id"] = LNF_ID
    p["family_id"] = p["name"]   # the id of what both variants share (the wallpaper package)
    # the family name ("My KDE") labels what both variants share (Alt+Tab, the wallpaper, the VS Code
    # extension); every per-variant package shows its variant too ("My KDE Dark", "My KDE Light")
    p["family_name"] = p["display_name"]
    p["display_name"] = "%s %s" % (p["family_name"], variant.capitalize())
    if variant != "dark":
        v = p["variants"][variant]
        p["colors"], p["ansi"], p["roles"] = dict(v["colors"]), v["ansi"], v["roles"]
        p["description"] = v["description"]
        # see-through surfaces show the wallpaper; on a light ground a dark wallpaper reads as smudges
        p["opacity"] = dict(p["opacity"], **v.get("opacity", {}))
        p["name"] = "%s-%s" % (p["name"], variant)
        p["lnf_id"] = "%s.%s" % (LNF_ID, variant)
    for role, token in p["roles"].items():
        p["colors"][role] = p["colors"][token]
    return p


def rgb(hex_color):
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def csv(hex_color):
    """'#4c9aff' -> '76,154,255' (KDE INI color format)."""
    return ",".join(str(c) for c in rgb(hex_color))


def mix(a, b, t):
    """Blend hex a toward hex b by t (0..1)."""
    ra, rb = rgb(a), rgb(b)
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in zip(ra, rb))


def hover_fill(c, alpha):
    """The theme's one hover (and press) fill: the text colour at a state opacity, as an SVG fill."""
    return 'fill="%s" fill-opacity="%g"' % (c["fg"], alpha)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def write_bytes(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


def ini(sections):
    """[(name, [(key, value), ...]), ...] -> INI text, order kept."""
    out = []
    for name, items in sections:
        out.append("[%s]" % name)
        out.extend("%s=%s" % (k, v) for k, v in items)
        out.append("")
    return "\n".join(out)


def copy_tree(src, dst):
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


# --------------------------------------------------------------------------
# color scheme (.colors), also used as the Plasma style "colors" file

def color_scheme(p):
    c = p["colors"]
    name = p["name"]

    def group(bg, bg_alt, fg=c["fg"], inactive=c["muted"]):
        return [
            ("BackgroundNormal", csv(bg)),
            ("BackgroundAlternate", csv(bg_alt)),
            ("ForegroundNormal", csv(fg)),
            ("ForegroundInactive", csv(inactive)),
            ("ForegroundActive", csv(c["accent"])),
            ("ForegroundLink", csv(c["accent_soft"])),
            ("ForegroundVisited", csv(c["link_visited"])),
            ("ForegroundNegative", csv(c["negative"])),
            ("ForegroundNeutral", csv(c["neutral"])),
            ("ForegroundPositive", csv(c["positive"])),
            ("DecorationFocus", csv(c["accent"])),
            ("DecorationHover", csv(c["accent"])),
        ]

    selection = group(c["selection"], c["selection_inactive"], fg=c["fg"], inactive=c["fg_soft"])

    # Complementary is the dark surface in every variant, as in Breeze Light: Plasma paints the logout
    # screen's backdrop black by hand and the lock screen's text on the wallpaper with this set, and
    # treats a light one as a scheme error (logout/Logout.qml). Light text on dark, from the dark palette.
    d = load_palette("dark")["colors"]
    complementary = [(k, csv(d[t])) for k, t in (
        ("BackgroundNormal", "bg0"), ("BackgroundAlternate", "bg1"), ("ForegroundNormal", "fg"),
        ("ForegroundInactive", "muted"), ("ForegroundActive", "accent"), ("ForegroundLink", "accent_soft"),
        ("ForegroundVisited", "link_visited"), ("ForegroundNegative", "negative"),
        ("ForegroundNeutral", "neutral"), ("ForegroundPositive", "positive"),
        ("DecorationFocus", "accent"), ("DecorationHover", "accent"))]

    return ini([
        ("General", [
            ("ColorScheme", name),
            ("Name", p["display_name"]),
            ("shadeSortColumn", "true"),
        ]),
        ("KDE", [("contrast", "4")]),
        ("ColorEffects:Disabled", [
            ("Color", csv(c["bg2"])), ("ColorAmount", "0"), ("ColorEffect", "0"),
            ("ContrastAmount", "0.65"), ("ContrastEffect", "1"),
            ("IntensityAmount", "0.1"), ("IntensityEffect", "2"),
        ]),
        ("ColorEffects:Inactive", [
            ("ChangeSelectionColor", "true"), ("Color", csv(c["bg1"])),
            ("ColorAmount", "0"), ("ColorEffect", "0"),
            ("ContrastAmount", "0"), ("ContrastEffect", "0"),
            ("Enable", "true"), ("IntensityAmount", "0"), ("IntensityEffect", "0"),
        ]),
        ("Colors:Button", group(c["bg3"], c["bg2"])),
        ("Colors:Complementary", complementary),
        ("Colors:Header", group(c["bg1"], c["bg0"])),
        ("Colors:Header][Inactive", group(c["bg1"], c["bg0"], fg=c["muted"], inactive=c["faint"])),
        ("Colors:Selection", selection),
        ("Colors:Selection][Inactive", group(c["selection_inactive"], c["bg3"], fg=c["fg"], inactive=c["muted"])),
        ("Colors:Tooltip", group(c["bg1"], c["bg2"])),
        ("Colors:View", group(c["bg2"], mix(c["bg2"], c["bg3"], 0.5))),
        ("Colors:Window", group(c["bg1"], c["bg2"])),
        ("WM", [
            ("activeBackground", csv(c["bg1"])),
            ("activeBlend", csv(c["fg"])),
            ("activeForeground", csv(c["fg"])),
            ("inactiveBackground", csv(c["bg1"])),
            ("inactiveBlend", csv(c["muted"])),
            ("inactiveForeground", csv(c["muted"])),
        ]),
    ])


def build_colors(p):
    write(os.path.join(BUILD, "color-schemes", p["name"] + ".colors"), color_scheme(p))


# --------------------------------------------------------------------------
# Konsole

def build_konsole(p):
    c, a, f = p["colors"], p["ansi"], p["fonts"]
    name = p["name"]
    opacity = p["opacity"]["terminal"]
    sections = [
        ("Background", [("Color", csv(c["editor"]))]),
        ("BackgroundFaint", [("Color", csv(c["editor"]))]),
        ("BackgroundIntense", [("Color", csv(c["bg1"]))]),
        ("Foreground", [("Color", csv(c["fg"]))]),
        ("ForegroundFaint", [("Color", csv(c["muted"]))]),
        ("ForegroundIntense", [("Color", csv(a["bright"][7]))]),  # never pure white
    ]
    for i in range(8):
        sections.append(("Color%d" % i, [("Color", csv(a["normal"][i]))]))
        sections.append(("Color%dFaint" % i, [("Color", csv(mix(a["normal"][i], c["editor"], 0.35)))]))
        sections.append(("Color%dIntense" % i, [("Color", csv(a["bright"][i]))]))
    sections.append(("General", [
        ("Anchor", "0.5,0.5"), ("Blur", "true"), ("ColorRandomization", "false"),
        ("Description", p["display_name"]), ("FillStyle", "Tile"),
        ("Opacity", "%.2f" % opacity), ("Wallpaper", ""), ("WallpaperFlipType", "NoFlip"),
        ("WallpaperOpacity", "1"),
    ]))
    write(os.path.join(BUILD, "konsole", name + ".colorscheme"), ini(sections))

    profile = ini([
        ("Appearance", [
            ("ColorScheme", name),
            ("Font", "%s,%d,-1,5,400,0,0,0,0,0,0,0,0,0,0,1" % (f["mono"], f["mono_size"])),
            ("LineSpacing", "2"),
            ("UseFontLineChararacters", "true"),
        ]),
        ("Cursor Options", [("CursorShape", "0"), ("UseCustomCursorColor", "false")]),
        ("General", [
            ("Name", name), ("Parent", "FALLBACK/"), ("TerminalMargin", "14"),
            ("TerminalCenter", "false"),
        ]),
        ("Interaction Options", [("TextEditorCmd", "6")]),
        ("Scrolling", [("ScrollBarPosition", "2")]),
        ("Terminal Features", [("BlinkingCursorEnabled", "false")]),
    ])
    write(os.path.join(BUILD, "konsole", name + ".profile"), profile)

    # Konsole's tab bar takes a Qt style sheet of its own (konsolerc [TabBar]): the same floating chips
    # as Union's document tabs (option A of the tabs canvas). It lets the open tab take the terminal's colour, which the application style cannot: there one open-tab colour
    # serves every application, and Dolphin's view is lighter than a terminal.
    fg = c["fg"].lstrip("#")
    hover = "rgba(%d, %d, %d, %s)" % (int(fg[0:2], 16), int(fg[2:4], 16), int(fg[4:6], 16), p["state"]["hover"])
    write(os.path.join(BUILD, "konsole", name + "-tabs.css"), """\
/* generated by tools/build.py from the palette */
QTabBar {
    background: %(bg1)s;
    border-bottom: 1px solid %(border)s;
}
QTabBar::tab {
    background: transparent;
    color: %(muted)s;
    border: 1px solid transparent;
    border-radius: %(radius)spx;
    padding: 5px 12px;
    margin: 5px 2px;
    min-width: 6em;
}
QTabBar::tab:first {
    margin-left: 6px;
}
QTabBar::close-button {
    image: url(%(close)s);
    width: 16px;
    height: 16px;
    subcontrol-position: right;
    margin-right: 4px;
}
QTabBar::close-button:hover {
    image: url(%(close_hover)s);
}
QTabBar::tab:hover {
    color: %(fg)s;
    background: %(hover)s;
}
QTabBar::tab:selected {
    color: %(fg)s;
    background: %(editor)s;
    border: 1px solid %(border)s;
}
""" % dict(c, hover=hover, radius=p["radius"]["control"], close="@KONSOLE_DIR@/%s-tab-close.svg" % name,
           close_hover="@KONSOLE_DIR@/%s-tab-close-hover.svg" % name))
    # the window buttons' look: a muted x; on hover the one hover fill in a rounded square, the x in the text colour
    for suffix, ink, disc in (("", c["muted"], ""),
                              ("-hover", c["fg"], '<rect x="1" y="1" width="14" height="14" rx="%d" %s/>'
                               % (p["radius"]["small"], hover_fill(c, p["state"]["hover"])))):
        write(os.path.join(BUILD, "konsole", "%s-tab-close%s.svg" % (name, suffix)),
              '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">%s'
              '<path d="M5.5 5.5l5 5M10.5 5.5l-5 5" fill="none" stroke="%s" stroke-width="1.4" stroke-linecap="round"/></svg>\n'
              % (disc, ink))


# --------------------------------------------------------------------------
# Kate / KTextEditor (KSyntaxHighlighting theme)

def build_kate(p):
    c, a = p["colors"], p["ansi"]["normal"]
    styles = {
        "Normal": {"text-color": c["fg"]},
        "Keyword": {"text-color": a[5], "bold": False},
        "Function": {"text-color": a[4]},
        "Variable": {"text-color": c["fg"]},
        "ControlFlow": {"text-color": a[5], "bold": True},
        "Operator": {"text-color": c["fg_soft"]},
        "BuiltIn": {"text-color": a[6]},
        "Extension": {"text-color": a[6]},
        "Preprocessor": {"text-color": a[3]},
        "Attribute": {"text-color": a[3]},
        "Char": {"text-color": a[2]},
        "SpecialChar": {"text-color": a[6]},
        "String": {"text-color": a[2]},
        "VerbatimString": {"text-color": a[2]},
        "SpecialString": {"text-color": a[1]},
        "Import": {"text-color": a[5]},
        "DataType": {"text-color": a[6]},
        "DecVal": {"text-color": a[3]},
        "BaseN": {"text-color": a[3]},
        "Float": {"text-color": a[3]},
        "Constant": {"text-color": a[3]},
        "Comment": {"text-color": c["faint"], "italic": True},
        "Documentation": {"text-color": c["muted"]},
        "Annotation": {"text-color": a[4]},
        "CommentVar": {"text-color": c["muted"]},
        "RegionMarker": {"text-color": c["accent"], "background-color": c["bg3"]},
        "Information": {"text-color": c["accent_soft"]},
        "Warning": {"text-color": c["neutral"]},
        "Alert": {"text-color": c["negative"], "bold": True},
        "Others": {"text-color": a[6]},
        "Error": {"text-color": c["negative"], "underline": True},
    }
    editor = {
        "BackgroundColor": c["editor"],
        "CodeFolding": c["bg3"],
        "BracketMatching": c["selection"],
        "CurrentLine": c["bg1"],
        "IconBorder": c["editor"],
        "IndentationLine": c["border"],
        "LineNumbers": c["faint"],
        "CurrentLineNumber": c["fg_soft"],
        "MarkBookmark": c["accent"],
        "MarkBreakpointActive": c["negative"],
        "MarkBreakpointReached": c["neutral"],
        "MarkBreakpointDisabled": c["faint"],
        "MarkExecution": c["positive"],
        "MarkWarning": c["neutral"],
        "MarkError": c["negative"],
        "ModifiedLines": c["neutral"],
        "ReplaceHighlight": mix(c["positive"], c["editor"], 0.6),
        "SavedLines": c["positive"],
        "SearchHighlight": mix(c["accent"], c["editor"], 0.55),
        "TextSelection": c["selection"],
        "Separator": c["border"],
        "SpellChecking": c["negative"],
        "TabMarker": c["border"],
        "TemplateBackground": c["bg2"],
        "TemplatePlaceholder": c["bg3"],
        "TemplateFocusedPlaceholder": c["selection"],
        "TemplateReadOnlyPlaceholder": c["bg2"],
        "WordWrapMarker": c["border"],
    }
    theme = {
        "metadata": {"name": p["display_name"], "revision": 1, "copyright": [p["author"]], "license": p["license"]},
        "text-styles": styles,
        "editor-colors": editor,
    }
    write(os.path.join(BUILD, "kate", p["name"] + ".theme"), json.dumps(theme, indent=2) + "\n")


# --------------------------------------------------------------------------
# Plasma style (desktoptheme): 9-slice frame SVGs generated from tokens

STYLESHEET = """<style type="text/css" id="current-color-scheme">
.ColorScheme-Text { color:%(fg)s; }
.ColorScheme-Background { color:%(bg1)s; }
.ColorScheme-Highlight { color:%(selection)s; }
.ColorScheme-ButtonFocus { color:%(accent)s; }
.ColorScheme-ButtonBackground { color:%(bg3)s; }
</style>"""


def _pin(x, y, w, h):
    # Invisible rect fixing a piece's bounds exactly to its cell.
    return '<rect x="%g" y="%g" width="%g" height="%g" fill="#000" fill-opacity="0"/>' % (x, y, w, h)


def _corner_path(corner, x, y, r):
    # Filled quarter-rounded square of size r with the round side outwards.
    if r == 0:
        return "M%g %gh1v1h-1z" % (x, y)
    if corner == "topleft":
        return "M%g %g A%g %g 0 0 1 %g %g L%g %g L%g %g Z" % (x, y + r, r, r, x + r, y, x + r, y + r, x, y + r)
    if corner == "topright":
        return "M%g %g A%g %g 0 0 1 %g %g L%g %g Z" % (x, y, r, r, x + r, y + r, x, y + r)
    if corner == "bottomleft":
        return "M%g %g L%g %g L%g %g A%g %g 0 0 1 %g %g Z" % (x + r, y, x + r, y + r, x + r, y + r, r, r, x, y)
    return "M%g %g L%g %g A%g %g 0 0 1 %g %g Z" % (x, y, x + r, y, r, r, x, y + r)


def _corner_ring(corner, x, y, r):
    """The 1px border of a rounded corner as a filled quarter ring.

    Not a stroked arc: QtSvg sizes a stroked arc's bounding box generously, so the corner piece got
    scaled down into its cell and left a 1px seam next to the edge pieces. A filled ring stays
    exactly inside the cell.
    """
    cx, cy, start = {"topleft": (x + r, y + r, 180), "topright": (x, y + r, 270),
                     "bottomright": (x, y, 0), "bottomleft": (x + r, y, 90)}[corner]

    def pt(angle, radius):
        a = math.radians(angle)
        return "%g %g" % (round(cx + radius * math.cos(a), 4), round(cy + radius * math.sin(a), 4))

    ri = r - 1
    return "M%s A%g %g 0 0 1 %s L%s A%g %g 0 0 0 %s Z" % (
        pt(start, r), r, r, pt(start + 90, r), pt(start + 90, ri), ri, ri, pt(start, ri))


def frame_svg(r, opacity, border_opacity, margins, borders="all", shadow=0, prefix=""):
    """One 9-slice frame. r: corner radius; margins: (t, l, r, b) content margins.

    borders: 'all' or a set like {'bottom'} (which edges carry the 1px line).
    shadow: shadow size in px (0 = none, None = an empty "shadow" frame).
    """
    if borders == "all":
        borders = {"top", "bottom", "left", "right"}
    E = 8  # stretchable edge/center size
    rr = max(r, 1)
    parts = []
    fill = 'class="ColorScheme-Background" fill="currentColor" fill-opacity="%.2f"' % opacity
    line = 'class="ColorScheme-Text" stroke="currentColor" stroke-opacity="%.2f" stroke-width="1" fill="none"' % border_opacity
    ring = 'class="ColorScheme-Text" fill="currentColor" fill-opacity="%.2f"' % border_opacity

    # cells: corners rr x rr, edges E x rr / rr x E, center E x E; laid out with gaps
    ox, oy = 100, 0
    pos = {
        "topleft": (ox, oy, rr, rr), "top": (ox + rr + 2, oy, E, rr), "topright": (ox + rr + E + 4, oy, rr, rr),
        "left": (ox, oy + rr + 2, rr, E), "center": (ox + rr + 2, oy + rr + 2, E, E), "right": (ox + rr + E + 4, oy + rr + 2, rr, E),
        "bottomleft": (ox, oy + rr + E + 4, rr, rr), "bottom": (ox + rr + 2, oy + rr + E + 4, E, rr), "bottomright": (ox + rr + E + 4, oy + rr + E + 4, rr, rr),
    }

    def piece(name, body, kind="frame"):
        pid = (prefix + name) if kind == "frame" else ("%s-%s" % (kind, name))
        x, y, w, h = pos[name]
        parts.append('<g id="%s">%s%s</g>' % (pid, _pin(x, y, w, h), body))

    for kind in ("frame", "mask"):
        f = fill if kind == "frame" else 'fill="#000"'
        for corner in ("topleft", "topright", "bottomleft", "bottomright"):
            x, y, w, h = pos[corner]
            body = '<path d="%s" %s/>' % (_corner_path(corner, x, y, r) if r else "M%g %gh%gv%gh-%gz" % (x, y, w, h, w), f)
            edges = {"topleft": ("top", "left"), "topright": ("top", "right"),
                     "bottomleft": ("bottom", "left"), "bottomright": ("bottom", "right")}[corner]
            if kind == "frame" and r and all(e in borders for e in edges):
                body += '<path d="%s" %s/>' % (_corner_ring(corner, x, y, r), ring)
            elif kind == "frame":
                for e in edges:
                    if e in borders:
                        body += _edge_line(e, x, y, w, h, line)
            piece(corner, body, kind)
        for edge in ("top", "bottom", "left", "right"):
            x, y, w, h = pos[edge]
            body = '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, f)
            if kind == "frame" and edge in borders:
                body += _edge_line(edge, x, y, w, h, line)
            piece(edge, body, kind)
        x, y, w, h = pos["center"]
        piece("center", '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, f), kind)

    # content margins
    t, l, rgt, b = margins
    hints = [("hint-top-margin", 1, t), ("hint-left-margin", l, 1), ("hint-right-margin", rgt, 1), ("hint-bottom-margin", 1, b)]
    hy = 200
    for hid, w, h in hints:
        parts.append('<rect id="%s%s" x="0" y="%d" width="%d" height="%d" fill="#000" fill-opacity="0"/>' % (prefix, hid, hy, max(w, 1), max(h, 1)))
        hy += 40

    # stretch edges and centre instead of tiling them: tiled seams show as a dashed line
    parts.append('<rect id="%shint-stretch-borders" x="0" y="380" width="1" height="1" fill="#000" fill-opacity="0"/>' % prefix)

    if shadow:
        parts.append(_shadow(shadow, r))
    elif shadow is None:
        # an empty "shadow" frame: drawn in-window round a popup (see the solid/ frames)
        parts += ['<rect id="shadow-%s" x="%d" y="320" width="4" height="4" fill="#000" fill-opacity="0"/>' % (n, 300 + 6 * i)
                  for i, n in enumerate(("topleft", "top", "topright", "left", "center", "right",
                                         "bottomleft", "bottom", "bottomright"))]

    return ('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400">\n%s\n%s\n</svg>\n'
            % (STYLESHEET % _SHEET, "\n".join(parts)))


def _edge_line(edge, x, y, w, h, line):
    # A filled 1px rect, not a stroke on a half pixel: stays crisp at fractional scales.
    style = line.replace('stroke="currentColor"', 'fill="currentColor"').replace('stroke-opacity', 'fill-opacity') \
                .replace(' stroke-width="1"', '').replace(' fill="none"', '')
    if edge == "top":
        return '<rect x="%g" y="%g" width="%g" height="1" %s/>' % (x, y, w, style)
    if edge == "bottom":
        return '<rect x="%g" y="%g" width="%g" height="1" %s/>' % (x, y + h - 1, w, style)
    if edge == "left":
        return '<rect x="%g" y="%g" width="1" height="%g" %s/>' % (x, y, h, style)
    return '<rect x="%g" y="%g" width="1" height="%g" %s/>' % (x + w - 1, y, h, style)


def _shadow(s, r):
    """Soft drop shadow pieces (shadow-*), drawn with gradients (QtSvg has no blur).

    KWin places each piece outside the window by its shadow-hint-*-margin; a piece larger than its
    margin reaches under the window by the difference. Edges: piece = margin = s. Corners: s + r,
    so the shadow also fills the small wedge between the window's square corner and the frame's
    rounded one; otherwise that wedge shows as a light notch. The frame's own rounded corner is cut
    out of that overlap: under a translucent frame (the bar) the shadow showed as grey squares. The
    cut is a quarter arc inside the cell, so the element keeps the cell as its bounds.
    """
    edge = [(0.0, 0.42), (0.45, 0.15), (1.0, 0.0)]          # offset over s, opacity
    cs = s + r

    def stops(points):
        return "".join('<stop offset="%.4f" stop-color="#000" stop-opacity="%.3f"/>' % (o, a) for o, a in points)

    # corner gradient: flat under the window (the first r px), then the same fall-off as the edges
    corner = [(0.0, edge[0][1])] + [((r + o * s) / cs, a) for o, a in edge]
    out = ['<defs>']
    for name, (cx, cy) in {"tl": (1, 1), "tr": (0, 1), "bl": (1, 0), "br": (0, 0)}.items():
        out.append('<radialGradient id="sg-%s" cx="%g" cy="%g" r="1" fx="%g" fy="%g" gradientUnits="objectBoundingBox">%s</radialGradient>'
                   % (name, cx, cy, cx, cy, stops(corner)))
    for name, (x1, y1, x2, y2) in {"t": (0, 1, 0, 0), "b": (0, 0, 0, 1), "l": (1, 0, 0, 0), "r": (0, 0, 1, 0)}.items():
        out.append('<linearGradient id="sl-%s" x1="%g" y1="%g" x2="%g" y2="%g">%s</linearGradient>' % (name, x1, y1, x2, y2, stops(edge)))
    out.append('</defs>')
    ox, oy = 0, 300
    E = 8
    cells = {
        "shadow-topleft": (ox, oy, cs, cs, "url(#sg-tl)"),
        "shadow-top": (ox + cs + 2, oy, E, s, "url(#sl-t)"),
        "shadow-topright": (ox + cs + E + 4, oy, cs, cs, "url(#sg-tr)"),
        "shadow-left": (ox, oy + cs + 2, s, E, "url(#sl-l)"),
        "shadow-right": (ox + cs + E + 4, oy + cs + 2, s, E, "url(#sl-r)"),
        "shadow-bottomleft": (ox, oy + cs + E + 4, cs, cs, "url(#sg-bl)"),
        "shadow-bottom": (ox + cs + 2, oy + cs + E + 4, E, s, "url(#sl-b)"),
        "shadow-bottomright": (ox + cs + E + 4, oy + cs + E + 4, cs, cs, "url(#sg-br)"),
    }
    inner = {"shadow-topleft": 2, "shadow-topright": 3, "shadow-bottomright": 0, "shadow-bottomleft": 1}
    for sid, (x, y, w, h, paint) in cells.items():
        if sid not in inner or not r:
            out.append('<rect id="%s" x="%g" y="%g" width="%g" height="%g" fill="%s"/>' % (sid, x, y, w, h, paint))
            continue
        # walk the cell clockwise; at the corner that lies under the window, swap the square corner
        # for an arc of radius r around it (sweep 0: the arc bulges away from the frame)
        pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        i = inner[sid]
        (px, py), (cx, cy), (nx, ny) = pts[i - 1], pts[i], pts[(i + 1) % 4]
        def toward(ax, ay):
            dx, dy = ax - cx, ay - cy
            n = abs(dx) + abs(dy)
            return cx + r * dx / n, cy + r * dy / n
        d = []
        for j, (qx, qy) in enumerate(pts):
            if j == i:
                (ax, ay), (bx, by) = toward(px, py), toward(nx, ny)
                d.append(("M" if not d else "L") + "%g %g A%g %g 0 0 0 %g %g" % (ax, ay, r, r, bx, by))
            else:
                d.append(("M" if not d else "L") + "%g %g" % (qx, qy))
        out.append('<path id="%s" fill="%s" d="%s Z"/>' % (sid, paint, " ".join(d)))
    # an empty centre makes "shadow" a frame prefix: Plasma's menus, combo box lists and tooltips draw
    # it as a frame round the popup; without the centre KSvg drew the whole popup frame there instead,
    # a second border around the first
    out.append('<rect id="shadow-center" x="%g" y="%g" width="%g" height="%g" fill="#000" fill-opacity="0"/>'
               % (ox + cs + 2, oy + cs + 2, E, E))
    for i, side in enumerate(("top", "left", "right", "bottom")):
        out.append('<rect id="shadow-hint-%s-margin" x="300" y="%d" width="%d" height="%d" fill="#000" fill-opacity="0"/>'
                   % (side, 300 + 20 * i, s, s))
    return "\n".join(out)


def tabbar_svg(r, press):
    """widgets/tabbar: the open tab in Plasma's tab bars (the calendar, Audio Volume), the marker
    behind an open panel widget and the bar's keyboard focus.

    One language with the buttons (2026-12-13, option A of the tabs canvas): the open tab fills the
    way a pressed tool button does, the text colour at the palette's press strength, in a rounded
    control; no accent line. The bar stretches its marker over the panel's whole height on purpose
    (CompactApplet.qml), so the fill keeps `I` px clear above and below inside the pieces themselves;
    the margins are the tab button's padding (TabButton.qml), tall enough to hold the inset.
    """
    I, E = 4, 4
    fill = 'class="ColorScheme-Text" fill="currentColor" fill-opacity="%.2f"' % press
    h = r + I                                   # corner and edge pieces: inset band, then the curve
    parts = []
    for pi, prefix in enumerate(("north", "south", "west", "east")):
        oy = pi * (2 * h + E + 16)
        pid = prefix + "-active-tab"
        cells = {"topleft": (0, oy, r, h), "top": (r + 2, oy, E, h), "topright": (r + E + 4, oy, r, h),
                 "left": (0, oy + h + 2, r, E), "center": (r + 2, oy + h + 2, E, E), "right": (r + E + 4, oy + h + 2, r, E),
                 "bottomleft": (0, oy + h + E + 4, r, h), "bottom": (r + 2, oy + h + E + 4, E, h),
                 "bottomright": (r + E + 4, oy + h + E + 4, r, h)}
        for name, (x, y, w, hh) in cells.items():
            body = _pin(x, y, w, hh)
            fy = y + I if name.startswith("top") else y       # where the fill starts in this cell
            fh = hh - I if name.startswith(("top", "bottom")) else hh
            if name in ("topleft", "topright", "bottomleft", "bottomright"):
                body += '<path d="%s" %s/>' % (_corner_path(name, x, fy, r), fill)
            else:
                body += '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, fy, w, fh, fill)
            parts.append('<g id="%s-%s">%s</g>' % (pid, name, body))
        parts += _hints(pid, "margin", oy, (("top", 1, I + 3), ("left", 10, 1), ("right", 10, 1), ("bottom", 1, I + 3)))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="340" height="%d">\n%s\n%s\n</svg>\n'
            % (4 * (2 * h + E + 16), STYLESHEET % _SHEET, "\n".join(parts)))


def _track_parts(rest, filled):
    """A 6 px track with fully rounded ends, as 9-slice frames: `rest` the empty part (the text colour,
    faint), `filled` the value (the accent). Shared by the slider and the bar meters."""
    R = 3
    E = 4
    parts = []
    styles = {rest: 'class="ColorScheme-Text" fill="currentColor" fill-opacity="0.16"',
              filled: 'class="ColorScheme-ButtonFocus" fill="currentColor"'}
    for row, (prefix, style) in enumerate(styles.items()):
        oy = row * 20
        cells = {"topleft": (0, oy, R, R), "top": (R + 1, oy, E, R), "topright": (R + E + 2, oy, R, R),
                 "left": (0, oy + R + 1, R, E), "center": (R + 1, oy + R + 1, E, E), "right": (R + E + 2, oy + R + 1, R, E),
                 "bottomleft": (0, oy + R + E + 2, R, R), "bottom": (R + 1, oy + R + E + 2, E, R),
                 "bottomright": (R + E + 2, oy + R + E + 2, R, R)}
        for name, (x, y, w, h) in cells.items():
            if name in ("topleft", "topright", "bottomleft", "bottomright"):
                shape = '<path d="%s" %s/>' % (_corner_path(name, x, y, R), style)
            else:
                shape = '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, style)
            parts.append('<g id="%s-%s">%s%s</g>' % (prefix, name, _pin(x, y, w, h), shape))
    return parts


def bar_meter_svg():
    """widgets/bar_meter_horizontal and _vertical: progress bars (the volume and brightness OSD,
    the battery and disk meters). Breeze fills them with Highlight, our quiet selection tint, which
    nearly vanished on its track (seen in the volume OSD); the filled part is a value, like the
    slider's, so it carries the accent."""
    parts = _track_parts("bar-inactive", "bar-active")
    parts.append('<rect id="hint-bar-size" x="40" y="0" width="6" height="6" fill="#000" fill-opacity="0"/>')
    parts.append('<rect id="hint-tile-center" x="40" y="10" width="4" height="4" fill="#000" fill-opacity="0"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="60" height="40">\n%s\n%s\n</svg>\n'
            % (STYLESHEET % _SHEET, "\n".join(parts)))


def switch_svg(c, focus):
    """widgets/switch: Plasma's own switches (Do not disturb, the network and Bluetooth toggles).

    Breeze's was used before: a 22 px knob hanging over a 16 px track, unlike every switch in the
    apps. This draws Union's (src/union overrides.css): a 32x18 pill with a hairline edge, a 12 px
    knob inside it, the pill filled with `control_fill` when on. The knob's 18 px cell keeps it
    3 px clear of the edge, since Plasma slides the cell from one end of the pill to the other.
    The pill is one piece, its `center`: Plasma draws it at hint-bar-size, so nothing stretches,
    and as three pieces the joins showed a seam at 1.5 (a dark line across the blue)."""
    W, H, D = 32, 18, 6                     # pill, knob radius
    r = H / 2
    parts = []
    for row, (prefix, fill, edge) in enumerate((("inactive", c["bg3"], c["border_strong"]),
                                                ("active", c["control_fill"], c["control_fill"]))):
        y = row * 30
        pill = ('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"/>'
                '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="none" stroke="%s" stroke-width="1"/>'
                % (0, y, W, H, r, fill, 0.5, y + 0.5, W - 1, H - 1, r - 0.5, edge))
        parts.append('<g id="%s-center">%s%s</g>' % (prefix, _pin(0, y, W, H), pill))
    parts.append('<rect id="hint-bar-size" x="0" y="60" width="%d" height="%d" fill="#000" fill-opacity="0"/>' % (W, H))
    knobs = {"handle": '<circle cx="%%g" cy="%%g" r="%g" fill="%s"/>' % (D, c["fg_soft"]),
             "handle-hover": '<circle cx="%%g" cy="%%g" r="%g" fill="%s"/>' % (D, c["fg"]),
             "handle-pressed": '<circle cx="%%g" cy="%%g" r="%g" fill="%s"/>' % (D, c["fg"]),
             "handle-focus": '<circle cx="%%g" cy="%%g" r="%g" fill="none" stroke="%s" stroke-opacity="%g" stroke-width="1.5"/>'
                             % (D + 1.75, c["accent"], focus),
             "handle-shadow": ""}
    for i, (kid, body) in enumerate(knobs.items()):
        x, y = 40 + i * 24, 0
        parts.append('<g id="%s">%s%s</g>' % (kid, _pin(x, y, H, H), body % (x + H / 2, y + H / 2) if body else ""))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="160" height="90">\n%s\n</svg>\n' % "\n".join(parts)


def _nine(prefix, oy, r, fill=None, ring=None, o=0):
    """The nine pieces of one rounded frame at row `oy`: `fill` and `ring` are SVG style attributes
    (either may be None); the 1 px ring is drawn `o` px in from the cell's edge, for overlay frames
    that Plasma draws outset by their 1 px margin so the ring lands on the base frame's edge."""
    E = 4
    pos = {"topleft": (0, oy, r, r), "top": (r + 2, oy, E, r), "topright": (r + E + 4, oy, r, r),
           "left": (0, oy + r + 2, r, E), "center": (r + 2, oy + r + 2, E, E), "right": (r + E + 4, oy + r + 2, r, E),
           "bottomleft": (0, oy + r + E + 4, r, r), "bottom": (r + 2, oy + r + E + 4, E, r),
           "bottomright": (r + E + 4, oy + r + E + 4, r, r)}
    parts = []
    for name, (x, y, w, h) in pos.items():
        body = _pin(x, y, w, h)
        corner = name in ("topleft", "topright", "bottomleft", "bottomright")
        if fill:
            body += ('<path d="%s" %s/>' % (_corner_path(name, x, y, r), fill) if corner
                     else '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, fill))
        if ring:
            if corner:
                cx = x + (o if name.endswith("left") else 0)
                cy = y + (o if name.startswith("top") else 0)
                body += '<path d="%s" %s/>' % (_corner_ring(name, cx, cy, r - o), ring)
            elif name != "center":
                edge = {"top": (x, y + o, w, 1), "bottom": (x, y + h - 1 - o, w, 1),
                        "left": (x + o, y, 1, h), "right": (x + w - 1 - o, y, 1, h)}[name]
                body += '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (edge + (ring,))
        parts.append('<g id="%s-%s">%s</g>' % (prefix, name, body))
    return parts


def _hints(prefix, kind, oy, sizes):
    # `<prefix>-hint-<side>-<kind>` size hints (margin or inset), as invisible rects of the given sizes
    return ['<rect id="%s-hint-%s-%s" x="300" y="%d" width="%g" height="%g" fill="#000" fill-opacity="0"/>'
            % (prefix, side, kind, oy + 6 * i, w, h) for i, (side, w, h) in enumerate(sizes)]


def lineedit_svg(c, r, focus):
    """widgets/lineedit: Plasma's text fields (the clipboard's and the launcher's search, KRunner's
    settings). Breeze's is a raised field with a highlight glow; this is Union's text field: a dark
    well (`bg0`) with a hairline edge that firms up under the pointer and turns accent with focus."""
    step = 2 * r + 20
    parts = _nine("base", 0, r, 'fill="%s"' % c["bg0"], 'fill="%s"' % c["border"])
    parts += _hints("base", "margin", 0, (("top", 1, 4), ("left", 6, 1), ("right", 6, 1), ("bottom", 1, 4)))
    for row, (prefix, ring) in enumerate((("hover", 'fill="%s"' % c["border_strong"]),
                                          ("focus", 'fill="%s"' % c["accent"]),
                                          ("focusframe", 'fill="%s" fill-opacity="%g"' % (c["accent"], focus))), 1):
        oy = row * step
        parts += _nine(prefix, oy, r, None, ring, 1)
        parts += _hints(prefix, "margin", oy, (("top", 1, 1), ("left", 1, 1), ("right", 1, 1), ("bottom", 1, 1)))
    parts.append('<rect id="hint-focus-over-base" x="320" y="0" width="1" height="1" fill="#000" fill-opacity="0"/>')
    return '<svg xmlns="http://www.w3.org/2000/svg" width="340" height="%d">\n%s\n</svg>\n' % (4 * step, "\n".join(parts))


def scrollbar_svg(c):
    """widgets/scrollbar: Plasma's scroll bars (long popups: the clipboard, notifications, KRunner).

    Breeze's is a 2 px line that grows into an outlined bar with a track. This is Union's: no track,
    a 6 px pill in the text colour, faint at rest and firmer under the pointer, in a 12 px lane."""
    T, P = 12, 3                            # lane width, padding around the pill
    r = (T - 2 * P) / 2
    step = 2 * r + 20
    pill = 'fill="%s" fill-opacity="%%g"' % c["fg"]
    parts = []
    rows = (("background-vertical", None), ("background-horizontal", None),
            ("slider", pill % 0.16), ("mouseover-slider", pill % 0.30))
    for row, (prefix, fill) in enumerate(rows):
        oy = row * step
        parts += _nine(prefix, oy, r, fill)
        if fill:
            parts += _hints(prefix, "inset", oy, tuple((s, P, P) for s in ("top", "left", "right", "bottom")))
    # the size is the pill's: Plasma adds the insets around it to make the lane
    parts.append('<rect id="hint-scrollbar-size" x="320" y="0" width="%g" height="%g" fill="#000" fill-opacity="0"/>' % (2 * r, 2 * r))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="340" height="%d">\n%s\n</svg>\n' % (len(rows) * step, "\n".join(parts))


def checkmarks_svg(c, r):
    """widgets/checkmarks: the mark of Plasma's check boxes. Plasma draws it over a button frame,
    filling the box, fading in with the check; so the element is Union's checked box whole: the
    control blue, the corner of the button frame under it, a light tick."""
    S = 16
    tick = '<path d="M4.2 8.3l2.5 2.4 5.1-5.3" fill="none" stroke="%s" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>' % c["fg"]
    box = '<rect x="0" y="0" width="%d" height="%d" rx="%g" fill="%s"/>' % (S, S, r, c["control_fill"])
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">\n<g id="checkbox">%s%s%s</g>\n</svg>\n'
            % (S, S, _pin(0, 0, S, S), box, tick))


def radiobutton_svg(c, focus):
    """widgets/radiobutton: Plasma's radio buttons, as Union draws them: a dark well with a clear edge,
    filled with the control blue when chosen, a light dot in it; focus is the accent ring."""
    S, F = 16, 22
    items = []
    x = 0

    def add(name, size, body):
        nonlocal x
        cx = x + size / 2
        items.append('<g id="%s">%s%s</g>' % (name, _pin(x, 0, size, size), body.replace("CX", "%g" % cx).replace("CY", "%g" % (size / 2))))
        x += size + 4
    add("normal", S, '<circle cx="CX" cy="CY" r="7.5" fill="%s" stroke="%s" stroke-width="1"/>' % (c["bg0"], c["border_strong"]))
    add("hover", S, '<circle cx="CX" cy="CY" r="7.5" fill="none" stroke="%s" stroke-width="1"/>' % mix(c["border_strong"], c["fg"], 0.3))
    add("checked", S, '<circle cx="CX" cy="CY" r="8" fill="%s"/>' % c["control_fill"])
    add("symbol", S, '<circle cx="CX" cy="CY" r="3" fill="%s"/>' % c["fg"])
    add("focus", F, '<circle cx="CX" cy="CY" r="9.75" fill="none" stroke="%s" stroke-opacity="%g" stroke-width="1.5"/>' % (c["accent"], focus))
    add("shadow", S, "")
    items.append('<rect id="hint-size" x="%d" y="0" width="%d" height="%d" fill="#000" fill-opacity="0"/>' % (x, S, S))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">\n%s\n</svg>\n' % (x + S, F, "\n".join(items))


def slider_svg():
    """widgets/slider: groove, the filled part of it, and the handle.

    Breeze's slider paints the filled part with Highlight, which in this palette is the quiet selection
    tint and barely shows against the groove. The filled part is a value, so it carries the accent.
    """
    parts = _track_parts("groove", "groove-highlight")
    D = 20                                  # handle diameter
    handle = ('<circle cx="%%g" cy="%%g" r="%g" class="ColorScheme-ButtonBackground" fill="currentColor"/>'
              '<circle cx="%%g" cy="%%g" r="%g" class="ColorScheme-Text" fill="none" stroke="currentColor" stroke-opacity="0.30" stroke-width="1"/>'
              % (D / 2 - 1, D / 2 - 1.5))
    ring = '<circle cx="%%g" cy="%%g" r="%g" class="ColorScheme-ButtonFocus" fill="none" stroke="currentColor" stroke-width="1.5"/>' % (D / 2 - 1.75)
    shadow = '<circle cx="%%g" cy="%%g" r="%g" fill="#000" fill-opacity="0.35"/>' % (D / 2 - 0.5)
    for col, orient in enumerate(("horizontal", "vertical")):
        for row, (kind, body) in enumerate((("handle", handle), ("hover", ring), ("focus", ring), ("shadow", shadow))):
            x, y = 60 + col * 30, row * 30
            c = (x + D / 2, y + D / 2)
            parts.append('<g id="%s-slider-%s">%s%s</g>' % (orient, kind, _pin(x, y, D, D), body % (c * body.count("cx="))))
    parts.append('<rect id="hint-handle-size" x="130" y="0" width="%d" height="%d" fill="#000" fill-opacity="0"/>' % (D, D))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="160" height="130">\n%s\n%s\n</svg>\n'
            % (STYLESHEET % _SHEET, "\n".join(parts)))


# Plasma style icons. Panel and tray applets look an icon up in the Plasma style's icons/<file>.svg
# first and only then in the icon theme; without these files they fell back to Breeze's. Each element
# is one of our icon-theme sources, so an icon is drawn once. Ids not listed here keep falling back
# per element to the icon theme. Every Breeze Plasma style icon we draw ourselves is listed (compared
# with Breeze's icons/*.svgz on 2026-12-13): a missing file let Breeze's gear, power buttons, pin and
# clipboard into plasmashell beside our own icons.
PLASMA_ICONS = {
    "audio": {"audio-volume-muted": "audio-volume-muted", "audio-volume-low": "audio-volume-low",
              "audio-volume-medium": "audio-volume-medium", "audio-volume-high": "audio-volume-high",
              "audio-volume-high-warning": "audio-volume-high", "audio-volume-high-danger": "audio-volume-high"},
    "network": {"network-wired-activated": "network-wired-activated", "network-wired": "network-wired-activated",
                "network-wireless-connected-100": "network-wireless-signal-excellent",
                "network-wireless-connected-80": "network-wireless-signal-excellent",
                "network-wireless-connected-60": "network-wireless-signal-good",
                "network-wireless-connected-40": "network-wireless-signal-good",
                "network-wireless-connected-20": "network-wireless-signal-ok",
                "network-wireless-connected-00": "network-wireless-signal-ok",
                "network-wireless-100": "network-wireless-signal-excellent",
                "network-wireless-80": "network-wireless-signal-excellent",
                "network-wireless-60": "network-wireless-signal-good",
                "network-wireless-40": "network-wireless-signal-good",
                "network-wireless-20": "network-wireless-signal-ok",
                "network-wireless-0": "network-wireless-signal-ok",
                "network-flightmode-on": "network-flightmode-on", "network-flightmode-off": "network-flightmode-off",
                "network-wireless-on": "network-wireless-on", "network-wireless-off": "network-wireless-off",
                "network-mobile-on": "network-mobile-on", "network-mobile-off": "network-mobile-off",
                "network-bluetooth": "network-bluetooth", "network-bluetooth-activated": "network-bluetooth-activated"},
    "osd": {n: n for n in ("osd-duplicate", "osd-sbs-left", "osd-sbs-sright", "osd-shutd-laptop", "osd-shutd-screen")},
    "computer": {"computer-laptop": "computer-laptop"},
    "media": {"media-playback-playing": "media-playback-start", "media-playback-paused": "media-playback-pause",
              "media-playback-stopped": "media-playback-stop"},
    "kdeconnect": {"kdeconnect": "kdeconnect"},
    "klipper": {"klipper": "edit-paste"},
    "notification": {"notification-inactive": "notification-inactive", "notification-active": "notification-inactive",
                     "notification-empty": "notification-inactive", "notification-disabled": "notifications-disabled"},
    "preferences": {"preferences-desktop-display-randr": "preferences-desktop-display",
                    "preferences-desktop-notification": "preferences-desktop-notification-bell",
                    "preferences-system-bluetooth": "preferences-system-bluetooth",
                    "preferences-system-bluetooth-activated": "preferences-system-bluetooth"},
    "configure": {"configure": "configure"},
    "edit": {"edit-delete": "edit-delete"},
    "list": {"list-add": "list-add", "list-remove": "list-remove"},
    "go": {k: k for k in ("go-down", "go-home", "go-next", "go-previous", "go-up")},
    "view": {"view-refresh": "view-refresh"},
    "window": {"window-pin": "window-pin", "window-unpin": "window-unpin"},
    "document": {"document-open-recent": "document-open-recent"},
    "input": {"input-keyboard": "input-keyboard"},
    "user": {"user-desktop": "user-desktop"},
    "video": {"video-display-brightness": "brightness-high"},
    "system": {"system-lock-screen": "system-lock-screen", "system-log-out": "system-log-out",
               "system-reboot": "view-refresh", "system-search": "edit-find", "system-shutdown": "system-shutdown",
               "system-suspend": "system-suspend", "system-suspend-hibernate": "system-suspend",
               "system-switch-user": "system-switch-user", "system-user-list": "system-switch-user",
               "system-user-prompt": "system-user-prompt"},
    # its tray icon (an app icon, so duotone without this) shows in the bar while a window is shared
    "org.kde.xwaylandvideobridge": {"org.kde.xwaylandvideobridge": "org.kde.xwaylandvideobridge"},
    "akregator": {"akregator": "akregator"}, "kleopatra": {"kleopatra": "kleopatra"},
    "kmail": {"kmail": "kmail"}, "ktorrent": {"ktorrent": "ktorrent"},
    "device": {"device-notifier": "drive-removable-media-usb-pendrive"},
    "plasmavault": {"plasmavault": "plasmavault"},
    "software": {"software-updates-inactive": "update-none", "software-updates-updates": "update-low",
                 "software-updates-additional": "update-low", "software-updates-release": "update-low",
                 "software-updates-important": "update-high", "software-updates-security": "update-high"},
}


def plasma_icons_svg(ids, p):
    """One Plasma style icon file: each id a 24x24 group holding the icon-theme source's drawing."""
    c = p["colors"]
    tokens = {"{{%s}}" % k: v for k, v in c.items()}
    parts = []
    for i, (eid, source) in enumerate(sorted(ids.items())):
        path = None
        for ctx in ("status", "apps", "places", "devices", "preferences", "actions"):
            cand = os.path.join(SRC, "icons", "scalable", ctx, source + ".svg")
            if os.path.exists(cand):
                path = cand
        if not path:
            raise SystemExit("plasma icons: no source icon %s for %s" % (source, eid))
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for k, v in tokens.items():
            text = text.replace(k, v)
        body = re.sub(r"(?s)^.*?<svg[^>]*>|</svg>\s*$", "", text)
        body = re.sub(r"(?s)<style.*?</style>", "", body).strip()
        # The bar is monochrome: tray icons keep their lines and status badges, not the
        # duotone accent fill the same icons carry in apps.
        body = re.sub(r'<[^>]*fill-opacity="0\.30"[^>]*/>\s*', "", body)
        x = (i % 10) * 30
        y = (i // 10) * 30
        parts.append('<g id="%s" transform="translate(%d %d)"><rect width="24" height="24" fill="none"/>%s</g>' % (eid, x, y, body))
    rows = (len(ids) + 9) // 10
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="300" height="%d">\n%s\n%s\n</svg>\n'
            % (rows * 30, STYLESHEET % _SHEET, "\n".join(parts)))


def button_frames_svg(r, hover, press):
    """widgets/button: Plasma's own push and tool buttons (popups, tray, the launcher's "All apps").

    Breeze's file outlines a hovered tool button in the highlight colour; everywhere else in the theme
    a pointed-at control gets a soft fill and never an outline. So: tool buttons fill with the text
    colour at the palette's hover and press strengths, push buttons are the raised field Union draws
    (button colour, a faint hairline), and keyboard focus is the accent ring. Same corner radius as
    every other control.
    """
    E = 8
    rows = [
        # prefix, fill style or None, ring style or None
        ("normal", 'class="ColorScheme-ButtonBackground" fill="currentColor"',
         'class="ColorScheme-Text" fill="currentColor" fill-opacity="0.12"'),
        ("pressed", 'class="ColorScheme-Highlight" fill="currentColor"',
         'class="ColorScheme-Highlight" fill="currentColor"'),
        ("hover", None, 'class="ColorScheme-Text" fill="currentColor" fill-opacity="0.28"'),
        ("focus", None, 'class="ColorScheme-ButtonFocus" fill="currentColor"'),
        ("shadow", None, None),
        ("mask-normal", 'fill="#000"', None),
        ("toolbutton-hover", 'class="ColorScheme-Text" fill="currentColor" fill-opacity="%.2f"' % hover, None),
        ("toolbutton-pressed", 'class="ColorScheme-Text" fill="currentColor" fill-opacity="%.2f"' % press, None),
        ("toolbutton-focus", None, 'class="ColorScheme-ButtonFocus" fill="currentColor" fill-opacity="0.6"'),
    ]
    parts = []
    for row, (prefix, fill, ring) in enumerate(rows):
        outset = prefix in ("hover", "focus", "shadow", "toolbutton-focus")
        ox, oy = 0, row * (2 * r + E + 10)
        pos = {
            "topleft": (ox, oy, r, r), "top": (ox + r + 2, oy, E, r), "topright": (ox + r + E + 4, oy, r, r),
            "left": (ox, oy + r + 2, r, E), "center": (ox + r + 2, oy + r + 2, E, E), "right": (ox + r + E + 4, oy + r + 2, r, E),
            "bottomleft": (ox, oy + r + E + 4, r, r), "bottom": (ox + r + 2, oy + r + E + 4, E, r),
            "bottomright": (ox + r + E + 4, oy + r + E + 4, r, r),
        }
        for name, (x, y, w, h) in pos.items():
            body = _pin(x, y, w, h)
            corner = name in ("topleft", "topright", "bottomleft", "bottomright")
            if fill:
                body += ('<path d="%s" %s/>' % (_corner_path(name, x, y, r), fill) if corner
                         else '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, fill))
            if ring:
                # overlay frames (hover, focus) are drawn by Plasma outset by their 1 px margin, so
                # their ring is drawn 1 px in, to land on the button's own edge
                o = 1 if outset else 0
                if corner:
                    cx = x + (o if name.endswith("left") else 0)
                    cy = y + (o if name.startswith("top") else 0)
                    body += '<path d="%s" %s/>' % (_corner_ring(name, cx, cy, r - o), ring)
                elif name != "center":
                    edge = {"top": (x, y + o, w, 1), "bottom": (x, y + h - 1 - o, w, 1),
                            "left": (x + o, y, 1, h), "right": (x + w - 1 - o, y, 1, h)}[name]
                    body += '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (edge + (ring,))
            parts.append('<g id="%s-%s">%s</g>' % (prefix, name, body))
        # content margins: the same padding as Union's buttons. Plasma draws the hover and focus
        # frames outset by their own margins (the corner size when no hint is given), so those get
        # 1 px: the ring sits on the button's edge instead of a second outline around it.
        margins = ((("top", 1, 1), ("left", 1, 1), ("right", 1, 1), ("bottom", 1, 1)) if outset
                   else (("top", 1, 4), ("left", 6, 1), ("right", 6, 1), ("bottom", 1, 4)))
        for i, (m, w, h) in enumerate(margins):
            parts.append('<rect id="%s-hint-%s-margin" x="300" y="%d" width="%d" height="%d" fill="#000" fill-opacity="0"/>'
                         % (prefix, m, oy + 6 * i, w, h))
    parts.append('<rect id="hint-stretch-borders" x="320" y="0" width="1" height="1" fill="#000" fill-opacity="0"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="340" height="%d">\n%s\n%s\n</svg>\n'
            % (len(rows) * (2 * r + E + 10), STYLESHEET % _SHEET, "\n".join(parts)))


def viewitem_svg(r):
    """widgets/viewitem: the highlight of Plasma's lists (KRunner, notifications, clipboard, network...).

    Breeze's file draws the current row as an accent tint with a 1 px accent outline; the theme marks
    a selected row with the selection tint alone, as Union and the launcher do, and never outlines.
    In a list Plasma's Highlight always asks for the "hover" prefix, so hover, selected and both
    look the same: the row the keyboard and the pointer are on. "normal" is empty.
    """
    E = 8
    fill = 'class="ColorScheme-Highlight" fill="currentColor"'
    rows = [("normal", None), ("hover", fill), ("selected", fill), ("selected+hover", fill)]
    parts = []
    for row, (prefix, style) in enumerate(rows):
        ox, oy = 0, row * (2 * r + E + 10)
        pos = {
            "topleft": (ox, oy, r, r), "top": (ox + r + 2, oy, E, r), "topright": (ox + r + E + 4, oy, r, r),
            "left": (ox, oy + r + 2, r, E), "center": (ox + r + 2, oy + r + 2, E, E), "right": (ox + r + E + 4, oy + r + 2, r, E),
            "bottomleft": (ox, oy + r + E + 4, r, r), "bottom": (ox + r + 2, oy + r + E + 4, E, r),
            "bottomright": (ox + r + E + 4, oy + r + E + 4, r, r),
        }
        for name, (x, y, w, h) in pos.items():
            body = _pin(x, y, w, h)
            if style:
                body += ('<path d="%s" %s/>' % (_corner_path(name, x, y, r), style)
                         if name in ("topleft", "topright", "bottomleft", "bottomright")
                         else '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, style))
            parts.append('<g id="%s-%s">%s</g>' % (prefix, name, body))
    parts.append('<rect id="hint-stretch-borders" x="320" y="0" width="1" height="1" fill="#000" fill-opacity="0"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="340" height="%d">\n%s\n%s\n</svg>\n'
            % (len(rows) * (2 * r + E + 10), STYLESHEET % _SHEET, "\n".join(parts)))


def tasks_svg(r, hover):
    """widgets/tasks: Plasma's task manager (the dock's apps).

    Since option B of the dock canvas (2026-12-14) the icon is the tile (large/apps), so nothing is
    drawn behind it, at rest or under the pointer (a box round the icon pushed them apart, the
    user's words); the icon lights up by itself. An open app gets a short line under its icon, in
    the muted text colour, the active one in the accent; a pinned app that is not running has none
    (Plasma draws this frame, so a round dot is out of reach: an edge piece is stretched, never
    centred). The line is the middle half of the bottom edge piece, which Plasma stretches
    (hint-stretch-borders). Plasma rounds a task's icon to a standard size (32, 48): the margins
    are even, whole pixels at 1.25 and 1.5, so the room left inside a 56 px dock stays above 48.
    """
    E, IX, IT, IB, PAD = 12, 2, 4, 4, 0      # edge piece, insets (side, top, bottom), icon padding
    # since option B (2026-12-14) the icon is the tile (large/apps): nothing behind it, at rest or
    # under the pointer (the user: a box round the icon pushed them apart; the tooltip names it)
    tile = None
    lift = None
    muted = 'class="ColorScheme-Text" fill="currentColor" fill-opacity="0.45"'
    dim = 'class="ColorScheme-Text" fill="currentColor" fill-opacity="0.25"'
    accent = 'class="ColorScheme-ButtonFocus" fill="currentColor"'
    alert = 'fill="%(neutral)s"' % _SHEET
    rows = [
        # prefix, fill, line
        ("", tile, None), ("normal", tile, muted), ("focus", tile, accent), ("minimized", tile, dim),
        ("attention", tile, alert),
        ("progress", 'class="ColorScheme-ButtonFocus" fill="currentColor" fill-opacity="0.18"', None),
        ("hover", lift, None), ("launcher-hover", lift, None), ("normal-hover", lift, muted),
        ("focus-hover", lift, accent), ("minimized-hover", lift, dim), ("attention-hover", lift, alert),
    ]
    KX, KT, KB = r + IX, r + IT, r + IB   # corner pieces: the inset, then the rounded corner
    H = KT + E + KB + 14
    parts = []
    for row, (prefix, style, line) in enumerate(rows):
        ox, oy = 0, row * H
        pos = {
            "topleft": (ox, oy, KX, KT), "top": (ox + KX + 2, oy, E, KT), "topright": (ox + KX + E + 4, oy, KX, KT),
            "left": (ox, oy + KT + 2, KX, E), "center": (ox + KX + 2, oy + KT + 2, E, E),
            "right": (ox + KX + E + 4, oy + KT + 2, KX, E),
            "bottomleft": (ox, oy + KT + E + 4, KX, KB), "bottom": (ox + KX + 2, oy + KT + E + 4, E, KB),
            "bottomright": (ox + KX + E + 4, oy + KT + E + 4, KX, KB),
        }
        pid = (prefix + "-") if prefix else ""
        for name, (x, y, w, h) in pos.items():
            body = _pin(x, y, w, h)
            if style:
                # the part of the piece inside the insets
                fx = x + (IX if name.endswith("left") else 0)
                fy = y + (IT if name.startswith("top") else 0)
                fw = w - (IX if name not in ("top", "center", "bottom") else 0)
                fh = h - (IT if name.startswith("top") else IB if name.startswith("bottom") else 0)
                body += ('<path d="%s" %s/>' % (_corner_path(name, fx, fy, r), style)
                         if name in ("topleft", "topright", "bottomleft", "bottomright")
                         else '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (fx, fy, fw, fh, style))
            if line and name == "bottom":
                # 2 px in the bottom inset, under the tile, 1 px clear of the task's edge
                body += '<rect x="%g" y="%g" width="%g" height="2" rx="1" %s/>' % (x + E / 4, y + h - 2, E / 2, line)
            parts.append('<g id="%s%s">%s</g>' % (pid, name, body))
        # the same content margins in every state, so the icon does not move under the pointer:
        # inside the tile, with room round the icon
        for i, (m, w, h) in enumerate((("top", 1, IT + PAD), ("left", IX + PAD, 1), ("right", IX + PAD, 1),
                                       ("bottom", 1, IB + PAD))):
            parts.append('<rect id="%shint-%s-margin" x="300" y="%d" width="%d" height="%d" fill="#000" fill-opacity="0"/>'
                         % (pid, m, oy + 6 * i, w, h))
    parts.append('<rect id="hint-stretch-borders" x="320" y="0" width="1" height="1" fill="#000" fill-opacity="0"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="340" height="%d">\n%s\n%s\n</svg>\n'
            % (len(rows) * H, STYLESHEET % _SHEET, "\n".join(parts)))


_SHEET = {}


def build_plasma_style(p):
    name = p["name"]
    _SHEET.update({k: p["colors"][k] for k in ("fg", "bg1", "bg3", "selection", "accent", "neutral")})
    out = os.path.join(BUILD, "plasma-style", name)
    if os.path.isdir(out):
        shutil.rmtree(out)
    rad, op = p["radius"], p["opacity"]

    meta = {
        "KPlugin": {
            "Id": name, "Name": p["display_name"], "Description": p["description"],
            "Version": p["version"], "License": p["license"],
            "Authors": [{"Name": p["author"]}],
            "Category": "Plasma Theme",
        },
        "X-Plasma-API-Minimum-Version": "6.0",
        # as Breeze's own styles carry it. Without it the logout screen (a separate process) ignores
        # the Complementary colour set and draws its labels in the Window text colour: dark text on
        # its black backdrop in the light variant (probed 2026-12-13: an empty package without this key
        # did it, the same package with it did not)
        "X-Plasma-API": "5.0",
    }
    write(os.path.join(out, "metadata.json"), json.dumps(meta, indent=2) + "\n")
    write(os.path.join(out, "colors"), color_scheme(p))
    write(os.path.join(out, "plasmarc"), ini([
        ("ContrastEffect", [("enabled", "true"), ("contrast", "0.4"), ("intensity", "0.6"), ("saturation", "1.4")]),
        ("AdaptiveTransparency", [("enabled", "true")]),
        ("BlurBehindEffect", [("enabled", "true")]),
        ("Settings", [("FallbackTheme", "default")]),
    ]))

    pm = 4  # panel content margin
    # (relative path, radius, translucent opacity, border opacity, margins, borders, shadow)
    frames = [
        # the bar floats: rounded all round, a hairline edge, a soft shadow. Docked (a maximised
        # window touches it) Plasma drops the edges that meet the screen, so it goes flush.
        ("widgets/panel-background.svg", rad["panel"], op["panel"], 0.07, (pm, pm, pm, pm), "all", 16),
        ("dialogs/background.svg", rad["popup"], op["popup"], 0.08, (12, 12, 12, 12), "all", 28),
        ("widgets/tooltip.svg", rad["tooltip"], op["popup"], 0.08, (8, 10, 10, 8), "all", 18),
        ("widgets/background.svg", rad["popup"], op["popup"], 0.08, (14, 14, 14, 14), "all", 20),
    ]
    write(os.path.join(out, "widgets", "tabbar.svg"), tabbar_svg(rad["control"], p["state"]["press"]))
    write(os.path.join(out, "widgets", "slider.svg"), slider_svg())
    write(os.path.join(out, "widgets", "switch.svg"), switch_svg(p["colors"], p["state"]["focus"]))
    write(os.path.join(out, "widgets", "lineedit.svg"), lineedit_svg(p["colors"], rad["control"], p["state"]["focus"]))
    write(os.path.join(out, "widgets", "scrollbar.svg"), scrollbar_svg(p["colors"]))
    write(os.path.join(out, "widgets", "checkmarks.svg"), checkmarks_svg(p["colors"], rad["control"]))
    write(os.path.join(out, "widgets", "radiobutton.svg"), radiobutton_svg(p["colors"], p["state"]["focus"]))
    for orient in ("horizontal", "vertical"):
        write(os.path.join(out, "widgets", "bar_meter_%s.svg" % orient), bar_meter_svg())
    write(os.path.join(out, "widgets", "button.svg"),
          button_frames_svg(rad["control"], p["state"]["hover"], p["state"]["press"]))
    write(os.path.join(out, "widgets", "viewitem.svg"), viewitem_svg(rad["control"]))
    write(os.path.join(out, "widgets", "tasks.svg"), tasks_svg(rad["control"], p["state"]["hover"]))
    for fname, ids in PLASMA_ICONS.items():
        write(os.path.join(out, "icons", fname + ".svg"), plasma_icons_svg(ids, p))

    for rel, r, alpha, border, margins, borders, shadow in frames:
        # translucent: used when KWin blur is on; root and opaque/: solid. solid/ is asked for by name:
        # the bar when it turns opaque (a maximised window), Plasma's menus, combo box lists and
        # tooltips; without it those fell back to Breeze's frames
        write(os.path.join(out, "translucent", rel), frame_svg(r, alpha, border, margins, borders, shadow))
        for sub in ("", "opaque"):
            write(os.path.join(out, sub, rel), frame_svg(r, 1.0, border, margins, borders, shadow))
        # solid/widgets/tooltip is drawn inside a window by PC3 menus, combo box lists and tooltips,
        # with its "shadow" frame round it: KWin's shadow pieces showed there as dark corner squares
        solid_shadow = None if rel == "widgets/tooltip.svg" else shadow
        write(os.path.join(out, "solid", rel), frame_svg(r, 1.0, border, margins, borders, solid_shadow))


# --------------------------------------------------------------------------
# wallpaper: "Bloom", drawn from the palette's wallpaper block. Python's standard library can blur
# nothing and write no JPEG, so tools/render-wallpaper.ps1 renders wallpaper_svg() once into
# src/wallpaper/bloom.jpg; check.py fails when the palette changed and the picture was not redone.

WALLPAPER_W, WALLPAPER_H = 3840, 2160


def wallpaper_svg(p):
    w = p["wallpaper"]
    blooms = "".join('<circle cx="%g" cy="%g" r="%g" fill="%s" fill-opacity="%g"/>'
                     % (b["x"], b["y"], b["r"], b["color"], b["opacity"]) for b in w["blooms"])
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            '<defs><filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{blur}"/></filter>'
            '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"/>'
            '<feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 {grain} 0"/></filter></defs>'
            '<rect width="{W}" height="{H}" fill="{ground}"/><g filter="url(#blur)">{blooms}</g>'
            '<rect width="{W}" height="{H}" filter="url(#grain)"/></svg>\n'
            ).format(W=WALLPAPER_W, H=WALLPAPER_H, blur=w["blur"], grain=w["grain"], ground=w["ground"], blooms=blooms)


def wallpaper_digest(p):
    return hashlib.sha256(wallpaper_svg(p).encode("utf-8")).hexdigest()


def build_wallpaper(p):
    """One picture for the desktop and the lock screen, in both variants: Bloom is mid-dark and
    quiet enough under either bar."""
    name = p["name"]
    src = os.path.join(SRC, "wallpaper")
    out = os.path.join(BUILD, "wallpaper", name)
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(os.path.join(out, "contents", "images"))
    shutil.copyfile(os.path.join(src, "bloom.jpg"), os.path.join(out, "contents", "images", "%dx%d.jpg" % (WALLPAPER_W, WALLPAPER_H)))
    meta = {"KPlugin": {"Id": name, "Name": "%s · Bloom" % p["family_name"],
                        "License": p["license"], "Authors": [{"Name": p["author"]}]}}
    write(os.path.join(out, "metadata.json"), json.dumps(meta, indent=2) + "\n")


# --------------------------------------------------------------------------
# icons: duotone SVGs from src/icons, tokens substituted, plus index.theme

def _tile_glyph(text, color, tint):
    """A line icon's body redrawn in one fixed colour: no ColorScheme classes (the loader would paint
    them in the text colour), its soft fill in the glyph colour."""
    body = re.sub(r"(?s)^.*?<svg[^>]*>|</svg>\s*$", "", text)
    body = re.sub(r'<style[^>]*>.*?</style>', "", body, flags=re.S)
    body = re.sub(r'\s*class="ColorScheme-[A-Za-z]+"', "", body)
    body = body.replace("currentColor", color)
    body = re.sub(r'fill="#[0-9a-fA-F]{6}" fill-opacity="0\.30"', 'fill="%s" fill-opacity="%s"' % (color, tint), body)
    body = body.replace('stroke-width="1.75"', 'stroke-width="1.7"')
    return body.strip()


def build_app_tiles(p, src, out, subst):
    """large/apps: every app icon again as a coloured tile with its glyph in white (the dock canvas'
    option B, 2026-12-14), for 48 px and up; the line icons stay below that. The dock's Downloads
    and trash get tiles under names of their own (my-kde-dock-*): the full-size folder and trash
    names stay Breeze's."""
    t = p["app_tiles"]
    hue_of = {name: hue for hue, names in t["apps"].items() for name in names}
    sources = {}
    apps = os.path.join(out, "scalable", "apps")
    for fname in sorted(os.listdir(apps)):
        if fname.endswith(".svg") and "-symbolic" not in fname:
            sources[fname[:-4]] = os.path.join(apps, fname)
    sources["preferences-system"] = os.path.join(out, "scalable", "preferences", "preferences-system.svg")
    def from_src(rel):
        with open(os.path.join(src, rel), encoding="utf-8") as f:
            text = f.read()
        for k, v in subst.items():
            text = text.replace(k, v)
        return text
    texts = {n: open(path, encoding="utf-8").read() for n, path in sources.items()}
    texts["my-kde-dock-downloads"] = from_src("scalable/places/folder-download.svg")
    texts["my-kde-dock-trash"] = from_src("scalable/places/user-trash.svg")
    texts["my-kde-dock-trash-full"] = texts["my-kde-dock-trash"]
    for name, text in sorted(texts.items()):
        hue = hue_of.get(name, t["default"])
        top, bottom = t["hues"][hue]
        dark = hue in t["dark_glyph"]
        color = t["glyph_dark"] if dark else t["glyph"]
        tint = "0.55" if name.endswith("-full") else ("0.22" if dark else "0.28")
        gid = "g" + re.sub(r"[^a-z0-9]", "", name)
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">\n'
            '<defs><linearGradient id="%(g)s" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="%(top)s"/><stop offset="1" stop-color="%(bottom)s"/></linearGradient>'
            '<linearGradient id="%(g)sl" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#ffffff" stop-opacity="%(hl)s"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0"/></linearGradient></defs>\n'
            # a soft shadow under the tile (two offset layers: Qt's SVG renderer has no blur)
            '<rect x="3" y="5.5" width="58" height="58" rx="14" fill="#000000" fill-opacity="0.10"/>\n'
            '<rect x="3" y="4.5" width="58" height="58" rx="13.5" fill="#000000" fill-opacity="0.14"/>\n'
            '<rect x="3" y="3" width="58" height="58" rx="13.5" fill="url(#%(g)s)"/>\n'
            # light on the top edge, a hairline round the whole tile so a pale tile holds on a pale ground
            '<rect x="3.5" y="3.5" width="57" height="57" rx="13" fill="none" stroke="url(#%(g)sl)" stroke-width="1"/>\n'
            '<rect x="3" y="3" width="58" height="58" rx="13.5" fill="none" stroke="#000000" stroke-opacity="%(edge)s" stroke-width="1"/>\n'
            '<g transform="translate(12.2 12.2) scale(1.65)">%(glyph)s</g>\n</svg>\n'
            % {"g": gid, "top": top, "bottom": bottom, "hl": "0.9" if dark else "0.35",
               "edge": "0.12" if dark else "0.08", "glyph": _tile_glyph(text, color, tint)})
        write(os.path.join(out, "large", "apps", name + ".svg"), svg)


def build_icons(p):
    name = p["name"]
    src = os.path.join(SRC, "icons")
    out = os.path.join(BUILD, "icons", name)
    if os.path.isdir(out):
        shutil.rmtree(out)
    c = p["colors"]
    subst = {"{{fg}}": c["fg"], "{{accent}}": c["accent"], "{{selection}}": c["selection"],
             "{{bg}}": c["bg1"], "{{negative}}": c["negative"], "{{neutral}}": c["neutral"],
             "{{positive}}": c["positive"]}
    dirs = []
    aliases = []
    for root, _, files in os.walk(src):
        rel = os.path.relpath(root, src).replace(os.sep, "/")
        svgs = sorted(f for f in files if f.endswith(".svg"))
        if not svgs or rel == ".":
            continue
        dirs.append(rel)
        for fname in svgs:
            with open(os.path.join(root, fname), encoding="utf-8") as f:
                text = f.read()
            for k, v in subst.items():
                text = text.replace(k, v)
            write(os.path.join(out, rel, fname), text)
        # aliases: "alias.svg -> target.svg" lines in ALIASES; the target may be in another context
        # ("../places/folder.svg"), so they are copied once every source is written
        alias_file = os.path.join(root, "ALIASES")
        if os.path.exists(alias_file):
            with open(alias_file, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        aliases.append((rel, *[s.strip() for s in line.split("->")]))
    for rel, alias, target in aliases:
        with open(os.path.normpath(os.path.join(out, rel, target)), encoding="utf-8") as f:
            text = f.read()
        if "-symbolic" in alias:
            # symbolic means monochrome: lines and status badges, no duotone fill
            text = re.sub(r'<[^>]*fill-opacity="0\.30"[^>]*/>\s*', "", text)
        write(os.path.join(out, rel, alias), text)
    # BREEZE: sources kept only for their -symbolic copies; the full-size icon is left to Breeze
    for root, _, files in os.walk(src):
        if "BREEZE" in files:
            rel = os.path.relpath(root, src).replace(os.sep, "/")
            with open(os.path.join(root, "BREEZE"), encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        os.remove(os.path.join(out, rel, line))
    # Light variant: place icons (the trash) also sit on the desktop, which keeps the dark wallpaper in
    # both variants; a see-through fill there drew dark lines on a dark ground. Their soft fill is made
    # opaque in the very colour it shows over a view (the accent at 0.30 over bg2), so Dolphin looks
    # the same. Symbolic copies have no fill left to change.
    if p["variant"] == "light":
        solid = mix(c["bg2"], c["accent"], 0.30)
        for ctx in ("places",):
            d = os.path.join(out, "scalable", ctx)
            for fname in sorted(os.listdir(d)) if os.path.isdir(d) else ():
                if "-symbolic" in fname:
                    continue
                path = os.path.join(d, fname)
                with open(path, encoding="utf-8") as f:
                    text = f.read()
                write(path, text.replace('fill="%s" fill-opacity="0.30"' % c["accent"], 'fill="%s"' % solid))
    # window buttons drawn by apps themselves (Firefox, GTK header bars) ask the icon theme for these;
    # they take the same glyphs as our Aurorae buttons (as filled outlines, see DECO_GLYPHS_FILLED), so every title bar has one set of buttons
    # Aurorae draws them in `muted`; the icon loader repaints ColorScheme-Text in the text colour, so
    # the glyph keeps that class and gets the opacity at which the text colour on the window colour
    # reads as `muted` (Plasma's notification close button was full white next to muted title bars)
    rgb = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    fg_, mu_, bg_ = rgb(c["fg"]), rgb(c["muted"]), rgb(c["bg1"])
    dim = round(sum((m - b) / (f - b) for f, m, b in zip(fg_, mu_, bg_)) / 3, 2)
    for kind, icon in (("minimize", "window-minimize"), ("maximize", "window-maximize"),
                       ("restore", "window-restore"), ("close", "window-close")):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="16" height="16">\n'
               '<style type="text/css" id="current-color-scheme">.ColorScheme-Text{color:%s;}</style>\n'
               '<path class="ColorScheme-Text" transform="translate(2 2)" fill="currentColor" fill-opacity="%.2f" fill-rule="evenodd" d="%s"/>\n</svg>\n'
               % (c["fg"], dim, DECO_GLYPHS_FILLED[kind]))
        for suffix in ("", "-symbolic"):
            write(os.path.join(out, "scalable/actions", icon + suffix + ".svg"), svg)
    if "scalable/actions" not in dirs:
        dirs.append("scalable/actions")
    build_app_tiles(p, src, out, subst)
    dirs.append("large/apps")
    dirs.sort()   # large/ before scalable/: at 48 px and up the first directory that has the name wins
    sections = [("Icon Theme", [
        ("Name", p["display_name"]), ("Comment", p["description"]),
        ("Inherits", "breeze-dark,breeze,hicolor" if p["variant"] == "dark" else "breeze,hicolor"), ("Directories", ",".join(dirs)),
        ("FollowsColorScheme", "true"), ("DesktopDefault", "48"), ("PanelDefault", "22"),
    ])]
    contexts = {"apps": "Applications", "places": "Places", "status": "Status", "actions": "Actions",
                "devices": "Devices", "mimetypes": "MimeTypes", "categories": "Categories", "emblems": "Emblems"}
    # anything else (preferences/) is Applications: KIconLoader skips a directory whose context it does not know
    for d in dirs:
        size_part, ctx = d.split("/", 1)
        ctx_name = contexts.get(ctx.split("/")[0], "Applications")
        if size_part == "large":
            sections.append((d, [("Size", "64"), ("MinSize", "44"), ("MaxSize", "512"), ("Type", "Scalable"), ("Context", ctx_name)]))
        elif size_part == "scalable":
            sections.append((d, [("Size", "48"), ("MinSize", "8"), ("MaxSize", "512"), ("Type", "Scalable"), ("Context", ctx_name)]))
        else:
            sz = size_part
            sections.append((d, [("Size", sz), ("Type", "Fixed"), ("Context", ctx_name)]))
    write(os.path.join(out, "index.theme"), ini(sections))


# --------------------------------------------------------------------------
# packages copied from src with palette tokens substituted

def _tokens(p):
    """{{token}} -> value for templates: every colour, names, fonts, radii, states."""
    c = p["colors"]
    tokens = {"{{%s}}" % k: v for k, v in c.items()}
    tokens.update({"{{name}}": p["name"], "{{display_name}}": p["display_name"], "{{family_name}}": p["family_name"], "{{family_id}}": p["family_id"], "{{version}}": p["version"],
                   "{{lnf_id}}": p["lnf_id"], "{{description}}": p["description"],
                   "{{ui_font}}": p["fonts"]["ui"], "{{mono_font}}": p["fonts"]["mono"],
                   "{{panel_height}}": str(p["panel"]["height"]), "{{dock_height}}": str(p["panel"]["dock_height"]),
                   "{{author}}": p["author"]})
    tokens.update({"{{radius_%s}}" % k: str(v) for k, v in p["radius"].items() if k != "comment"})
    tokens.update({"{{state_%s}}" % k: str(v) for k, v in p["state"].items() if not k.endswith("comment")})
    return tokens


def _subst(text, p):
    for k, v in _tokens(p).items():
        text = text.replace(k, v)
    return text


def _subst_tree(src, dst, p):
    tokens = _tokens(p)
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    for root, _, files in os.walk(src):
        rel = os.path.relpath(root, src)
        for fname in sorted(files):
            s = os.path.join(root, fname)
            d = os.path.join(dst, rel, fname)
            if fname.endswith((".qml", ".js", ".json", ".xml", ".svg", ".conf", ".desktop", ".txt", ".css", "defaults",
                               ".sh", ".service", ".path")):
                with open(s, encoding="utf-8") as f:
                    text = f.read()
                for k, v in tokens.items():
                    text = text.replace(k, v)
                write(d, text)
            else:
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copyfile(s, d)


def palette_js():
    """Palette.js for the packages both variants share (the bar's widgets, the window switcher): one
    package id each, so they carry every variant's colours and pick by the lightness of the active
    theme's background (Kirigami.Theme.backgroundColor), switching live with the global theme."""
    pals = {v: load_palette(v)["colors"] for v in VARIANTS}
    lines = [".pragma library", "// generated by tools/build.py from palette/my-kde.json; do not edit", ""]
    for v, c in pals.items():
        lines.append("var %s = %s;" % (v, json.dumps(c, sort_keys=True)))
    lines.append("var state = %s;" % json.dumps({k: v for k, v in load_palette()["state"].items() if k != "comment"},
                                                  sort_keys=True))
    lines += ["", "function c(name, background) {",
              "    return (background && background.hslLightness > 0.5 ? light : dark)[name];", "}", ""]
    return "\n".join(lines)


def _add_shared(out):
    """Copy plasmoids/_shared and the generated Palette.js into a package's contents/ui."""
    shared = os.path.join(SRC, "plasmoids", "_shared")
    for root, _, files in os.walk(shared):
        rel = os.path.relpath(root, shared)
        for fname in sorted(files):
            d = os.path.join(out, "contents", "ui", rel, fname)
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copyfile(os.path.join(root, fname), d)
    write(os.path.join(out, "contents", "ui", "Palette.js"), palette_js())


def build_plasmoids(p):
    # _shared holds code and glyphs every widget uses; it is copied into each package's
    # contents/ui, so there is one source and each package still installs on its own.
    src = os.path.join(SRC, "plasmoids")
    for pkg in sorted(os.listdir(src)):
        if pkg.startswith("_"):
            continue
        out = os.path.join(BUILD, "plasmoids", pkg)
        _subst_tree(os.path.join(src, pkg), out, p)
        _add_shared(out)


def build_dolphin(p):
    """Dolphin as a commander: settings.tsv (file, group, key, value, program default) for
    install.sh's setcfg, plus the helper for the parts that are not single keys."""
    out = os.path.join(BUILD, "dolphin")
    mono = p["fonts"]["mono"]
    rows = [
        # two panes, a path you can type into, the whole path in the title
        ("dolphinrc", "General", "SplitView", "true", "false"),
        ("dolphinrc", "General", "EditableUrl", "true", "false"),
        ("dolphinrc", "General", "ShowFullPath", "true", "false"),
        ("dolphinrc", "General", "GlobalViewProps", "true", "true"),
        # dense list rows in the monospace face
        ("dolphinrc", "DetailsMode", "UseSystemFont", "false", "true"),
        ("dolphinrc", "DetailsMode", "ViewFont", "%s,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1" % mono, ""),
        ("dolphinrc", "DetailsMode", "IconSize", "16", ""),
        # with previews on, details draws at the preview size (48 by default), not the icon size
        ("dolphinrc", "DetailsMode", "PreviewSize", "16", ""),
        # git state on every file (dolphin-plugins)
        ("dolphinrc", "VersionControl", "enabledPlugins", "Git", ""),
        # folders leave the size column empty, as in a commander: an item count arrives after the
        # column has been sized, so in the monospace face it was cut ("37 ite…")
        ("dolphinrc", "ContentDisplay", "DirectorySizeMode", "None", "ContentCount"),
        # a status bar across the bottom of each pane (item count, free space), as in an IDE, instead
        # of the small box Dolphin floats over the view's corner
        ("dolphinrc", "General", "ShowStatusBar", "FullWidth", "Small"),
        # every folder's view (details, folders first, dot files) is set by dolphin.py, in the
        # extended attribute Dolphin keeps it in
    ]
    write(os.path.join(out, "settings.tsv"), "".join("\t".join(r) + "\n" for r in rows))
    shutil.copyfile(os.path.join(SRC, "dolphin", "dolphin.py"), os.path.join(out, "dolphin.py"))


def build_dock(p):
    # the dock's two Plasma scripts (install.sh --dock / --no-dock); shared by both variants
    _subst_tree(os.path.join(SRC, "dock"), os.path.join(BUILD, "dock"), p)


def build_switcher(p):
    # Alt+Tab (KWin window switcher package); it shares the bar's line glyphs
    out = os.path.join(BUILD, "switcher", p["name"])
    _subst_tree(os.path.join(SRC, "switcher"), out, p)
    _add_shared(out)


def build_union(p):
    # application style for Union (Plasma's CSS style engine): a layer over Breeze (Union)
    _subst_tree(os.path.join(SRC, "union"), os.path.join(BUILD, "union", p["name"]), p)


def build_lookandfeel(p):
    out = os.path.join(BUILD, "look-and-feel", p["lnf_id"])
    _subst_tree(os.path.join(SRC, "look-and-feel"), out, p)
    # System Settings shows these on the Global Theme page; without them it shows Breeze's. They are
    # the README's screenshots (docs/screenshots), taken in the VM: one picture, two uses.
    shots = os.path.join(ROOT, "docs", "screenshots")
    previews = os.path.join(out, "contents", "previews")
    os.makedirs(previews, exist_ok=True)
    shutil.copyfile(os.path.join(shots, "%s-preview.png" % p["variant"]), os.path.join(previews, "preview.png"))
    shutil.copyfile(os.path.join(shots, "%s.jpg" % p["variant"]), os.path.join(previews, "fullscreenpreview.jpg"))


def build_fonts(p):
    src = os.path.join(SRC, "fonts")
    dst = os.path.join(BUILD, "fonts", p["name"])
    if os.path.isdir(src):
        copy_tree(src, dst)
    # Rendering for a dark screen at a fractional scale: greyscale anti-aliasing (no colour fringes
    # on light-on-dark text) and slight hinting (keeps the shapes of Inter and Geist Mono, only
    # snaps heights). Written for fontconfig, so every toolkit renders the same.
    write(os.path.join(BUILD, "fonts", "60-%s.conf" % p["name"]), """<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<!-- %(name)s: font rendering. Installed and removed by install.sh. -->
<fontconfig>
  <match target="font">
    <edit name="antialias" mode="assign"><bool>true</bool></edit>
    <edit name="hinting" mode="assign"><bool>true</bool></edit>
    <edit name="hintstyle" mode="assign"><const>hintslight</const></edit>
    <edit name="rgba" mode="assign"><const>none</const></edit>
    <edit name="lcdfilter" mode="assign"><const>lcddefault</const></edit>
    <edit name="embeddedbitmap" mode="assign"><bool>false</bool></edit>
  </match>
</fontconfig>
""" % p)


# --------------------------------------------------------------------------
# window decoration (Aurorae, SVG)
#
# One rounded window: title bar and body share the window colour, a 1 px outline (stronger on the
# focused window) and a soft shadow that falls a little downwards. Aurorae draws the shadow from
# the padding around the frame, so every piece carries its share of it. Buttons are line glyphs:
# a dash, a rounded square and a cross, quiet until hovered.

DECO = {
    "title": 34,        # title bar height
    "blur": 44,         # how far the shadow reaches past the shadow rectangle
    "drop": 16,         # the shadow rectangle sits this much lower than the window (a multiple of 4, see below)
    "button_w": 36, "button_h": 26, "glyph": 12,
    # side and bottom frame, in the window colour. The client area is square; inset by this much its
    # corner sits inside the rounded outline (needs > R(1 - 1/sqrt 2) + 1 px for the outline), so all
    # four corners read round without a compiled decoration.
    "frame": 4,
}


def _hex_rgb(h):
    h = h.lstrip("#")
    return "%d,%d,%d" % (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def _deco_shadow_stops(alpha):
    # a hand-fitted falloff that reads like a gaussian: dense near the window, long soft tail
    return [(0.0, alpha), (0.2, alpha * 0.62), (0.45, alpha * 0.28), (0.7, alpha * 0.09), (1.0, 0)]


def _stops(stops):
    return "".join('<stop offset="%.3f" stop-color="#000" stop-opacity="%.3f"/>' % (o, a) for o, a in stops)


def decoration_svg(p):
    c = p["colors"]
    R = p["radius"]["window"]
    blur, drop = DECO["blur"], DECO["drop"]
    PL = PR = blur
    PT = blur - drop
    PB = blur + drop
    # Every piece edge, and every edge between two shapes inside a piece, is a multiple of 4 px, so
    # it lands on whole device pixels at every quarter scale (1.25, 1.5, 1.75...). With a 14 px drop
    # the bottom row was 66 px (82.5 at 1.25, 115.5 at 1.75): the resampled piece smeared the bottom
    # outline into a grey band, and the two shadow fills of a bottom corner met on a half pixel and
    # left a faint line (2026-12-14). Extra rows, if any, are empty padding below the shadow's tail.
    PB += -(PB + R) % 4
    S = 4                       # length of the stretchable middle of each edge piece
    defs, parts = [], []
    variants = [("decoration", c["border_strong"], 0.8), ("decoration-inactive", c["border"], 0.45)]
    # piece boxes in one shared coordinate system: the window body spans
    # x in [PL, PL + 2R + S], y in [PT, PT + 2R + 2*drop + S]
    bx0, by0 = PL, PT
    bx1 = PL + 2 * R + S
    by1 = PT + 2 * R + 2 * drop + S
    # the shadow rectangle is the body moved down by `drop`
    sx0, sy0, sx1, sy1 = bx0, by0 + drop, bx1, by1 + drop
    W = bx1 + PR
    H = by1 + PB
    # where each piece is cut: corners hold the whole rounded corner of body and shadow
    xs = [0, bx0 + R, bx1 - R, W]
    ys = [0, sy0 + R, by1 - R, H]
    # the outer rows and columns are drawn at their own size; the middle ones are stretched anyway
    for edges in (xs, ys):
        if (edges[1] - edges[0]) % 4 or (edges[3] - edges[2]) % 4 or drop % 4 or R % 4 or PT % 4:
            sys.exit("aurorae: corner pieces %s are not multiples of 4 px; they blur at 1.25 and 1.75"
                     % [b - a for a, b in zip(edges, edges[1:])])
    names = [["topleft", "top", "topright"], ["left", "center", "right"], ["bottomleft", "bottom", "bottomright"]]
    gap = 10                    # pieces are laid apart so their bounds never touch
    for vi, (prefix, outline, alpha) in enumerate(variants):
        oy = vi * (H + 3 * gap + 10)
        sid = prefix.replace("-", "_")
        stops = _stops(_deco_shadow_stops(alpha))
        corner_r = R + blur
        f = R / corner_r
        rstops = _stops([(0.0, alpha), (f, alpha)] + [(f + (1 - f) * o, a) for o, a in _deco_shadow_stops(alpha)[1:]])
        defs.append('<radialGradient id="%s_c" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="%d">%s</radialGradient>'
                    % (sid, corner_r, rstops))
        for d, (x1, y1, x2, y2) in {"l": (1, 0, 0, 0), "r": (0, 0, 1, 0), "t": (0, 1, 0, 0), "b": (0, 0, 0, 1)}.items():
            defs.append('<linearGradient id="%s_%s" x1="%d" y1="%d" x2="%d" y2="%d">%s</linearGradient>'
                        % (sid, d, x1, y1, x2, y2, stops))
        for row in range(3):
            for col in range(3):
                x0, x1 = xs[col], xs[col + 1]
                y0, y1 = ys[row], ys[row + 1]
                dx = col * gap
                dy = oy + row * gap
                el = []
                # shadow
                if row == 1 and col == 0:
                    el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#%s_l)"/>' % (x0, y0, sx0 - x0, y1 - y0, sid))
                if row == 1 and col == 2:
                    el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#%s_r)"/>' % (sx1, y0, x1 - sx1, y1 - y0, sid))
                if row == 0 and col == 1:
                    el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#%s_t)"/>' % (x0, 0, x1 - x0, sy0, sid))
                if row == 2 and col == 1:
                    el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#%s_b)"/>' % (x0, sy1, x1 - x0, H - sy1, sid))
                    # the dropped shadow rectangle shows below the window: flat, as under it
                    el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#000" fill-opacity="%.3f"/>'
                              % (x0, by1, x1 - x0, sy1 - by1, alpha))
                if row != 1 and col != 1:
                    cx = sx0 + R if col == 0 else sx1 - R
                    cy = sy0 + R if row == 0 else sy1 - R
                    # a bottom corner piece starts where the window's corner does, `drop` above the
                    # shadow's: that strip continues the side piece (its straight gradient, solid
                    # under the window), and only below it does the round falloff start. A radial
                    # fill there was lighter than the side and left a seam at the corner (seen at 1.0
                    # and 2.0, 2026-12-13).
                    ry0 = y0
                    if row == 2 and cy > y0:
                        side_x, side_w = (x0, sx0 - x0) if col == 0 else (sx1, x1 - sx1)
                        under_x, under_w = (sx0, x1 - sx0) if col == 0 else (x0, sx1 - x0)
                        el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#%s_%s)"/>'
                                  % (side_x, y0, side_w, cy - y0, sid, "l" if col == 0 else "r"))
                        el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#000" fill-opacity="%.3f"/>'
                                  % (under_x, y0, under_w, cy - y0, alpha))
                        ry0 = cy
                    el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#%s_c)" transform="translate(%d %d)" />'
                              % (x0 - cx, ry0 - cy, x1 - x0, y1 - ry0, sid, cx, cy))
                if row == 1 and col != 1:
                    # the drop puts the shadow's straight edge under the top corner pieces' reach;
                    # between shadow and body, side pieces only hold the plain gradient
                    pass
                # body: a rounded rectangle with a 1 px outline, cut to this piece
                body = ('<path fill="%s" d="M%g %gh%gv%gh%gz"/>' )
                bxa, bxb = max(x0, bx0), min(x1, bx1)
                bya, byb = max(y0, by0), min(y1, by1)
                if bxb > bxa and byb > bya:
                    if row != 1 and col != 1:
                        # corner: quarter disc and quarter ring
                        cx = bx0 + R if col == 0 else bx1 - R
                        cy = by0 + R if row == 0 else by1 - R
                        sxs = -1 if col == 0 else 1
                        sys_ = -1 if row == 0 else 1
                        ox, oyy = cx + sxs * R, cy + sys_ * R
                        # The piece holds the quarter disc and, towards the side piece, a straight
                        # part. Each is one path, disc and straight part together: drawn as a disc and
                        # a rectangle meeting at cy, both antialiased their shared edge at fractional
                        # scales and the shadow showed through as a grey line across the corner
                        # (light variant, 1.25 and 1.75, 2026-12-14).
                        sweep = 1 if (sxs * sys_) > 0 else 0   # convex: clockwise on screen when both signs agree
                        ey = y1 if row == 0 else y0            # where the straight part ends
                        el.append('<path fill="%s" d="M%g %gL%g %gA%g %g 0 0 %d %g %gL%g %gZ"/>'
                                  % (c["bg1"], ox, ey, ox, cy, R, R, sweep, cx, oyy, cx, ey))
                        ri = R - 1
                        ix, iy = cx + sxs * ri, cy + sys_ * ri
                        el.append('<path fill="%s" d="M%g %gL%g %gA%g %g 0 0 %d %g %gL%g %gA%g %g 0 0 %d %g %gL%g %gZ"/>'
                                  % (outline, ox, ey, ox, cy, R, R, sweep, cx, oyy, cx, iy, ri, ri, 1 - sweep, ix, cy, ix, ey))
                    else:
                        el.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>' % (bxa, bya, bxb - bxa, byb - bya, c["bg1"]))
                        if row == 0:
                            el.append('<rect x="%g" y="%g" width="%g" height="1" fill="%s"/>' % (bxa, by0, bxb - bxa, outline))
                        if row == 2:
                            el.append('<rect x="%g" y="%g" width="%g" height="1" fill="%s"/>' % (bxa, by1 - 1, bxb - bxa, outline))
                        if col == 0:
                            el.append('<rect x="%g" y="%g" width="1" height="%g" fill="%s"/>' % (bx0, bya, byb - bya, outline))
                        if col == 2:
                            el.append('<rect x="%g" y="%g" width="1" height="%g" fill="%s"/>' % (bx1 - 1, bya, byb - bya, outline))
                parts.append('<g id="%s-%s" transform="translate(%d %d)"><rect x="%d" y="%d" width="%d" height="%d" fill="none"/>%s</g>'
                             % (prefix, names[row][col], dx, dy, x0, y0, x1 - x0, y1 - y0, "".join(el)))
    # maximized: a flat bar, no outline, no shadow
    for prefix in ("decoration-maximized", "decoration-maximized-inactive"):
        oy = 2 * (H + 3 * gap + 10) + (40 if prefix.endswith("inactive") else 0)
        for row in range(3):
            for col in range(3):
                parts.append('<g id="%s-%s"><rect x="%d" y="%d" width="4" height="4" fill="%s"/></g>'
                             % (prefix, names[row][col], col * 6, oy + row * 6, c["bg1"]))
    total_h = 2 * (H + 3 * gap + 10) + 80
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">\n<defs>%s</defs>\n%s\n</svg>\n'
           % (W + 3 * gap, total_h, "".join(defs), "\n".join(parts)))
    return svg, (PL, PT, PR, PB)


DECO_GLYPHS = {
    "minimize": '<path d="M2.5 6h7"/>',
    "maximize": '<rect x="2.5" y="2.5" width="7" height="7" rx="1.5"/>',
    "restore": '<rect x="2.5" y="4" width="5.5" height="5.5" rx="1.25"/><path d="M4.5 2.5h3.5a1.5 1.5 0 0 1 1.5 1.5v3.5"/>',
    "close": '<path d="M3 3l6 6M9 3l-6 6"/>',
    "alldesktops": '<circle cx="6" cy="6" r="1.5"/><circle cx="6" cy="6" r="4"/>',
    "keepabove": '<path d="M3 7.5L6 4.5l3 3"/>',
    "keepbelow": '<path d="M3 4.5L6 7.5l3-3"/>',
    "shade": '<path d="M2.5 4h7"/>',
    "help": '<path d="M4.5 4.5a1.5 1.5 0 1 1 2 1.4c-.4.2-.5.5-.5.9v.4M6 9h.01"/>',
}

# The same glyphs as filled outlines (stroke 1.5, round caps, expanded by hand). GTK repaints symbolic
# icons by forcing `fill` on every shape and ignores strokes, so icons that GTK apps and Firefox load
# must be filled shapes; a stroked square turns solid and a stroked line disappears.
DECO_GLYPHS_FILLED = {
    "minimize": "M2.5 5.25h7a.75 .75 0 0 1 0 1.5h-7a.75 .75 0 0 1 0-1.5z",
    "maximize": "M4 1.75h4a2.25 2.25 0 0 1 2.25 2.25v4A2.25 2.25 0 0 1 8 10.25H4A2.25 2.25 0 0 1 1.75 8V4A2.25 2.25 0 0 1 4 1.75z"
                "M4 3.25a.75 .75 0 0 0-.75 .75v4c0 .41.34 .75 .75 .75h4c.41 0 .75-.34 .75-.75V4A.75 .75 0 0 0 8 3.25z",
    "restore": "M3.75 3.25h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2h-3a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2z"
               "M3.75 4.75a.5 .5 0 0 0-.5 .5v3c0 .28.22 .5 .5 .5h3a.5 .5 0 0 0 .5-.5v-3a.5 .5 0 0 0-.5-.5z"
               "M4.5 1.75h3.5a2.25 2.25 0 0 1 2.25 2.25v3.5a.75 .75 0 0 1-1.5 0V4a.75 .75 0 0 0-.75-.75H4.5a.75 .75 0 0 1 0-1.5z",
    "close": "M2.47 2.47a.75 .75 0 0 1 1.06 0L6 4.94l2.47-2.47a.75 .75 0 1 1 1.06 1.06L7.06 6l2.47 2.47a.75 .75 0 1 1-1.06 1.06"
             "L6 7.06 3.53 9.53a.75 .75 0 0 1-1.06-1.06L4.94 6 2.47 3.53a.75 .75 0 0 1 0-1.06z",
}


def button_svg(kind, p):
    c = p["colors"]
    w, h, g = DECO["button_w"], DECO["button_h"], DECO["glyph"]
    gx, gy = (w - g) / 2, (h - g) / 2
    # One hover, like every button in the theme (option B of the window button canvas, 2026-12-13): a
    # muted glyph; under the pointer a rounded rectangle in the hover fill and the glyph in the text
    # colour. Close is no different: a red or pink close read as heavy (the user, 2026-12-13).
    st, r = p["state"], p["radius"]["control"]
    rect = '<rect width="%d" height="%d" rx="%d" %%s/>' % (w, h, r)
    hover = (c["fg"], rect % hover_fill(c, st["hover"]))
    down = (c["fg"], rect % hover_fill(c, st["press"]))
    states = [
        # name, glyph colour, background
        ("active", c["muted"], ""),
        ("inactive", c["faint"], ""),
        ("hover",) + hover,
        ("hover-inactive",) + hover,
        ("pressed",) + down,
        ("pressed-inactive",) + down,
        ("deactivated", c["border_strong"], ""),
        ("deactivated-inactive", c["border_strong"], ""),
    ]
    parts = []
    for i, (state, ink, back) in enumerate(states):
        ox = i * (w + 10)
        parts.append('<g id="%s-center" transform="translate(%d 0)"><rect width="%d" height="%d" fill="none"/>%s'
                     '<g transform="translate(%g %g)" fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">%s</g></g>'
                     % (state, ox, w, h, back, gx, gy, ink, DECO_GLYPHS[kind]))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">\n%s\n</svg>\n'
            % (len(states) * (w + 10), h, "\n".join(parts)))


def build_aurorae(p):
    name = p["name"]
    c = p["colors"]
    out = os.path.join(BUILD, "aurorae", name)
    if os.path.isdir(out):
        shutil.rmtree(out)
    svg, (pl, pt, pr, pb) = decoration_svg(p)
    write(os.path.join(out, "decoration.svg"), svg)
    for kind in DECO_GLYPHS:
        write(os.path.join(out, kind + ".svg"), button_svg(kind, p))
    t, bw, bh, fr = DECO["title"], DECO["button_w"], DECO["button_h"], DECO["frame"]
    if fr <= p["radius"]["window"] * (1 - 0.5 ** 0.5) + 1:
        sys.exit("aurorae: frame %d px is too thin for a %d px corner radius" % (fr, p["radius"]["window"]))
    write(os.path.join(out, name + "rc"), ini([
        ("General", [("ActiveTextColor", _hex_rgb(c["fg"])), ("InactiveTextColor", _hex_rgb(c["muted"])),
                     ("UseTextShadow", "false"), ("HaloActive", "false"), ("HaloInactive", "false"),
                     ("TitleAlignment", "Center"), ("TitleVerticalAlignment", "Center"),
                     ("Animation", "120"), ("DecorationPosition", "0"), ("Shadow", "true")]),
        ("Layout", [("BorderLeft", str(fr)), ("BorderRight", str(fr)), ("BorderBottom", str(fr)), ("BorderTop", "0"),
                    ("TitleEdgeTop", "0"), ("TitleEdgeBottom", "0"), ("TitleEdgeLeft", "14"), ("TitleEdgeRight", "8"),
                    ("TitleEdgeTopMaximized", "0"), ("TitleEdgeBottomMaximized", "0"),
                    ("TitleEdgeLeftMaximized", "14"), ("TitleEdgeRightMaximized", "8"),
                    ("TitleBorderLeft", "10"), ("TitleBorderRight", "10"), ("TitleHeight", str(t)),
                    ("ButtonWidth", str(bw)), ("ButtonHeight", str(bh)), ("ButtonSpacing", "2"),
                    ("ButtonMarginTop", str((t - bh) // 2)), ("ButtonMarginTopMaximized", str((t - bh) // 2)),
                    ("ExplicitButtonSpacer", "10"),
                    ("PaddingLeft", str(pl)), ("PaddingTop", str(pt)), ("PaddingRight", str(pr)), ("PaddingBottom", str(pb))]),
    ]))
    write(os.path.join(out, "metadata.desktop"), ini([("Desktop Entry", [
        ("Name", p["display_name"]), ("Comment", p["description"]),
        ("X-KDE-PluginInfo-Name", name), ("X-KDE-PluginInfo-Author", p["author"]),
        ("X-KDE-PluginInfo-Version", p["version"]), ("X-KDE-PluginInfo-License", p["license"]),
        ("X-KDE-PluginInfo-Category", ""), ("X-KDE-ServiceTypes", "KWin/Decoration"),
    ])]))


# --------------------------------------------------------------------------
# VS Code: one extension holding both variants as colour themes, packed as a .vsix that the
# editor's own command line installs (code --install-extension). Syntax colours follow the Kate
# theme, so code reads the same in both editors.

VSCODE_PUBLISHER = "mykde"
VSCODE_NAME = "my-kde-theme"


def vscode_theme(p):
    c, a, b = p["colors"], p["ansi"]["normal"], p["ansi"]["bright"]
    ed = c["editor"]
    dark = p["variant"] == "dark"
    clear = "#00000000"
    colors = {
        "foreground": c["fg"], "descriptionForeground": c["muted"], "errorForeground": c["negative"],
        "icon.foreground": c["fg_soft"], "focusBorder": c["accent"] + "99", "selection.background": c["selection"],
        "widget.border": c["border"], "widget.shadow": "#00000040" if dark else "#00000018",
        "sash.hoverBorder": c["accent"],
        "textLink.foreground": c["accent"], "textLink.activeForeground": c["accent_soft"],
        "textBlockQuote.background": c["bg1"], "textBlockQuote.border": c["border_strong"],
        "textCodeBlock.background": c["bg1"], "textPreformat.foreground": a[6],
        # filled controls: the palette's control fill with the editor's ground as text
        "button.background": c["control_fill"], "button.foreground": ed,
        "button.hoverBackground": c["accent"], "button.border": clear,
        "button.secondaryBackground": c["bg3"], "button.secondaryForeground": c["fg"],
        "button.secondaryHoverBackground": c["border"],
        "badge.background": c["accent"], "badge.foreground": ed,
        "checkbox.background": c["bg2"], "checkbox.border": c["border_strong"], "checkbox.foreground": c["fg"],
        "input.background": c["bg2"], "input.border": c["border"], "input.foreground": c["fg"],
        "input.placeholderForeground": c["faint"], "inputOption.activeBorder": c["accent"],
        "inputOption.activeBackground": c["selection"], "inputOption.activeForeground": c["fg"],
        "inputValidation.errorBorder": c["negative"], "inputValidation.errorBackground": c["bg1"],
        "inputValidation.warningBorder": c["neutral"], "inputValidation.warningBackground": c["bg1"],
        "inputValidation.infoBorder": c["accent"], "inputValidation.infoBackground": c["bg1"],
        "dropdown.background": c["bg2"], "dropdown.border": c["border"], "dropdown.foreground": c["fg"],
        "dropdown.listBackground": c["bg1"],
        "scrollbar.shadow": clear, "scrollbarSlider.background": c["border"] + "99",
        "scrollbarSlider.hoverBackground": c["border_strong"] + "99",
        "scrollbarSlider.activeBackground": c["border_strong"],
        "progressBar.background": c["accent"],
        "list.activeSelectionBackground": c["selection"], "list.activeSelectionForeground": c["fg"],
        "list.inactiveSelectionBackground": c["selection_inactive"], "list.inactiveSelectionForeground": c["fg"],
        "list.hoverBackground": c["bg3"], "list.hoverForeground": c["fg"], "list.focusOutline": clear,
        "list.focusBackground": c["selection"], "list.highlightForeground": c["accent_soft"] if dark else c["accent"],
        "list.errorForeground": c["negative"], "list.warningForeground": c["neutral"],
        "list.dropBackground": c["selection"], "tree.indentGuidesStroke": c["border"],
        "activityBar.background": c["bg0"], "activityBar.foreground": c["fg_soft"],
        "activityBar.inactiveForeground": c["faint"], "activityBar.border": c["border"],
        "activityBar.activeBorder": c["accent"], "activityBarBadge.background": c["accent"],
        "activityBarBadge.foreground": ed,
        "sideBar.background": c["bg1"], "sideBar.foreground": c["fg_soft"], "sideBar.border": c["border"],
        "sideBarTitle.foreground": c["muted"], "sideBarSectionHeader.background": c["bg1"],
        "sideBarSectionHeader.foreground": c["fg_soft"], "sideBarSectionHeader.border": c["border"],
        "editorGroupHeader.tabsBackground": c["bg1"], "editorGroupHeader.tabsBorder": c["border"],
        "editorGroup.border": c["border"], "editorGroup.dropBackground": c["selection"] + "80",
        "tab.activeBackground": ed, "tab.activeForeground": c["fg"], "tab.inactiveBackground": c["bg1"],
        "tab.inactiveForeground": c["muted"], "tab.border": c["border"],
        "tab.hoverBackground": c["bg3"],
        "tab.unfocusedActiveForeground": c["fg_soft"], "tab.unfocusedInactiveForeground": c["faint"],
        "editor.background": ed, "editor.foreground": c["fg"],
        "editorLineNumber.foreground": c["faint"], "editorLineNumber.activeForeground": c["fg_soft"],
        "editorCursor.foreground": c["accent"],
        "editor.selectionBackground": c["selection"], "editor.inactiveSelectionBackground": c["selection_inactive"],
        "editor.selectionHighlightBackground": c["selection"] + "80", "editor.wordHighlightBackground": c["bg3"],
        "editor.wordHighlightStrongBackground": c["selection"] + "80",
        "editor.findMatchBackground": mix(c["accent"], ed, 0.55),
        "editor.findMatchHighlightBackground": mix(c["accent"], ed, 0.75),
        "editor.findRangeHighlightBackground": c["bg3"],
        "editor.lineHighlightBackground": c["bg1"], "editor.lineHighlightBorder": c["bg1"],
        "editor.rangeHighlightBackground": c["bg3"] + "80",
        "editorIndentGuide.background1": c["border"], "editorIndentGuide.activeBackground1": c["border_strong"],
        "editorWhitespace.foreground": c["border"], "editorRuler.foreground": c["border"],
        "editorBracketMatch.background": c["selection"], "editorBracketMatch.border": c["selection"],
        "editorBracketHighlight.foreground1": a[4], "editorBracketHighlight.foreground2": a[5],
        "editorBracketHighlight.foreground3": a[6],
        "editorBracketHighlight.unexpectedBracket.foreground": c["negative"],
        "editorCodeLens.foreground": c["faint"], "editorLink.activeForeground": c["accent"],
        "editorGutter.background": ed, "editorGutter.addedBackground": c["positive"],
        "editorGutter.modifiedBackground": c["neutral"], "editorGutter.deletedBackground": c["negative"],
        "editorError.foreground": c["negative"], "editorWarning.foreground": c["neutral"],
        "editorInfo.foreground": c["accent"], "editorHint.foreground": c["muted"],
        "editorOverviewRuler.border": c["border"],
        "editorWidget.background": c["bg1"], "editorWidget.border": c["border"], "editorWidget.foreground": c["fg"],
        "editorSuggestWidget.background": c["bg1"], "editorSuggestWidget.border": c["border"],
        "editorSuggestWidget.foreground": c["fg"], "editorSuggestWidget.selectedBackground": c["selection"],
        "editorSuggestWidget.highlightForeground": c["accent_soft"] if dark else c["accent"],
        "editorHoverWidget.background": c["bg1"], "editorHoverWidget.border": c["border"],
        "peekView.border": c["accent"], "peekViewEditor.background": c["bg1"],
        "peekViewResult.background": c["bg1"], "peekViewTitle.background": c["bg1"],
        "peekViewResult.selectionBackground": c["selection"],
        "diffEditor.insertedTextBackground": c["positive"] + "26", "diffEditor.removedTextBackground": c["negative"] + "26",
        "diffEditor.insertedLineBackground": c["positive"] + "14", "diffEditor.removedLineBackground": c["negative"] + "14",
        "panel.background": ed, "panel.border": c["border"], "panelTitle.activeForeground": c["fg"],
        "panelTitle.inactiveForeground": c["muted"], "panelTitle.activeBorder": c["accent"],
        "statusBar.background": c["bg0"], "statusBar.foreground": c["muted"], "statusBar.border": c["border"],
        "statusBar.noFolderBackground": c["bg0"], "statusBar.debuggingBackground": c["selection"],
        "statusBar.debuggingForeground": c["fg"], "statusBarItem.hoverBackground": c["bg3"],
        "statusBarItem.remoteBackground": c["selection"], "statusBarItem.remoteForeground": c["fg"],
        "titleBar.activeBackground": c["bg0"], "titleBar.activeForeground": c["fg_soft"],
        "titleBar.inactiveBackground": c["bg0"], "titleBar.inactiveForeground": c["faint"],
        "titleBar.border": c["border"],
        "menu.background": c["bg1"], "menu.foreground": c["fg"], "menu.selectionBackground": c["selection"],
        "menu.selectionForeground": c["fg"], "menu.separatorBackground": c["border"], "menu.border": c["border"],
        "menubar.selectionBackground": c["bg3"],
        "quickInput.background": c["bg1"], "quickInput.foreground": c["fg"],
        "quickInputList.focusBackground": c["selection"], "quickInputTitle.background": c["bg1"],
        "pickerGroup.foreground": c["accent_soft"] if dark else c["accent"], "pickerGroup.border": c["border"],
        "keybindingLabel.background": c["bg3"], "keybindingLabel.foreground": c["fg_soft"],
        "keybindingLabel.border": c["border"], "keybindingLabel.bottomBorder": c["border_strong"],
        "notifications.background": c["bg1"], "notifications.foreground": c["fg"], "notifications.border": c["border"],
        "notificationCenterHeader.background": c["bg1"], "notificationToast.border": c["border"],
        "notificationsErrorIcon.foreground": c["negative"], "notificationsWarningIcon.foreground": c["neutral"],
        "notificationsInfoIcon.foreground": c["accent"],
        "breadcrumb.foreground": c["muted"], "breadcrumb.focusForeground": c["fg"],
        "breadcrumb.activeSelectionForeground": c["fg"], "breadcrumbPicker.background": c["bg1"],
        "gitDecoration.modifiedResourceForeground": c["neutral"],
        "gitDecoration.addedResourceForeground": c["positive"],
        "gitDecoration.untrackedResourceForeground": c["positive"],
        "gitDecoration.deletedResourceForeground": c["negative"],
        "gitDecoration.conflictingResourceForeground": c["link_visited"],
        "gitDecoration.ignoredResourceForeground": c["faint"],
        "debugToolBar.background": c["bg1"], "debugToolBar.border": c["border"],
        "minimap.background": ed, "minimapSlider.background": c["border"] + "66",
        "terminal.background": ed, "terminal.foreground": c["fg"], "terminal.border": c["border"],
        "terminalCursor.foreground": c["accent"], "terminal.selectionBackground": c["selection"],
    }
    names = ("Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White")
    for i, n in enumerate(names):
        colors["terminal.ansi" + n] = a[i]
        colors["terminal.ansiBright" + n] = b[i]

    def rule(scope, fg=None, style=None):
        s = {}
        if fg:
            s["foreground"] = fg
        if style is not None:
            s["fontStyle"] = style
        return {"scope": scope, "settings": s}

    # the same choices as build_kate's text styles
    tokens = [
        rule(["comment", "punctuation.definition.comment"], c["faint"], "italic"),
        rule(["comment.block.documentation", "string.quoted.docstring"], c["muted"]),
        rule(["keyword", "storage.modifier", "keyword.other"], a[5]),
        rule(["keyword.control", "keyword.control.flow"], a[5], "bold"),
        rule(["keyword.control.import", "keyword.control.from", "keyword.control.export"], a[5]),
        rule(["keyword.operator", "punctuation.separator", "punctuation.accessor"], c["fg_soft"]),
        rule(["keyword.operator.new", "keyword.operator.expression", "keyword.operator.logical.python"], a[5]),
        rule(["storage.type", "entity.name.type", "entity.name.class", "support.type", "support.class",
              "entity.other.inherited-class", "entity.name.namespace"], a[6]),
        rule(["entity.name.function", "support.function", "meta.function-call entity.name.function"], a[4]),
        rule(["variable", "meta.definition.variable", "variable.other.readwrite"], c["fg"]),
        rule(["variable.language", "support.variable"], a[6]),
        rule(["string", "string.quoted", "string.template"], a[2]),
        rule(["constant.character", "constant.character.escape", "constant.other.placeholder"], a[6]),
        rule(["string.regexp", "string.interpolated"], a[1]),
        rule(["constant.numeric", "constant.language", "constant", "support.constant",
              "variable.other.constant", "variable.other.enummember"], a[3]),
        rule(["meta.preprocessor", "entity.other.attribute-name", "meta.decorator",
              "entity.name.function.decorator", "punctuation.decorator"], a[3]),
        rule(["entity.name.tag", "meta.tag.sgml"], a[5]),
        rule(["support.type.property-name", "meta.object-literal.key", "entity.name.tag.yaml"], a[4]),
        rule(["markup.heading", "entity.name.section"], c["accent"], "bold"),
        rule(["markup.bold"], None, "bold"),
        rule(["markup.italic"], None, "italic"),
        rule(["markup.underline.link", "string.other.link"], c["accent"]),
        rule(["markup.inline.raw", "markup.fenced_code"], a[6]),
        rule(["markup.quote"], c["muted"], "italic"),
        rule(["markup.inserted"], c["positive"]),
        rule(["markup.deleted"], c["negative"]),
        rule(["markup.changed"], c["neutral"]),
        rule(["invalid", "invalid.illegal"], c["negative"], "underline"),
        rule(["invalid.deprecated"], c["neutral"], "strikethrough"),
    ]
    semantic = {
        "type": a[6], "class": a[6], "interface": a[6], "struct": a[6], "enum": a[6], "namespace": a[6],
        "typeParameter": a[6], "function": a[4], "method": a[4], "macro": a[3], "enumMember": a[3],
        "variable": c["fg"], "parameter": c["fg"], "property": c["fg"], "keyword": a[5],
        "variable.readonly": a[3], "*.deprecated": {"strikethrough": True},
    }
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": p["display_name"],
        "type": "dark" if dark else "light",
        "semanticHighlighting": True,
        "colors": colors,
        "tokenColors": tokens,
        "semanticTokenColors": semantic,
    }


def build_vscode(p):
    out = os.path.join(BUILD, "vscode")
    ext = os.path.join(out, "extension")
    if os.path.isdir(out):
        shutil.rmtree(out)
    themes = []
    for v in VARIANTS:
        pv = load_palette(v)
        fname = "themes/%s.json" % pv["name"]
        write(os.path.join(ext, fname), json.dumps(vscode_theme(pv), indent=2) + "\n")
        themes.append({"label": pv["display_name"], "uiTheme": "vs-dark" if v == "dark" else "vs",
                       "path": "./" + fname})
    desc = "The my-kde palette for VS Code: Ion (dark) and Ion Mist (light), the same colours as the desktop."
    package = {
        "name": VSCODE_NAME, "displayName": p["family_name"], "description": desc,
        "version": p["version"], "publisher": VSCODE_PUBLISHER, "license": p["license"],
        "engines": {"vscode": "^1.70.0"}, "categories": ["Themes"],
        "contributes": {"themes": themes},
    }
    write(os.path.join(ext, "package.json"), json.dumps(package, indent=2) + "\n")
    manifest = """<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="%s" Version="%s" Publisher="%s"/>
    <DisplayName>%s</DisplayName>
    <Description xml:space="preserve">%s</Description>
    <Categories>Themes</Categories>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.70.0"/>
      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="ui,workspace"/>
    </Properties>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code"/>
  </Installation>
  <Dependencies/>
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/>
  </Assets>
</PackageManifest>
""" % (VSCODE_NAME, p["version"], VSCODE_PUBLISHER, p["family_name"], desc)
    types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension=".json" ContentType="application/json"/><Default Extension=".vsixmanifest" ContentType="text/xml"/></Types>
"""
    write(os.path.join(out, "extension.vsixmanifest"), manifest)
    write(os.path.join(out, "[Content_Types].xml"), types)
    # a fixed timestamp and order keep the archive byte-identical between builds
    entries = [("[Content_Types].xml", os.path.join(out, "[Content_Types].xml")),
               ("extension.vsixmanifest", os.path.join(out, "extension.vsixmanifest"))]
    for root, _, files in os.walk(ext):
        for f in sorted(files):
            full = os.path.join(root, f)
            entries.append(("extension/" + os.path.relpath(full, ext).replace(os.sep, "/"), full))
    with zipfile.ZipFile(os.path.join(out, "%s.vsix" % p["name"]), "w") as z:
        for arc, full in sorted(entries):
            info = zipfile.ZipInfo(arc, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(full, "rb") as f:
                z.writestr(info, f.read())
    shutil.copy(os.path.join(SRC, "vscode", "vscode.py"), os.path.join(out, "vscode.py"))


# --------------------------------------------------------------------------
# JetBrains IDEs (PyCharm, RustRover, IntelliJ...): a theme plugin, data only. A jar (a zip) holding
# plugin.xml, one *.theme.json per variant (the IDE's own UI) and one .icls (the editor), with the
# same syntax colours as Kate and VS Code.

JETBRAINS_ID = "org.mykde.theme"


def _hx(c):
    return c.lstrip("#")[:6].upper()


def jetbrains_icls(p):
    c, a, b = p["colors"], p["ansi"]["normal"], p["ansi"]["bright"]
    ed = c["editor"]
    dark = p["variant"] == "dark"
    colors = {
        "CARET_COLOR": c["accent"], "CARET_ROW_COLOR": c["bg1"],
        "CONSOLE_BACKGROUND_KEY": ed, "GUTTER_BACKGROUND": ed, "NOTIFICATION_BACKGROUND": c["bg2"],
        "DOCUMENTATION_COLOR": c["bg1"], "LOOKUP_COLOR": c["bg1"], "ANNOTATIONS_COLOR": c["faint"],
        "LINE_NUMBERS_COLOR": c["faint"], "LINE_NUMBER_ON_CARET_ROW_COLOR": c["fg_soft"],
        "INDENT_GUIDE": c["border"], "SELECTED_INDENT_GUIDE": c["border_strong"],
        "VISUAL_INDENT_GUIDE": c["border"], "RIGHT_MARGIN_COLOR": c["border"], "WHITESPACES": c["border"],
        "TEARLINE_COLOR": c["border"], "SELECTED_TEARLINE_COLOR": c["border_strong"],
        "METHOD_SEPARATORS_COLOR": c["border"], "FOLDED_TEXT_BORDER_COLOR": c["border"],
        "SELECTION_BACKGROUND": c["selection"], "SELECTION_FOREGROUND": "",
        "ADDED_LINES_COLOR": c["positive"], "MODIFIED_LINES_COLOR": c["neutral"],
        "DELETED_LINES_COLOR": c["negative"], "WHITESPACES_MODIFIED_LINES_COLOR": c["neutral"],
        "IGNORED_ADDED_LINES_BORDER_COLOR": c["positive"], "IGNORED_MODIFIED_LINES_BORDER_COLOR": c["neutral"],
        "IGNORED_DELETED_LINES_BORDER_COLOR": c["negative"],
        "ScrollBar.Mac.thumbColor": c["border"], "ScrollBar.Mac.Transparent.thumbColor": c["border"],
    }
    # attribute: (foreground, background, font: 1 bold 2 italic, effect colour, effect type)
    # effect types: 1 underline, 2 wave, 3 strike-through
    def at(fg=None, bg=None, font=0, effect=None, etype=None):
        return (fg, bg, font, effect, etype)
    attrs = {
        "TEXT": at(c["fg"], ed),
        "DEFAULT_IDENTIFIER": at(c["fg"]), "DEFAULT_LOCAL_VARIABLE": at(c["fg"]),
        "DEFAULT_GLOBAL_VARIABLE": at(c["fg"]), "DEFAULT_PARAMETER": at(c["fg"]),
        "DEFAULT_INSTANCE_FIELD": at(c["fg"]), "DEFAULT_REASSIGNED_LOCAL_VARIABLE": at(c["fg"]),
        "DEFAULT_REASSIGNED_PARAMETER": at(c["fg"]),
        "DEFAULT_KEYWORD": at(a[5]),
        "DEFAULT_FUNCTION_DECLARATION": at(a[4]), "DEFAULT_FUNCTION_CALL": at(a[4]),
        "DEFAULT_INSTANCE_METHOD": at(a[4]), "DEFAULT_STATIC_METHOD": at(a[4]),
        "DEFAULT_CLASS_NAME": at(a[6]), "DEFAULT_CLASS_REFERENCE": at(a[6]),
        "DEFAULT_INTERFACE_NAME": at(a[6]), "DEFAULT_PREDEFINED_SYMBOL": at(a[6]),
        "DEFAULT_STRING": at(a[2]), "DEFAULT_VALID_STRING_ESCAPE": at(a[6]),
        "DEFAULT_INVALID_STRING_ESCAPE": at(c["negative"], None, 0, c["negative"], 2),
        "DEFAULT_NUMBER": at(a[3]), "DEFAULT_CONSTANT": at(a[3]), "DEFAULT_STATIC_FIELD": at(a[3]),
        "DEFAULT_METADATA": at(a[3]),
        "DEFAULT_LINE_COMMENT": at(c["faint"], None, 2), "DEFAULT_BLOCK_COMMENT": at(c["faint"], None, 2),
        "DEFAULT_DOC_COMMENT": at(c["muted"]), "DEFAULT_DOC_COMMENT_TAG": at(c["muted"], None, 1),
        "DEFAULT_DOC_COMMENT_TAG_VALUE": at(a[6]), "DEFAULT_DOC_MARKUP": at(c["fg_soft"]),
        "DEFAULT_OPERATION_SIGN": at(c["fg_soft"]), "DEFAULT_BRACES": at(c["fg_soft"]),
        "DEFAULT_BRACKETS": at(c["fg_soft"]), "DEFAULT_PARENTHS": at(c["fg_soft"]),
        "DEFAULT_COMMA": at(c["fg_soft"]), "DEFAULT_DOT": at(c["fg_soft"]), "DEFAULT_SEMICOLON": at(c["fg_soft"]),
        "DEFAULT_LABEL": at(a[1]), "DEFAULT_TAG": at(a[5]), "DEFAULT_ATTRIBUTE": at(a[4]),
        "DEFAULT_ENTITY": at(a[6]), "DEFAULT_TEMPLATE_LANGUAGE_COLOR": at(c["fg"], c["bg1"]),
        # Python: decorators like Kate's attributes, self and keyword arguments quieter
        "PY.DECORATOR": at(a[3]), "PY.BUILTIN_NAME": at(a[6]), "PY.PREDEFINED_DEFINITION": at(a[4]),
        "PY.PREDEFINED_USAGE": at(a[6]), "PY.SELF_PARAMETER": at(c["muted"], None, 2),
        "PY.KEYWORD_ARGUMENT": at(c["fg_soft"]), "PY.FUNC_DEFINITION": at(a[4]),
        "PY.CLASS_DEFINITION": at(a[6]), "PY.STRING.B": at(a[2]), "PY.STRING.U": at(a[2]),
        # Rust: macros like Kate's preprocessor, lifetimes quieter
        "org.rust.MACRO": at(a[3]), "org.rust.LIFETIME": at(a[1], None, 2), "org.rust.ATTRIBUTE": at(a[3]),
        "org.rust.SELF_PARAMETER": at(a[5]), "org.rust.MUT_BINDING": at(c["fg"], None, 0, c["border_strong"], 1),
        "org.rust.TYPE_PARAMETER": at(a[6]), "org.rust.ENUM_VARIANT": at(a[3]),
        # diagnostics
        "ERRORS_ATTRIBUTES": at(None, None, 0, c["negative"], 2),
        "WRONG_REFERENCES_ATTRIBUTES": at(c["negative"]),
        "WARNING_ATTRIBUTES": at(None, None, 0, c["neutral"], 2),
        "WEAK_WARNING_ATTRIBUTES": at(None, None, 0, c["faint"], 2),
        "INFO_ATTRIBUTES": at(None, None, 0, c["accent"], 2),
        "DEPRECATED_ATTRIBUTES": at(None, None, 0, c["muted"], 3),
        "MARKED_FOR_REMOVAL_ATTRIBUTES": at(None, None, 0, c["negative"], 3),
        "NOT_USED_ELEMENT_ATTRIBUTES": at(c["faint"]),
        "BAD_CHARACTER": at(None, mix(c["negative"], ed, 0.7)),
        "TODO_DEFAULT_ATTRIBUTES": at(c["accent"], None, 2),
        # find, caret, braces
        "SEARCH_RESULT_ATTRIBUTES": at(None, mix(c["accent"], ed, 0.75)),
        "TEXT_SEARCH_RESULT_ATTRIBUTES": at(None, mix(c["accent"], ed, 0.55)),
        "WRITE_SEARCH_RESULT_ATTRIBUTES": at(None, mix(c["neutral"], ed, 0.7)),
        "IDENTIFIER_UNDER_CARET_ATTRIBUTES": at(None, c["bg3"]),
        "WRITE_IDENTIFIER_UNDER_CARET_ATTRIBUTES": at(None, mix(c["neutral"], ed, 0.8)),
        "MATCHED_BRACE_ATTRIBUTES": at(None, c["selection"], 1),
        "UNMATCHED_BRACE_ATTRIBUTES": at(None, mix(c["negative"], ed, 0.7)),
        "HYPERLINK_ATTRIBUTES": at(c["accent"], None, 0, c["accent"], 1),
        "FOLLOWED_HYPERLINK_ATTRIBUTES": at(c["link_visited"], None, 0, c["link_visited"], 1),
        "FOLDED_TEXT_ATTRIBUTES": at(c["muted"], c["bg3"]),
        "INLAY_DEFAULT": at(c["muted"], c["bg2"]), "INLINE_PARAMETER_HINT": at(c["muted"], c["bg2"]),
        "INLINE_PARAMETER_HINT_HIGHLIGHTED": at(c["fg"], c["bg3"]),
        "BREAKPOINT_ATTRIBUTES": at(None, mix(c["negative"], ed, 0.8)),
        "EXECUTIONPOINT_ATTRIBUTES": at(None, mix(c["accent"], ed, 0.7)),
        "LIVE_TEMPLATE_ATTRIBUTES": at(None, None, 0, c["accent"], 0),
        # diff and VCS
        "DIFF_INSERTED": at(None, mix(c["positive"], ed, 0.82)),
        "DIFF_MODIFIED": at(None, mix(c["accent"], ed, 0.82)),
        "DIFF_DELETED": at(None, mix(c["negative"], ed, 0.82)),
        "DIFF_CONFLICT": at(None, mix(c["neutral"], ed, 0.8)),
        # console: the terminal's ANSI colours
        "CONSOLE_NORMAL_OUTPUT": at(c["fg"]), "CONSOLE_ERROR_OUTPUT": at(c["negative"]),
        "CONSOLE_USER_INPUT": at(a[2]), "CONSOLE_SYSTEM_OUTPUT": at(c["muted"]),
        "LOG_ERROR_OUTPUT": at(c["negative"]), "LOG_WARNING_OUTPUT": at(c["neutral"]),
        "LOG_INFO_OUTPUT": at(c["fg"]), "LOG_DEBUG_OUTPUT": at(c["muted"]), "LOG_VERBOSE_OUTPUT": at(c["faint"]),
    }
    names = ("BLACK", "RED", "GREEN", "YELLOW", "BLUE", "MAGENTA", "CYAN", "GRAY")
    for i, n in enumerate(names):
        attrs["CONSOLE_%s_OUTPUT" % n] = at(a[i])
    for i, n in enumerate(("DARKGRAY", "RED_BRIGHT", "GREEN_BRIGHT", "YELLOW_BRIGHT", "BLUE_BRIGHT",
                           "MAGENTA_BRIGHT", "CYAN_BRIGHT", "WHITE")):
        attrs["CONSOLE_%s_OUTPUT" % n] = at(b[i])

    out = ['<scheme name="%s" version="142" parent_scheme="%s">' % (p["display_name"], "Darcula" if dark else "Default"),
           "  <metaInfo>", '    <property name="ide">idea</property>',
           '    <property name="originalScheme">%s</property>' % p["display_name"], "  </metaInfo>",
           "  <colors>"]
    for k in sorted(colors):
        out.append('    <option name="%s" value="%s" />' % (k, _hx(colors[k]) if colors[k] else ""))
    out.append("  </colors>")
    out.append("  <attributes>")
    for k in sorted(attrs):
        fg, bg, font, effect, etype = attrs[k]
        out.append('    <option name="%s">' % k)
        out.append("      <value>")
        if fg:
            out.append('        <option name="FOREGROUND" value="%s" />' % _hx(fg))
        if bg:
            out.append('        <option name="BACKGROUND" value="%s" />' % _hx(bg))
        if font:
            out.append('        <option name="FONT_TYPE" value="%d" />' % font)
        if effect:
            out.append('        <option name="EFFECT_COLOR" value="%s" />' % _hx(effect))
            out.append('        <option name="EFFECT_TYPE" value="%d" />' % etype)
        out.append("      </value>")
        out.append("    </option>")
    out.append("  </attributes>")
    out.append("</scheme>")
    return "\n".join(out) + "\n"


def _alpha(c, a):
    return "%s%02X" % (c[:7].upper(), round(a * 255))


# JetBrains draws its own title bar on Linux, with buttons from its icon set (linux/theme/kde/... under
# KDE, .../gnome/... elsewhere), one file per state. A theme may swap icons by path, so the plugin ships
# our Aurorae buttons in that shape: the same glyph, the rounded hover fill, close alike.
JB_BUTTON_STATES = ("", "Hover", "Pressed", "Inactive")


def jetbrains_button_svg(kind, state, p):
    c = p["colors"]
    g = DECO["glyph"]
    st = p["state"]
    back, ink = None, c["muted"]
    if state in ("Hover", "Pressed"):
        back, ink = hover_fill(c, st["hover"] if state == "Hover" else st["press"]), c["fg"]
    elif state == "Inactive":
        ink = c["faint"]
    circle = '<rect width="20" height="20" rx="%d" %s/>' % (p["radius"]["control"], back) if back else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20">%s'
            '<g transform="translate(%g %g)" fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round" '
            'stroke-linejoin="round">%s</g></svg>\n' % (circle, (20 - g) / 2, (20 - g) / 2, ink, DECO_GLYPHS[kind]))


def jetbrains_button_icons(p):
    """{path in the jar: svg} and the theme's icon map for the title bar buttons of one variant."""
    files, icons = {}, {}
    for kind in ("minimize", "maximize", "restore", "close"):
        for state in JB_BUTTON_STATES:
            ours = "/titlebar/%s/%s%s.svg" % (p["name"], kind, state)
            files[ours[1:]] = jetbrains_button_svg(kind, state, p)
            # the IDE asks for name_dark.svg in a dark theme; ours already fit their variant
            files[ours[1:].replace(".svg", "_dark.svg")] = files[ours[1:]]
            for desktop in ("kde", "gnome"):
                for suffix in ("", "_dark"):
                    icons["/linux/theme/%s/%s%s%s.svg" % (desktop, kind, state, suffix)] = ours.replace(".svg", suffix + ".svg")
    return files, icons


def jetbrains_theme(p):
    """The IDE's own UI. Parent: JetBrains' "Islands" theme, which draws every surface from about a
    hundred semantic colour names (text-default, tool-window-bg, selection-bg-active...); redefining
    those from the palette restyles all of it without copying its 850 keys."""
    c, s = p["colors"], p["state"]
    ed = c["editor"]
    dark = p["variant"] == "dark"
    soft = lambda col, t: mix(col, ed, t)
    hover, press = _alpha(c["fg"], s["hover"]), _alpha(c["fg"], s["press"])
    colors = {
        "transparent": _alpha(ed, 0),
        # text
        "text-default": c["fg"], "editor-text": c["fg"], "text-muted": c["fg_soft"],
        "text-secondary": c["muted"], "text-disabled": c["faint"],
        "text-over-accent": ed, "text-over-accent-inverted": c["fg"],
        "text-link": c["accent"], "text-error": c["negative"], "text-warning": c["neutral"],
        "text-success": c["positive"],
        # layers: editor and tool windows are the editor's ground, the frame is the window colour,
        # popups the view colour (as in the rest of the desktop)
        "layer-0-bg": ed, "layer-0-bg-inline": c["bg1"] if dark else c["bg1"],
        "layer-0-border": c["border"], "layer-0-border-inline": c["border"],
        "layer-1-bg": c["bg2"], "layer-1-bg-inline": c["bg3"],
        "layer-1-border": c["border"], "layer-1-border-inline": c["border_strong"],
        "layer-2-bg": c["bg3"], "layer-2-bg-inline": c["bg3"],
        "layer-2-border": c["border_strong"], "layer-2-border-inline": c["border_strong"],
        "main-window-bg": c["bg1"], "main-window-border": c["border"],
        "main-window-bg-alt": c["bg1"], "tool-window-bg-alt": ed, "editor-border-alt": c["border"],
        # accents: filled controls take the palette's control fill with the ground as text
        "accent-brand-bg": c["control_fill"], "accent-brand-border": c["accent"],
        "accent-brand-bg-secondary": soft(c["accent"], 0.78), "accent-brand-border-secondary": soft(c["accent"], 0.5),
        "accent-error-bg": c["negative"], "accent-error-border": c["negative"],
        "accent-error-bg-secondary": soft(c["negative"], 0.82), "accent-error-border-secondary": soft(c["negative"], 0.5),
        "accent-warning-bg": c["neutral"], "accent-warning-border": c["neutral"],
        "accent-warning-bg-secondary": soft(c["neutral"], 0.82), "accent-warning-border-secondary": soft(c["neutral"], 0.5),
        "accent-success-bg": c["positive"], "accent-success-border": c["positive"],
        "accent-success-bg-secondary": soft(c["positive"], 0.82), "accent-success-border-secondary": soft(c["positive"], 0.5),
        "accent-neutral-bg": c["muted"],
        # the theme's one hover: the text colour at state.hover / state.press
        "core-bg-transparent-hovered": hover, "core-bg-transparent-pressed": press,
        "core-border-transparent": _alpha(c["fg"], s["press"]),
        "selection-bg-active": c["selection"], "selection-bg-active-muted": c["selection_inactive"],
        "selection-bg-inactive": c["selection_inactive"], "selection-bg-hovered": hover,
        # tabs as everywhere in the theme (option A of the tabs canvas): the open one a chip in the
        # editor's colour with a hairline frame, no accent
        "tab-selected-bg-active": ed, "tab-selected-bg-inactive": ed,
        "tab-selected-border-active": c["border_strong"], "tab-selected-border-inactive": c["border"],
        "tab-file-color-mask-bg": _alpha(ed, 0.5),
        "toolbar-selected-bg": c["selection"], "toolbar-selected-bg-hovered": soft(c["accent"], 0.6),
        "control-bg-raised": c["bg3"], "control-border": c["border_strong"],
        "control-border-disabled": c["border"], "control-border-raised": c["border_strong"],
        "control-border-over-accent": _alpha(ed, 0.3), "control-bg-small": c["bg3"],
        "control-bg-small-disabled": c["bg2"], "control-border-small": c["border_strong"],
        "control-error-border-secondary": soft(c["negative"], 0.4),
        "control-warning-border-secondary": soft(c["neutral"], 0.4),
        "toolbar-run-bg-hovered": soft(c["positive"], 0.2), "toolbar-stop-bg-hovered": soft(c["negative"], 0.2),
        "toggle-on-notch": ed, "toggle-off-notch": c["fg_soft"], "icon-over-accent": ed,
        "icon-default-stroke": c["fg_soft"], "icon-disabled": c["faint"], "icon-green-stroke": c["positive"],
        "tree-indent-guide-border": c["border"], "search-match-bg": soft(c["accent"], 0.55),
        "presentation-assistant-bg": c["bg2"],
        "got-it-bg": c["bg3"], "got-it-border": c["border_strong"], "got-it-text-link": c["accent"],
        "got-it-text-step": c["muted"], "got-it-shortcut-bg": soft(c["accent"], 0.78),
        "got-it-contrast-button-bg": c["control_fill"],
    }
    r = p["radius"]
    return {
        "name": p["display_name"],
        "dark": dark,
        "author": p["author"],
        "parentTheme": "Islands Dark" if dark else "Islands Light",
        # by name: the scheme itself is registered in plugin.xml (bundledColorScheme); a path here is
        # not found by 2026.3 ("refers to unknown color scheme")
        "editorScheme": p["display_name"],
        "colors": {k: v.upper() if v.startswith("#") else v for k, v in colors.items()},
        # the islands' corners from the radius scale (Swing arcs are diameters)
        "icons": jetbrains_button_icons(p)[1],
        "ui": {
            "Island.arc": 2 * r["window"], "Island.arc.compact": 2 * r["control"],
            # one title bar colour, as Aurorae draws it: no per-project gradient in the corner
            **{"RecentProject.Color%d.MainToolbarGradientStart" % i: c["bg1"].upper() for i in range(1, 10)},
            # Islands Light fills "learning" balloons (the trial notice, onboarding tips) with the
            # brand colour while our got-it colours draw a quiet one: draw both alike, as Islands Dark does
            "Tooltip.Learning": {
                "background": "got-it-bg", "borderColor": "got-it-border",
                "foreground": "text-default", "Header.foreground": "text-default",
                "stepNumberForeground": "got-it-text-step", "secondaryActionForeground": "got-it-text-link",
                "linkForeground": "got-it-text-link", "linkUnderlineDefaultColor": "got-it-text-link",
                "linkUnderlineHoveredColor": "got-it-text-link", "spanBackground": "got-it-shortcut-bg",
                "spanForeground": "text-default", "codeBorderColor": "got-it-border",
                "iconFillColor": "got-it-bg", "iconBorderColor": "icon-over-accent",
            },
        },
    }


def build_jetbrains(p):
    out = os.path.join(BUILD, "jetbrains")
    if os.path.isdir(out):
        shutil.rmtree(out)
    files, providers = {}, []
    for v in VARIANTS:
        pv = load_palette(v)
        files["themes/%s.theme.json" % pv["name"]] = json.dumps(jetbrains_theme(pv), indent=2) + "\n"
        # a bundled scheme is an .icls named .xml, found by its path without the extension
        files["colorSchemes/%s.xml" % pv["name"]] = jetbrains_icls(pv)
        files.update(jetbrains_button_icons(pv)[0])
        providers.append('    <themeProvider id="%s" path="/themes/%s.theme.json" targetUi="islands"/>'
                         % (pv["name"], pv["name"]))
        providers.append('    <bundledColorScheme id="%s" path="colorSchemes/%s"/>' % (pv["display_name"], pv["name"]))
    files["META-INF/plugin.xml"] = """<idea-plugin>
  <id>%s</id>
  <name>%s</name>
  <version>%s</version>
  <vendor>%s</vendor>
  <description>The my-kde palette for JetBrains IDEs: My KDE Dark and My KDE Light, the same colours as the desktop, Kate and VS Code.</description>
  <idea-version since-build="253"/>
  <depends>com.intellij.modules.platform</depends>
  <extensions defaultExtensionNs="com.intellij">
%s
  </extensions>
</idea-plugin>
""" % (JETBRAINS_ID, p["family_name"], p["version"], p["author"], "\n".join(providers))
    for name, text in files.items():
        write(os.path.join(out, "plugin", name), text)
    # a fixed timestamp and order keep the archive byte-identical between builds
    with zipfile.ZipFile(os.path.join(out, "%s-theme.jar" % p["name"]), "w") as z:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, files[name].encode("utf-8"))
    shutil.copy(os.path.join(SRC, "jetbrains", "jetbrains.py"), os.path.join(out, "jetbrains.py"))


def build_gtk(p):
    """GTK apps (src/gtk): a layer over Breeze GTK in our corners, hover, focus and tabs, one file per
    variant. install.sh (and the follower on a switch) puts the active one into the user's
    gtk-3.0 and gtk-4.0 gtk.css between markers, after KDE's own colors.css import."""
    out = os.path.join(BUILD, "gtk")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(SRC, "gtk", "gtk.css"), encoding="utf-8") as f:
        write(os.path.join(out, p["name"] + ".css"), _subst(f.read(), p))
    shutil.copyfile(os.path.join(SRC, "gtk", "gtk.py"), os.path.join(out, "gtk.py"))


def build_follow(p):
    """The follower (src/follow): a script and two systemd user units that make Konsole, Kate,
    VS Code and the rest follow when the global theme is switched outside install.sh. It reads
    VS Code's settings with the same vscode.py install.sh uses."""
    out = os.path.join(BUILD, "follow")
    _subst_tree(os.path.join(SRC, "follow"), out, p)
    shutil.copyfile(os.path.join(SRC, "vscode", "vscode.py"), os.path.join(out, "vscode.py"))


COMPONENTS = {
    "aurorae": build_aurorae,
    "union": build_union,
    "colors": build_colors,
    "konsole": build_konsole,
    "kate": build_kate,
    "plasma": build_plasma_style,
    "wallpaper": build_wallpaper,
    "icons": build_icons,
    "plasmoids": build_plasmoids,
    "switcher": build_switcher,
    "dock": build_dock,
    "dolphin": build_dolphin,
    "lookandfeel": build_lookandfeel,
    "fonts": build_fonts,
    "vscode": build_vscode,
    "jetbrains": build_jetbrains,
    "gtk": build_gtk,
    "follow": build_follow,
}

# built once per palette variant (my-kde, my-kde-light); the rest is shared and reads its colours
# from the active colour scheme at run time
PER_VARIANT = {"aurorae", "union", "colors", "konsole", "kate", "plasma", "icons", "lookandfeel", "gtk"}


def main(argv):
    if "--list" in argv:
        print("\n".join(COMPONENTS))
        return 0
    wanted = [a for a in argv if not a.startswith("-")] or list(COMPONENTS)
    unknown = [w for w in wanted if w not in COMPONENTS]
    if unknown:
        print("build: unknown component(s): %s (see --list)" % ", ".join(unknown), file=sys.stderr)
        return 2
    palettes = {v: load_palette(v) for v in VARIANTS}
    # install.sh selects Kate's and VS Code's theme by its shown name, not by the package id
    write(os.path.join(BUILD, "names.tsv"), "".join("%s\t%s\n" % (pv["name"], pv["display_name"])
                                                    for pv in palettes.values()))
    for w in wanted:
        for v in (VARIANTS if w in PER_VARIANT else ("dark",)):
            COMPONENTS[w](palettes[v])
        print("build: %-12s ok" % w)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Build every my-kde component from palette/my-kde.json into build/.

Standard library only. Output is deterministic: the same palette and sources
always give byte-identical files, so install.sh can skip unchanged ones.

    python3 tools/build.py            # build everything
    python3 tools/build.py colors     # only the named components
    python3 tools/build.py --list     # list components
"""

import json
import re
import math
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
BUILD = os.path.join(ROOT, "build")


# --------------------------------------------------------------------------
# helpers

def load_palette():
    with open(os.path.join(ROOT, "palette", "my-kde.json"), encoding="utf-8") as f:
        return json.load(f)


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
        ("Colors:Complementary", group(c["bg0"], c["bg1"])),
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
        ("Background", [("Color", csv(c["bg0"]))]),
        ("BackgroundFaint", [("Color", csv(c["bg0"]))]),
        ("BackgroundIntense", [("Color", csv(c["bg1"]))]),
        ("Foreground", [("Color", csv(c["fg"]))]),
        ("ForegroundFaint", [("Color", csv(c["muted"]))]),
        ("ForegroundIntense", [("Color", csv(a["bright"][7]))]),  # never pure white
    ]
    for i in range(8):
        sections.append(("Color%d" % i, [("Color", csv(a["normal"][i]))]))
        sections.append(("Color%dFaint" % i, [("Color", csv(mix(a["normal"][i], c["bg0"], 0.35)))]))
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

    # Konsole's tab bar takes a Qt style sheet of its own (konsolerc [TabBar]). It lets the open
    # tab take the terminal's colour, which the application style cannot: there one open-tab colour
    # serves every application, and Dolphin's view is lighter than a terminal.
    fg = c["fg"].lstrip("#")
    hover = "rgba(%d, %d, %d, 0.06)" % (int(fg[0:2], 16), int(fg[2:4], 16), int(fg[4:6], 16))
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
    border-bottom: none;
    padding: 7px 12px;
    margin-top: 4px;
    margin-right: 2px;
    min-width: 6em;
}
QTabBar::tab:first {
    margin-left: 6px;
}
QTabBar::close-button {
    image: url(%(close)s);
    subcontrol-position: right;
    margin-right: 4px;
}
QTabBar::close-button:hover {
    image: url(%(close_hover)s);
}
QTabBar::tab:hover {
    color: %(fg)s;
    background: %(hover)s;
    border-top-left-radius: 7px;
    border-top-right-radius: 7px;
}
QTabBar::tab:selected {
    color: %(fg)s;
    background: %(bg0)s;
    border: 1px solid %(border)s;
    border-top: 2px solid %(accent)s;
    border-bottom: 1px solid %(bg0)s;
    border-top-left-radius: 7px;
    border-top-right-radius: 7px;
    margin-bottom: -1px;
}
""" % dict(c, hover=hover, close="@KONSOLE_DIR@/%s-tab-close.svg" % name,
           close_hover="@KONSOLE_DIR@/%s-tab-close-hover.svg" % name))
    for suffix, ink in (("", c["faint"]), ("-hover", c["fg"])):
        write(os.path.join(BUILD, "konsole", "%s-tab-close%s.svg" % (name, suffix)),
              '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
              '<path d="M5 5l6 6M11 5l-6 6" fill="none" stroke="%s" stroke-width="1.4" stroke-linecap="round"/></svg>\n'
              % ink)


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
        "BackgroundColor": c["bg0"],
        "CodeFolding": c["bg3"],
        "BracketMatching": c["selection"],
        "CurrentLine": c["bg1"],
        "IconBorder": c["bg0"],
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
        "ReplaceHighlight": mix(c["positive"], c["bg0"], 0.6),
        "SavedLines": c["positive"],
        "SearchHighlight": mix(c["accent"], c["bg0"], 0.55),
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
    shadow: shadow size in px (0 = none).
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
    rounded one; otherwise that wedge shows as a light notch.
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
    for sid, (x, y, w, h, paint) in cells.items():
        out.append('<rect id="%s" x="%g" y="%g" width="%g" height="%g" fill="%s"/>' % (sid, x, y, w, h, paint))
    for i, side in enumerate(("top", "left", "right", "bottom")):
        out.append('<rect id="shadow-hint-%s-margin" x="300" y="%d" width="%d" height="%d" fill="#000" fill-opacity="0"/>'
                   % (side, 300 + 20 * i, s, s))
    return "\n".join(out)


def tabbar_svg():
    """widgets/tabbar: the marker under an open panel widget and under the current tab.

    A 2px accent line with round ends, kept 6px in from the sides, on the edge facing the content:
    north-active-tab (panel at the top, tabs above their page) draws it at the bottom.
    """
    T, INSET, E = 2, 6, 8
    cw = INSET + T                      # corner piece: transparent inset, then a round cap
    parts = []
    acc = 'class="ColorScheme-ButtonFocus" fill="currentColor"'
    for pi, (prefix, side) in enumerate((("north", "bottom"), ("south", "top"), ("west", "right"), ("east", "left"))):
        oy = pi * 60
        horizontal = side in ("top", "bottom")
        # cells (x, y, w, h); thickness of the line strip is T, everything else transparent
        if horizontal:
            cells = {"topleft": (0, oy, cw, T), "top": (cw + 2, oy, E, T), "topright": (cw + E + 4, oy, cw, T),
                     "left": (0, oy + T + 2, cw, E), "center": (cw + 2, oy + T + 2, E, E), "right": (cw + E + 4, oy + T + 2, cw, E),
                     "bottomleft": (0, oy + T + E + 4, cw, T), "bottom": (cw + 2, oy + T + E + 4, E, T), "bottomright": (cw + E + 4, oy + T + E + 4, cw, T)}
            line_row = "bottom" if side == "bottom" else "top"
        else:
            cells = {"topleft": (0, oy, T, cw), "top": (T + 2, oy, E, cw), "topright": (T + E + 4, oy, T, cw),
                     "left": (0, oy + cw + 2, T, E), "center": (T + 2, oy + cw + 2, E, E), "right": (T + E + 4, oy + cw + 2, T, E),
                     "bottomleft": (0, oy + cw + E + 4, T, cw), "bottom": (T + 2, oy + cw + E + 4, E, cw), "bottomright": (T + E + 4, oy + cw + E + 4, T, cw)}
            line_row = side
        for name, (x, y, w, h) in cells.items():
            body = _pin(x, y, w, h)
            if horizontal and name.startswith(line_row):
                if name == line_row:                                    # middle of the line
                    body += '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, acc)
                elif name.endswith("left"):                             # left cap at the inner end
                    body += '<path d="M%g %g A1 1 0 0 0 %g %g Z" %s/>' % (x + w, y, x + w, y + T, acc)
                else:                                                   # right cap
                    body += '<path d="M%g %g A1 1 0 0 1 %g %g Z" %s/>' % (x, y, x, y + T, acc)
            elif not horizontal and (name == line_row or name.endswith(line_row)):
                if name == line_row:
                    body += '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, acc)
                elif name.startswith("top"):
                    body += '<path d="M%g %g A1 1 0 0 1 %g %g Z" %s/>' % (x, y + h, x + T, y + h, acc)
                else:
                    body += '<path d="M%g %g A1 1 0 0 0 %g %g Z" %s/>' % (x, y, x + T, y, acc)
            parts.append('<g id="%s-active-tab-%s">%s</g>' % (prefix, name, body))
        for i, m in enumerate(("top", "left", "right", "bottom")):
            parts.append('<rect id="%s-active-tab-hint-%s-margin" x="300" y="%d" width="1" height="1" fill="#000" fill-opacity="0"/>'
                         % (prefix, m, oy + 4 * i))
        parts.append('<rect id="%s-active-tab-hint-stretch-borders" x="320" y="%d" width="1" height="1" fill="#000" fill-opacity="0"/>' % (prefix, oy))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="260">\n%s\n%s\n</svg>\n'
            % (STYLESHEET % _SHEET, "\n".join(parts)))


def slider_svg():
    """widgets/slider: groove, the filled part of it, and the handle.

    Breeze's slider paints the filled part with Highlight, which in this palette is the quiet selection
    tint and barely shows against the groove. The filled part is a value, so it carries the accent.
    """
    R = 3                                   # groove: 6px thick, fully rounded ends
    E = 4
    parts = []
    styles = {"groove": 'class="ColorScheme-Text" fill="currentColor" fill-opacity="0.16"',
              "groove-highlight": 'class="ColorScheme-ButtonFocus" fill="currentColor"'}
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
# per element to the icon theme.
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
                "network-wireless-0": "network-wireless-signal-ok"},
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
        for ctx in ("status", "apps", "places"):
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


_SHEET = {}


def build_plasma_style(p):
    name = p["name"]
    _SHEET.update({k: p["colors"][k] for k in ("fg", "bg1", "bg3", "selection", "accent")})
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
    write(os.path.join(out, "widgets", "tabbar.svg"), tabbar_svg())
    write(os.path.join(out, "widgets", "slider.svg"), slider_svg())
    for fname, ids in PLASMA_ICONS.items():
        write(os.path.join(out, "icons", fname + ".svg"), plasma_icons_svg(ids, p))

    for rel, r, alpha, border, margins, borders, shadow in frames:
        # translucent: used when KWin blur is on; root and opaque/: solid
        write(os.path.join(out, "translucent", rel), frame_svg(r, alpha, border, margins, borders, shadow))
        write(os.path.join(out, rel), frame_svg(r, 1.0, border, margins, borders, shadow))
        write(os.path.join(out, "opaque", rel), frame_svg(r, 1.0, border, margins, borders, shadow))


# --------------------------------------------------------------------------
# wallpaper: a prepared photo (see src/wallpaper/SOURCE.md), packaged for Plasma

def build_wallpaper(p):
    name = p["name"]
    src = os.path.join(SRC, "wallpaper")
    out = os.path.join(BUILD, "wallpaper", name)
    if os.path.isdir(out):
        shutil.rmtree(out)
    images = os.path.join(out, "contents", "images")
    os.makedirs(images)
    shutil.copyfile(os.path.join(src, "charger-desktop.jpg"), os.path.join(images, "3840x2160.jpg"))
    # not a resolution variant: the lock screen points at this file directly
    os.makedirs(os.path.join(out, "contents", "lock"))
    shutil.copyfile(os.path.join(src, "charger-lock.jpg"), os.path.join(out, "contents", "lock", "3840x2160.jpg"))
    shutil.copyfile(os.path.join(src, "SOURCE.md"), os.path.join(out, "SOURCE.md"))
    meta = {"KPlugin": {"Id": name, "Name": "%s · 1969 Charger" % p["display_name"],
                        "License": "Pexels License", "Authors": [{"Name": "Ritesh Singh"}]}}
    write(os.path.join(out, "metadata.json"), json.dumps(meta, indent=2) + "\n")


# --------------------------------------------------------------------------
# icons: duotone SVGs from src/icons, tokens substituted, plus index.theme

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
        # aliases: "alias.svg -> target.svg" lines in ALIASES
        alias_file = os.path.join(root, "ALIASES")
        if os.path.exists(alias_file):
            with open(alias_file, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    alias, target = [s.strip() for s in line.split("->")]
                    with open(os.path.join(out, rel, target), encoding="utf-8") as f:
                        text = f.read()
                    if "-symbolic" in alias:
                        # symbolic means monochrome: lines and status badges, no duotone fill
                        text = re.sub(r'<[^>]*fill-opacity="0\.30"[^>]*/>\s*', "", text)
                    write(os.path.join(out, rel, alias), text)
    dirs.sort()
    sections = [("Icon Theme", [
        ("Name", p["display_name"]), ("Comment", p["description"]),
        ("Inherits", "breeze-dark,breeze,hicolor"), ("Directories", ",".join(dirs)),
        ("FollowsColorScheme", "true"), ("DesktopDefault", "48"), ("PanelDefault", "22"),
    ])]
    contexts = {"apps": "Applications", "places": "Places", "status": "Status", "actions": "Actions",
                "devices": "Devices", "mimetypes": "MimeTypes", "categories": "Categories", "emblems": "Emblems"}
    for d in dirs:
        size_part, ctx = d.split("/", 1)
        ctx_name = contexts.get(ctx.split("/")[0], "Applications")
        if size_part == "scalable":
            sections.append((d, [("Size", "48"), ("MinSize", "8"), ("MaxSize", "512"), ("Type", "Scalable"), ("Context", ctx_name)]))
        else:
            sz = size_part
            sections.append((d, [("Size", sz), ("Type", "Fixed"), ("Context", ctx_name)]))
    write(os.path.join(out, "index.theme"), ini(sections))


# --------------------------------------------------------------------------
# packages copied from src with palette tokens substituted

def _subst_tree(src, dst, p):
    c = p["colors"]
    tokens = {"{{%s}}" % k: v for k, v in c.items()}
    tokens.update({"{{name}}": p["name"], "{{display_name}}": p["display_name"], "{{version}}": p["version"],
                   "{{ui_font}}": p["fonts"]["ui"], "{{mono_font}}": p["fonts"]["mono"],
                   "{{panel_height}}": str(p["panel"]["height"]), "{{author}}": p["author"]})
    tokens.update({"{{radius_%s}}" % k: str(v) for k, v in p["radius"].items()})
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    for root, _, files in os.walk(src):
        rel = os.path.relpath(root, src)
        for fname in sorted(files):
            s = os.path.join(root, fname)
            d = os.path.join(dst, rel, fname)
            if fname.endswith((".qml", ".js", ".json", ".xml", ".svg", ".conf", ".desktop", ".txt", ".css", "defaults")):
                with open(s, encoding="utf-8") as f:
                    text = f.read()
                for k, v in tokens.items():
                    text = text.replace(k, v)
                write(d, text)
            else:
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copyfile(s, d)


def build_plasmoids(p):
    # _shared holds code and glyphs every widget uses; it is copied into each package's
    # contents/ui, so there is one source and each package still installs on its own.
    src = os.path.join(SRC, "plasmoids")
    shared = os.path.join(src, "_shared")
    for pkg in sorted(os.listdir(src)):
        if pkg.startswith("_"):
            continue
        out = os.path.join(BUILD, "plasmoids", pkg)
        _subst_tree(os.path.join(src, pkg), out, p)
        for root, _, files in os.walk(shared):
            rel = os.path.relpath(root, shared)
            for fname in sorted(files):
                d = os.path.join(out, "contents", "ui", rel, fname)
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copyfile(os.path.join(root, fname), d)


def build_union(p):
    # application style for Union (Plasma's CSS style engine): a layer over Breeze (Union)
    _subst_tree(os.path.join(SRC, "union"), os.path.join(BUILD, "union", p["name"]), p)


def build_lookandfeel(p):
    _subst_tree(os.path.join(SRC, "look-and-feel"), os.path.join(BUILD, "look-and-feel", "org.mykde.desktop"), p)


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
# cursors (Plasma 6 scalable cursors: one folder per cursor, SVG frames + metadata.json)
#
# Drawn here from a few shapes so they follow the palette: a dark body with a light outline, round
# joins and a soft shadow, like the rest of the theme. Only the busy spinner carries the accent, and
# it turns slowly. KWin draws the cursor for Wayland apps, so SVG is all it needs; anything this set
# does not draw, and X11 apps under XWayland, fall back to Breeze through Inherits.

CUR = {"box": 32, "nominal": 24, "frames": 24, "delay": 50}

ARROW = "M4 3 L4 20.5 L8.5 16.5 L11.4 23 L14.5 21.6 L11.7 15.4 L17 15.4 Z"
HAND_POINT = ("M11 14 V5.5 A2 2 0 0 1 15 5.5 V12 A1.75 1.75 0 0 1 18.5 12.4 V13 "
              "A1.75 1.75 0 0 1 22 13.4 V14 A1.6 1.6 0 0 1 25.2 14.6 V20 C25.2 24 23 26.5 19.5 26.5 "
              "H15.5 C13.5 26.5 12.3 25.6 11.2 24.2 L6.4 18.2 A1.6 1.6 0 0 1 8.6 15.9 L11 18 Z")
HAND_OPEN = ("M9 15 V9 A1.75 1.75 0 0 1 12.5 9 V7.5 A1.75 1.75 0 0 1 16 7.5 V8 A1.75 1.75 0 0 1 19.5 8 "
             "V10 A1.75 1.75 0 0 1 23 10 V20 C23 24 21 26.5 17.5 26.5 H14 C12 26.5 10.8 25.6 9.7 24.2 "
             "L5.2 18.4 A1.6 1.6 0 0 1 7.4 16.1 L9 17.5 Z")
HAND_FIST = ("M9 17 V14.5 A1.75 1.75 0 0 1 12.5 14.5 V13.2 A1.75 1.75 0 0 1 16 13.2 V13.5 "
             "A1.75 1.75 0 0 1 19.5 13.5 V14.8 A1.75 1.75 0 0 1 23 14.8 V20.5 C23 24 21 26 17.5 26 H14 "
             "C12 26 10.8 25.2 9.8 24 L6.6 19.8 A1.6 1.6 0 0 1 8.6 17.6 Z")
DOUBLE = "M3.5 16 L9.5 10.5 V14 H22.5 V10.5 L28.5 16 L22.5 21.5 V18 H9.5 V21.5 Z"
SPLIT = ("M14.75 7 H17.25 V25 H14.75 Z M3.5 16 L8.5 11.5 V14.25 H12.5 V17.75 H8.5 V20.5 Z "
         "M28.5 16 L23.5 11.5 V14.25 H19.5 V17.75 H23.5 V20.5 Z")
FOUR = ("M16 3.5 L20.5 8 H17.5 V14.5 H24 V11.5 L28.5 16 L24 20.5 V17.5 H17.5 V24 H20.5 L16 28.5 "
        "L11.5 24 H14.5 V17.5 H8 V20.5 L3.5 16 L8 11.5 V14.5 H14.5 V8 H11.5 Z")
PLUS = "M13.5 6 H18.5 V13.5 H26 V18.5 H18.5 V26 H13.5 V18.5 H6 V13.5 H13.5 Z"
IBEAM = ("M12.5 6.5 C14.5 6.5 16 7 16 8.5 C16 7 17.5 6.5 19.5 6.5 M16 8.5 V23.5 "
         "M12.5 25.5 C14.5 25.5 16 25 16 23.5 C16 25 17.5 25.5 19.5 25.5")


def _cursor_parts(c):
    """Drawing helpers bound to the palette."""
    shadow = ('<filter id="s" x="-40%" y="-40%" width="180%" height="180%">'
              '<feGaussianBlur stdDeviation="0.8"/></filter>')

    def body(d, transform=""):
        t = ' transform="%s"' % transform if transform else ""
        return ('<g%s><path d="%s" fill="#000" opacity=".3" transform="translate(0 1)" filter="url(#s)"/>'
                '<path d="%s" fill="%s" stroke="%s" stroke-width="1.5" stroke-linejoin="round"/></g>'
                % (t, d, d, c["bg0"], c["fg"]))

    def line(d, transform="", color=None, width=1.6):
        t = ' transform="%s"' % transform if transform else ""
        return ('<g%s fill="none" stroke-linecap="round" stroke-linejoin="round">'
                '<path d="%s" stroke="#000" stroke-width="%.1f" opacity=".3" transform="translate(0 1)" filter="url(#s)"/>'
                '<path d="%s" stroke="%s" stroke-width="%.1f"/>'
                '<path d="%s" stroke="%s" stroke-width="%.1f"/></g>'
                % (t, d, width + 2.4, d, c["bg0"], width + 2.2, d, color or c["fg"], width))

    def seams(*xs_ys):
        return "".join('<path d="M%s %s V%s" stroke="%s" stroke-width="1" stroke-linecap="round" opacity=".55"/>'
                       % (x, y0, y1, c["fg"]) for x, y0, y1 in xs_ys)

    def badge(cx=22.5, cy=22.5, r=5.2):
        return ('<circle cx="%s" cy="%s" r="%s" fill="#000" opacity=".3" transform="translate(0 1)" filter="url(#s)"/>'
                '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="1.3"/>'
                % (cx, cy, r, cx, cy, r, c["bg0"], c["fg"]))

    def spinner(cx, cy, r, angle, width):
        a0, a1 = math.radians(-90), math.radians(30)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        return ('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#000" stroke-width="%.2f" opacity=".3" '
                'transform="translate(0 1)" filter="url(#s)"/>'
                '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%.2f"/>'
                '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%.2f"/>'
                '<path d="M%.3f %.3f A%s %s 0 0 1 %.3f %.3f" transform="rotate(%.1f %s %s)" fill="none" '
                'stroke="%s" stroke-width="%.2f" stroke-linecap="round"/>'
                % (cx, cy, r, width + 2.6, cx, cy, r, c["bg0"], width + 2.4, cx, cy, r, c["border_strong"], width,
                   x0, y0, r, r, x1, y1, angle, cx, cy, c["accent"], width))

    def forbid(cx, cy, r, width):
        k = r * 0.7071
        d = "M%.2f %.2f L%.2f %.2f" % (cx - k, cy - k, cx + k, cy + k)
        return ('<g fill="none" stroke-linecap="round">'
                '<circle cx="%s" cy="%s" r="%s" stroke="#000" stroke-width="%.1f" opacity=".3" transform="translate(0 1)" filter="url(#s)"/>'
                '<circle cx="%s" cy="%s" r="%s" stroke="%s" stroke-width="%.1f"/><path d="%s" stroke="%s" stroke-width="%.1f"/>'
                '<circle cx="%s" cy="%s" r="%s" stroke="%s" stroke-width="%.1f"/><path d="%s" stroke="%s" stroke-width="%.1f"/></g>'
                % (cx, cy, r, width + 3, cx, cy, r, c["bg0"], width + 2.6, d, c["bg0"], width + 2.6,
                   cx, cy, r, c["negative"], width, d, c["negative"], width))

    return shadow, body, line, seams, badge, spinner, forbid


def cursor_set(p):
    """name -> (hotspot, [frame svg bodies]); one frame means a still cursor."""
    c = p["colors"]
    _, body, line, seams, badge, spinner, forbid = _cursor_parts(c)
    n = CUR["frames"]
    arrow = body(ARROW)
    mark = lambda d: '<path d="%s" fill="none" stroke="%s" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>' % (d, c["fg"])
    help_mark = (mark("M20.8 21.3 A1.75 1.75 0 1 1 23.3 22.9 C22.75 23.2 22.5 23.55 22.5 24.2")
                 + '<circle cx="22.5" cy="25.9" r=".8" fill="%s"/>' % c["fg"])
    menu = ('<rect x="18" y="17" width="11" height="12" rx="2" fill="#000" opacity=".3" transform="translate(0 1)" filter="url(#s)"/>'
            '<rect x="18" y="17" width="11" height="12" rx="2" fill="%s" stroke="%s" stroke-width="1.3"/>'
            % (c["bg0"], c["fg"])
            + "".join('<path d="M20.5 %s H26.5" stroke="%s" stroke-width="1.2" stroke-linecap="round"/>' % (y, c["muted"])
                      for y in (20.5, 23, 25.5)))
    zoom = lambda inner: (line("M19 19 L26 26", width=2.6) + body("M21 13.5 A7.5 7.5 0 1 1 6 13.5 A7.5 7.5 0 1 1 21 13.5 Z")
                          + mark(inner))
    cur = {
        "default": ((4, 3), [arrow]),
        "pointer": ((13, 3.5), [body(HAND_POINT) + seams((15, 12.4, 15.5), (18.5, 12.9, 15.8), (22, 13.9, 16.2))]),
        "openhand": ((16, 16), [body(HAND_OPEN) + seams((12.5, 9.2, 13), (16, 8.2, 12.6), (19.5, 10.2, 13))]),
        "closedhand": ((16, 18), [body(HAND_FIST) + seams((12.5, 14.7, 17), (16, 13.7, 16.6), (19.5, 15, 17))]),
        "text": ((16, 16), [line(IBEAM)]),
        "vertical-text": ((16, 16), [line(IBEAM, "rotate(90 16 16)")]),
        "help": ((4, 3), [arrow + badge() + help_mark]),
        "copy": ((4, 3), [arrow + badge() + mark("M22.5 20 V25 M20 22.5 H25")]),
        "alias": ((4, 3), [arrow + badge() + mark("M20.3 24.8 V23.2 A2.5 2.5 0 0 1 22.8 20.7 H25 M23.4 19 L25.1 20.7 L23.4 22.4")]),
        "context-menu": ((4, 3), [arrow + menu]),
        "no-drop": ((4, 3), [arrow + forbid(22.5, 22.5, 4.4, 1.8)]),
        "not-allowed": ((16, 16), [forbid(16, 16, 8, 2.4)]),
        "crosshair": ((16, 16), [line("M16 4 V12.5 M16 19.5 V28 M4 16 H12.5 M19.5 16 H28")
                                 + '<circle cx="16" cy="16" r="1.1" fill="%s"/>' % c["fg"]]),
        "cell": ((16, 16), [body(PLUS)]),
        "size_hor": ((16, 16), [body(DOUBLE)]),
        "size_ver": ((16, 16), [body(DOUBLE, "rotate(90 16 16)")]),
        "size_fdiag": ((16, 16), [body(DOUBLE, "rotate(45 16 16)")]),
        "size_bdiag": ((16, 16), [body(DOUBLE, "rotate(-45 16 16)")]),
        "col-resize": ((16, 16), [body(SPLIT)]),
        "row-resize": ((16, 16), [body(SPLIT, "rotate(90 16 16)")]),
        "fleur": ((16, 16), [body(FOUR)]),
        "zoom-in": ((13.5, 13.5), [zoom("M10.5 13.5 H16.5 M13.5 10.5 V16.5")]),
        "zoom-out": ((13.5, 13.5), [zoom("M10.5 13.5 H16.5")]),
        "wait": ((16, 16), [spinner(16, 16, 7.5, 360.0 * i / n, 2.4) for i in range(n)]),
        "progress": ((4, 3), [arrow + spinner(22.5, 22.5, 4.4, 360.0 * i / n, 2.0) for i in range(n)]),
    }
    cur["dnd-move"] = cur["closedhand"]
    cur["all-scroll"] = cur["fleur"]
    return cur


# the names applications ask for, and which drawing answers them (same map as Breeze's links)
CURSOR_ALIASES = {
    "default": "arrow left_ptr top_left_arrow size-bdiag size-fdiag size-hor size-ver",
    "pointer": "hand1 hand2 pointing_hand 9d800788f1b08800ae810202380a0822 e29285e634086352946a0e7090d73106",
    "openhand": "grab",
    "closedhand": "grabbing",
    "dnd-move": "move dnd-none 4498f0e0c1937ffe01fd06f973665830 9081237383d90e509aa00f00170e968f "
                "fcf21c00b30f7e3f83fe0dfd12e71cff",
    "text": "xterm ibeam",
    "help": "left_ptr_help question_arrow whats_this 5c6cd98b3f3ebcb1f9c7f1c204630408 d9ce0ab605698f320427677b458ad60b",
    "copy": "dnd-copy 1081e37283d90000800003c07f3ef6bf 6407b0e94181790501fd1e167b474872 b66166c04f8c3109214a4fbd64a50fc8",
    "alias": "link dnd-link 3085a0e285430894940527032f8b26df 640fb0e74195791501fd1ed57b41487f a2a266d0498c3104214a47bd64ab0fc8",
    "no-drop": "dnd-no-drop forbidden",
    "not-allowed": "circle crossed_circle 03b6e0fcb3499374a867c041f52298f0",
    "crosshair": "cross tcross",
    "cell": "plus",
    "size_hor": "ew-resize e-resize w-resize h_double_arrow sb_h_double_arrow left_side right_side",
    "size_ver": "ns-resize n-resize s-resize v_double_arrow sb_v_double_arrow top_side bottom_side "
                "00008160000006810000408080010102",
    "size_fdiag": "nwse-resize nw-resize se-resize top_left_corner bottom_right_corner",
    "size_bdiag": "nesw-resize ne-resize sw-resize top_right_corner bottom_left_corner",
    "col-resize": "split_h",
    "row-resize": "split_v",
    "fleur": "size_all",
    "wait": "watch",
    "progress": "left_ptr_watch half-busy 00000000000000020006000e7e9ffc3f 08e8e1c95fe2fc01f976f1e063a24ccd "
                "3ecb610c1bf2410f44200f48c40d3599",
}


def build_cursors(p):
    name = p["name"] + "-cursors"
    out = os.path.join(BUILD, "cursors", name)
    if os.path.isdir(out):
        shutil.rmtree(out)
    shadow = _cursor_parts(p["colors"])[0]
    box = CUR["box"]
    targets = {}
    for cname, (hot, frames) in cursor_set(p).items():
        targets[cname] = (hot, frames)
        for alias in CURSOR_ALIASES.get(cname, "").split():
            targets[alias] = (hot, frames)
    for cname, (hot, frames) in sorted(targets.items()):
        meta = []
        for i, frame in enumerate(frames):
            fn = "%s.svg" % cname if len(frames) == 1 else "%s-%02d.svg" % (cname, i + 1)
            write(os.path.join(out, "cursors_scalable", cname, fn),
                  '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">%s%s</svg>\n'
                  % (box, box, box, box, shadow, frame))
            entry = {"filename": fn, "hotspot_x": hot[0], "hotspot_y": hot[1], "nominal_size": CUR["nominal"]}
            if len(frames) > 1:
                entry["delay"] = CUR["delay"]
            meta.append(entry)
        write(os.path.join(out, "cursors_scalable", cname, "metadata.json"), json.dumps(meta, indent=4) + "\n")
    write(os.path.join(out, "index.theme"),
          "[Icon Theme]\nName=%s\nComment=%s cursors, drawn from the palette\nInherits=breeze_cursors\n"
          % (p["display_name"], p["display_name"]))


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
    "drop": 14,         # the shadow rectangle sits this much lower than the window
    "button_w": 28, "button_h": 24, "glyph": 12,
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
                    el.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#%s_c)" transform="translate(%d %d)" />'
                              % (x0 - cx, y0 - cy, x1 - x0, y1 - y0, sid, cx, cy))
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
                        # disc: from corner centre, out along x, arc to out along y
                        sweep = 1 if (sxs * sys_) > 0 else 0   # convex: clockwise on screen when both signs agree
                        el.append('<path fill="%s" d="M%g %gL%g %gA%g %g 0 0 %d %g %gZ"/>'
                                  % (c["bg1"], cx, cy, ox, cy, R, R, sweep, cx, oyy))
                        # fill the straight part of the corner piece below/above the disc
                        if row == 0 and y1 > cy:
                            el.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>'
                                      % (min(cx, ox), cy, R, y1 - cy, c["bg1"]))
                            el.append('<rect x="%g" y="%g" width="1" height="%g" fill="%s"/>'
                                      % (ox if col == 0 else ox - 1, cy, y1 - cy, outline))
                        if row == 2 and y0 < cy:
                            el.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>'
                                      % (min(cx, ox), y0, R, cy - y0, c["bg1"]))
                            el.append('<rect x="%g" y="%g" width="1" height="%g" fill="%s"/>'
                                      % (ox if col == 0 else ox - 1, y0, cy - y0, outline))
                        ri = R - 1
                        ix, iy = cx + sxs * ri, cy + sys_ * ri
                        el.append('<path fill="%s" d="M%g %gA%g %g 0 0 %d %g %gL%g %gA%g %g 0 0 %d %g %gZ"/>'
                                  % (outline, ox, cy, R, R, sweep, cx, oyy, cx, iy, ri, ri, 1 - sweep, ix, cy))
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


def button_svg(kind, p):
    c = p["colors"]
    w, h, g = DECO["button_w"], DECO["button_h"], DECO["glyph"]
    gx, gy = (w - g) / 2, (h - g) / 2
    states = [
        # name, glyph colour, background (colour, opacity) or None
        ("active", c["fg_soft"], None),
        ("inactive", c["faint"], None),
        ("hover", c["fg"], (c["close_hover"], 1.0) if kind == "close" else (c["fg"], 0.08)),
        ("hover-inactive", c["fg"], (c["close_hover"], 1.0) if kind == "close" else (c["fg"], 0.08)),
        ("pressed", c["fg"], (c["close_hover"], 0.8) if kind == "close" else (c["fg"], 0.14)),
        ("pressed-inactive", c["fg"], (c["close_hover"], 0.8) if kind == "close" else (c["fg"], 0.14)),
        ("deactivated", c["border_strong"], None),
        ("deactivated-inactive", c["border_strong"], None),
    ]
    parts = []
    for i, (state, ink, bg) in enumerate(states):
        ox = i * (w + 10)
        back = ""
        if bg:
            back = '<rect x="0" y="0" width="%d" height="%d" rx="6" fill="%s" fill-opacity="%.2f"/>' % (w, h, bg[0], bg[1])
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
                     ("TitleAlignment", "Left"), ("TitleVerticalAlignment", "Center"),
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
    "lookandfeel": build_lookandfeel,
    "fonts": build_fonts,
    "cursors": build_cursors,
}


def main(argv):
    if "--list" in argv:
        print("\n".join(COMPONENTS))
        return 0
    wanted = [a for a in argv if not a.startswith("-")] or list(COMPONENTS)
    unknown = [w for w in wanted if w not in COMPONENTS]
    if unknown:
        print("build: unknown component(s): %s (see --list)" % ", ".join(unknown), file=sys.stderr)
        return 2
    p = load_palette()
    for w in wanted:
        COMPONENTS[w](p)
        print("build: %-12s ok" % w)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Ion app icons: System Settings and KDE apps' settings pages that rounds 1 and 2 left out.

The colours follow the map in apps_kde_settings_look.py (violet appearance, blue networking and
accounts, cyan input and output devices, amber security, green the system, red attention), so the
sidebar stays one system. Keylines and the one-ion rule as in core.py.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, poly, sector, solid, window

G = "settings"


@app("pref-krunner", ["krunner"], G)
def krunner(d, small):
    """KRunner: the search field it drops from the top of the screen, its lit lens, a result under it"""
    field = rr(24, 26, 80, 40, 20) if small else rr(24, 28, 80, 36, 18)
    solid(d, field, d.key())
    d.halo(44, 46, 22, "green", .6)
    r, w = (10, 7) if small else (8.5, 5)
    d.add('<circle cx="44" cy="45" r="%g" fill="none" stroke="%s" stroke-width="%g"/>' % (r, d.lit("green"), w))
    d.stroke("M%g %gl6 6" % (44 + r * .72, 45 + r * .72), d.lit("green"), w)
    d.path(rr(62, 43, 30 if small else 28, 6 if small else 5, 2.5), d.m["muted_ink"])
    res = rr(24, 72, 80, 28, 10)
    d.sheet(res)
    if small:
        d.path(rr(34, 82, 46, 8, 4), d.m["text_line"])
    else:
        d.path(rr(32, 79, 14, 14, 4), d.m["stone"])
        d.path(rr(52, 80, 40, 5, 2.5), d.m["text_line"])
        d.path(rr(52, 88, 26, 4, 2), d.m["text_line"])


@app("pref-gtk", ["gtkconfig", "kde-gtk-config", "preferences-gtk-config"], G)
def gtk(d, small):
    """the GNOME/GTK application style: a window with a lit header bar, its round close button, a switch"""
    bh = 26 if small else 22
    d.halo(64, 40, 40, "violet", .45)
    x, y, w, h = window(d, 24, 28, 80, 72, d.lit("violet"), bh, 12)
    circle(d, 90, 28 + bh / 2, 6 if small else 5, d.deep("violet", .55))
    if not small:
        d.path(rr(50, 28 + bh / 2 - 2.5, 28, 5, 2.5), d.deep("violet", .55))
    sw = rr(36, 66, 36, 18, 9) if small else rr(36, 64, 32, 16, 8)
    d.path(sw, d.key())
    circle(d, 63 if small else 60, 75 if small else 72, 6.5 if small else 5.5, d.m["paper_top"])
    if not small:
        d.path(rr(76, 68, 16, 8, 4), d.m["text_line"])


@app("pref-navigation", ["preferences-desktop-navigation"], G)
def navigation(d, small):
    """navigation: a compass, its needle lit from the middle to the north-east"""
    face = cpath(64, 64, 40)
    solid(d, face, d.silver())
    d.path(cpath(64, 64, 33 if not small else 32), d.key())
    if not small:
        for a in (0, 90, 180, 270):
            d.path(sector(64, 64, 27, 32, a - 3, a + 3), d.m["stone"])
    d.halo(70, 58, 30, "cyan", .55)
    hw = 11 if small else 9
    d.add('<g transform="rotate(45 64 64)">')
    north = poly([(64, 34 if small else 36), (64 + hw, 64), (64 - hw, 64)], 2)
    solid(d, north, d.lit("cyan"))
    d.path(poly([(64 - hw, 64), (64 + hw, 64), (64, 94 if small else 92)], 2), d.m["stone"])
    d.add("</g>")
    circle(d, 64, 64, 5 if small else 4, d.m["paper_top"])


@app("pref-filter", ["preferences-desktop-filter"], G)
def desktop_filter(d, small):
    """the desktop's filter: files falling into a lit funnel"""
    if small:
        d.path(rr(36, 22, 20, 20, 5), d.silver())
        d.path(rr(68, 22, 20, 20, 5), d.key())
    else:
        d.path(rr(32, 22, 18, 18, 4.5), d.silver())
        d.path(rr(55, 18, 18, 18, 4.5), d.key())
        d.path(rr(78, 22, 18, 18, 4.5), d.silver())
    d.halo(64, 70, 40, "green", .45)
    funnel = poly([(24, 50), (104, 50), (74, 80), (74, 102), (54, 110), (54, 80)], 4)
    solid(d, funnel, d.lit("green"))


@app("pref-bt-battery", ["preferences-system-bluetooth-battery"], G)
def bt_battery(d, small):
    """the battery of a Bluetooth device: the lit rune's pebble, a battery beside it"""
    d.halo(48, 64, 40, "blue", .4)
    peb = rr(24, 28, 48, 72, 24)
    solid(d, peb, d.lit("blue"))
    d.stroke("M36 52l24 22-12 11V43l12 11-24 22", d.m["paper_top"], 7 if small else 5.5)
    d.path(rr(87, 34, 10, 6, 2), d.silver())
    case = rr(80, 38, 24, 62, 6)
    solid(d, case, d.silver())
    d.path(rr(85, 62 if not small else 60, 14, 33 if not small else 35, 3), d.m["key"] if "key" in d.m else d.m["key_top"])


@app("pref-launch-feedback", ["preferences-desktop-launch-feedback"], G)
def launch_feedback(d, small):
    """launch feedback: the pointer, and the lit spinner that waits beside it"""
    pts = [(28, 22), (28, 82), (42, 69), (52, 90), (63, 85), (53, 64), (72, 64)]
    p = poly(pts, 3)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (p, d.m["frame_bottom"], 6 if small else 5))
    solid(d, p, d.silver())
    r0, r1 = (12, 22) if small else (13, 21)
    d.path(sector(82, 82, r0, r1, 0, 359.9), d.m["key_bottom"])
    d.halo(82, 82, 28, "violet", .55)
    solid(d, sector(82, 82, r0, r1, 0, 250), d.lit("violet"))


@app("pref-plugin", ["preferences-plugin"], G)
def plugin(d, small):
    """plugins: a lit puzzle piece, its knobs to the top and to the right"""
    piece = "M37 42H48A10 10 0 1 1 64 42H75A11 11 0 0 1 86 53V64A10 10 0 1 1 86 80V91A11 11 0 0 1 75 102H37A11 11 0 0 1 26 91V53A11 11 0 0 1 37 42z"
    d.halo(60, 66, 44, "green", .42)
    solid(d, piece, d.lit("green"))

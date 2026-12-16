"""Ion app icons: System Settings, input and output devices (cyan) and sound (red).

The colour of each area is listed in apps_kde_settings_look.py. Keylines and the one-ion rule as in
core.py.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, monitor, poly, solid

G = "settings"


@app("pref-display", ["preferences-desktop-display", "preferences-desktop-display-randr"], G)
def display(d, small):
    """displays: two screens, the front one lit"""
    back = rr(52, 24, 52, 36, 6)
    solid(d, back, d.key())
    d.path(rr(55, 27, 46, 30, 3.5), d.screen())
    d.path("M44 %gh16l2 8H42z" % 86, d.metal())
    solid(d, rr(34, 93, 36, 5 if small else 4, 2), d.silver(), top=False)
    body = rr(24, 40, 56, 48, 7)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (body, d.m["frame_bottom"]))
    solid(d, body, d.key())
    d.halo(52, 64, 30, "cyan", .5)
    glass = rr(27, 43, 50, 42, 4)
    solid(d, glass, d.lit("cyan"))


@app("pref-display-color", ["preferences-desktop-display-color"], G)
def display_color(d, small):
    """colour management: a display showing the spectrum"""
    gx, gy, gw, gh = monitor(d, small=small)
    glass = rr(gx, gy, gw, gh, 4.5)
    order = ("red", "amber", "green", "cyan", "blue", "violet")
    d.path(glass, d.lin([(i / 5, d.light(c, .1), 1) for i, c in enumerate(order)], x2=1, y2=0))
    d.path(glass, d.lin([(0, d.m["paper_top"], .0), (1, d.m["screen_bottom"], .55)]))
    d.vol(glass)


@app("pref-keyboard", ["preferences-desktop-keyboard", "preferences-desktop-peripherals"], G)
def keyboard(d, small):
    """the keyboard: keys on a slab, the space bar lit"""
    slab = rr(24, 36, 80, 56, 10)
    solid(d, slab, d.metal())
    if small:
        rows, cols, kh = (44, 60), 4, 11
    else:
        rows, cols, kh = (43, 55, 67), 5, 9
    x0, x1, gap = 31, 97, 3
    kw = (x1 - x0 - gap * (cols - 1)) / cols
    for y in rows:
        for i in range(cols):
            k = rr(x0 + i * (kw + gap), y, kw, kh, 2.5)
            d.path(k, d.key())
    sy = rows[-1] + kh + (4 if small else 3)
    d.halo(64, sy + 4, 26, "cyan", .6)
    solid(d, rr(38, sy, 52, 92 - 7 - sy if small else 9, 3), d.lit("cyan"))


@app("pref-shortcuts", ["preferences-desktop-keyboard-shortcut"], G)
def shortcuts(d, small):
    """shortcuts: two keys pressed together, the second lit"""
    def cap(x, y, s, base, face):
        solid(d, rr(x, y, s, s, 10), base)
        d.path(rr(x + 5, y + 3, s - 10, s - 13, 7), face)
    cap(24, 24, 46, d.key(), d.lin([(0, d.m["key_top"], 1), (1, d.m["key_bottom"], 1)]))
    if not small:
        d.stroke("M40 42v8M36 46h8", d.m["muted_ink"], 3)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (rr(54, 54, 50, 50, 11), d.m["frame_bottom"]))
    d.halo(79, 79, 30, "cyan", .55)
    cap(54, 54, 50, d.deep("cyan", .3), d.lit("cyan"))
    d.stroke("M79 87V67M71 75l8-8 8 8", d.deep("cyan", .62), 6 if small else 5)


@app("pref-mouse", ["preferences-desktop-mouse"], G)
def mouse(d, small):
    """the mouse: its left button lit"""
    body = rr(38, 24, 52, 80, 26)
    solid(d, body, d.silver())
    d.halo(52, 40, 26, "cyan", .6)
    left = "M64 24v34H38V50a26 26 0 0 1 26-26z"
    solid(d, left, d.lit("cyan"))
    d.stroke("M64 25v33M39 58h50", d.m["rib"], 2 if not small else 2.5)
    d.path(rr(60.5, 33, 7, 15, 3.5), d.key())


@app("pref-touchpad", ["preferences-desktop-touchpad"], G)
def touchpad(d, small):
    """the touchpad: a finger and the lit way it slid"""
    pad = rr(24, 28, 80, 72, 12)
    solid(d, pad, d.metal())
    d.path(rr(29, 33, 70, 62, 8), d.key())
    if not small:
        d.stroke("M64 82v13M29 82h70", d.m["rib"], 2)
    lit = d.light("cyan", .1)
    w = 10 if small else 8
    d.stroke("M38 78C46 62 58 52 76 48", d.lin([(0, lit, 0), (1, lit, .75)], x2=1, y2=-.4), w)
    d.halo(78, 48, 24, "cyan", .6)
    solid(d, cpath(78, 48, 11 if small else 10), d.lit("cyan"))


@app("pref-tablet", ["preferences-desktop-tablet"], G)
def tablet(d, small):
    """the drawing tablet: a pen and its lit stroke"""
    slab = rr(24, 40, 80, 60, 10)
    solid(d, slab, d.key())
    d.well(rr(36, 48, 60, 44, 4))
    d.halo(58, 72, 26, "cyan", .55)
    d.stroke("M42 82c8-18 14-20 18-10s10 6 14-6", d.lit("cyan"), 6 if small else 4.5)
    d.add('<g transform="rotate(40 86 46)">')
    pen = "M80 14h12v38l-6 10-6-10z"
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (pen, d.m["frame_bottom"]))
    solid(d, pen, d.silver())
    d.path("M83.5 56L86 62l2.5-6z", d.m["rib"])
    d.add("</g>")


def _phone(d):
    body = rr(38, 24, 52, 80, 11)
    solid(d, body, d.key())
    d.path(rr(42, 28, 44, 72, 7), d.screen())


@app("pref-touchscreen", ["preferences-desktop-touchscreen"], G)
def touchscreen(d, small):
    """the touchscreen: a touch spreading on the glass"""
    _phone(d)
    d.halo(64, 64, 26, "cyan", .6)
    d.add('<circle cx="64" cy="64" r="16" fill="none" stroke="%s" stroke-width="%g" stroke-opacity=".55"/>'
          % (d.light("cyan", .1), 4 if small else 3))
    solid(d, cpath(64, 64, 9 if small else 8), d.lit("cyan"))


@app("pref-gestures", ["preferences-desktop-gestures-touch"], G)
def gestures(d, small):
    """touch gestures: two fingers and the way they swipe"""
    _phone(d)
    d.halo(64, 64, 26, "cyan", .55)
    for y in (56, 72):
        solid(d, cpath(54, y, 6 if small else 5.5), d.lit("cyan"))
    d.stroke("M64 64h14M73 58l6 6-6 6", d.light("cyan", .2), 5 if small else 4)


@app("pref-gaming", ["preferences-desktop-gaming"], G)
def gaming(d, small):
    """game controllers: the pad"""
    body = ("M42 40h44c10 0 15 7 17 18l4 22c1.6 8.6-6.4 13.6-12.4 8.4L84 78H44L33.4 88.4C27.4 93.6 19.4 88.6 21 80l4-22"
            "c2-11 7-18 17-18z")
    d.add('<g transform="translate(64 64) scale(.94) translate(-64 -64)">')
    d.halo(64, 60, 44, "cyan", .38)
    solid(d, body, d.lit("cyan"))
    ink = d.deep("cyan", .62)
    d.path("M41 50h6v8h8v6h-8v8h-6v-8h-8v-6h8z" if not small else "M40 48h8v9h9v8h-9v9h-8v-9h-9v-8h9z", ink)
    for x, y in ((((82, 54), (90, 62), (74, 62), (82, 70))) if not small else ((86, 56), (78, 68))):
        circle(d, x, y, 4 if not small else 5.5, ink)
    d.add("</g>")


@app("pref-printer", ["preferences-devices-printer"], G)
def printer(d, small):
    """printers: paper going in and coming out"""
    d.sheet(rr(40, 24, 48, 28, 3))
    body = rr(24, 44, 80, 40, 9)
    d.halo(64, 58, 40, "cyan", .38)
    solid(d, body, d.lit("cyan"))
    d.path(rr(34, 72, 60, 6, 3), d.deep("cyan", .62))
    out = "M38 75h52v23a6 6 0 0 1-6 6H44a6 6 0 0 1-6-6z"
    d.sheet(out)
    if not small:
        for y, w in ((86, 32), (94, 24)):
            d.path(rr(46, y, w, 4, 2), d.m["text_line"])


@app("pref-thunderbolt", ["preferences-desktop-thunderbolt"], G)
def thunderbolt(d, small):
    """Thunderbolt: a plug with a lit bolt"""
    head = rr(48, 20, 32, 24, 4)
    solid(d, head, d.silver())
    if not small:
        d.path(rr(54, 28, 20, 6, 2), d.m["rib"])
    d.path(rr(58, 92, 12, 16, 4), d.key())
    body = rr(40, 40, 48, 56, 12)
    solid(d, body, d.key())
    d.halo(64, 68, 26, "cyan", .6)
    bolt = poly([(70, 46), (50, 72), (62, 72), (57, 91), (78, 63), (66, 63), (72, 46)], 1.5)
    solid(d, bolt, d.lit("cyan"))


@app("pref-disks", ["preferences-system-disks"], G)
def disks(d, small):
    """disks: an open drive, its platter lit"""
    case = rr(28, 24, 72, 80, 10)
    solid(d, case, d.key())
    d.halo(64, 56, 32, "cyan", .5)
    solid(d, cpath(64, 56, 26), d.lit("cyan"))
    if not small:
        d.add('<circle cx="64" cy="56" r="17" fill="none" stroke="%s" stroke-opacity=".35" stroke-width="1"/>' % d.deep("cyan", .5))
    circle(d, 64, 56, 6, d.silver())
    d.stroke("M90 92L70 62", d.silver(), 6 if small else 5)
    circle(d, 90, 92, 6, d.silver())
    if not small:
        for x in (36, 92):
            circle(d, x, 32, 2.5, d.m["rib"])


# --- sound (red) ---------------------------------------------------------------------------------

@app("pref-sound", ["preferences-desktop-sound", "preferences-desktop-multimedia", "multimedia-volume-control"], G)
def sound(d, small):
    """sound: the speaker and its lit waves"""
    cone = poly([(26, 52), (40, 52), (60, 34), (60, 94), (40, 76), (26, 76)], 4)
    solid(d, cone, d.silver())
    d.halo(76, 64, 34, "red", .5)
    w = 8 if small else 7
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>'
          % ("M72 52a17 17 0 0 1 0 24", d.lit("red"), w))
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>'
          % ("M84 40a34 34 0 0 1 0 48", d.lit("red"), w))

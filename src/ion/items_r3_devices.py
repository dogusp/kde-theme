"""Ion devices: screens, phones, chips, cards, input devices and machines, as full-colour objects.

Drawn like items_places.py's drives: no app frame, the object itself fills the 128 canvas on its long
side, in the frame's materials (graphite bodies, silver and metal parts, dark glass and wells) with the
same light from the top left, and exactly one lit part in one ion, often the device's light or its
screen. Main edges on multiples of 4 (whole pixels at 16, 32 and 64 px); at 32 px and below the small
cut drops the fine parts and thickens what stays.
"""

from core import BLACK, WHITE, item, mix, rr
from apps_kde_parts import circle, cpath, poly, solid

D = "devices"


def _gold(d):
    """contacts: the amber's light and shade, a material here, not the lit part"""
    return d.two(d.light("amber", .3), d.deep("amber", .3))


def _glass(d, box, ion, small, glow=True):
    """a lit screen: the ion's light running from the top left, a soft sheen across the upper half"""
    d.path(box, d.lin([(0, d.light(ion, .12), 1), (1, d.deep(ion, .38), 1)], x2=.6, y2=1))
    if not small and glow:
        d.path(box, d.lin([(0, WHITE, .16), (.45, WHITE, 0), (1, WHITE, 0)], x2=1, y2=.4))


# --- screens -------------------------------------------------------------------------------------

@item("dev-tv", ["tv", "video-television"], D)
def tv(d, small):
    """a television: a wide graphite display on a low silver foot, its picture lit"""
    d.path("M52 100h24l4 12H48z", d.metal())
    foot = rr(28, 108, 72, 8, 4)
    solid(d, foot, d.silver(), top=False)
    body = rr(0, 12, 128, 92, 10)
    solid(d, body, d.key())
    glass = rr(5, 17, 118, 82, 6) if small else rr(4, 16, 120, 84, 6)
    d.halo(48, 44, 52, "blue", .3)
    _glass(d, glass, "blue", small)
    hills = ("M4 74l26-16 20 12 28-22 46 32v14a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6z" if not small else
             "M5 76l28-18 20 12 28-20 42 30v13a6 6 0 0 1-6 6H11a6 6 0 0 1-6-6z")
    d.path(hills, d.deep("blue", .62), ' fill-opacity=".75"')
    d.vol(glass, top=False)


def _slab(d, x, y, w, h, r, bezel, small, ion="blue"):
    """a phone or a tablet: a graphite slab, its glass lit edge to edge but for the bezel"""
    body = rr(x, y, w, h, r)
    solid(d, body, d.key())
    glass = rr(x + bezel, y + bezel, w - 2 * bezel, h - 2 * bezel, r - bezel)
    d.halo(x + w * .4, y + h * .3, max(w, h) * .45, ion, .3)
    _glass(d, glass, ion, small)
    d.vol(glass, top=False)
    return glass


@item("dev-tablet", ["tablet"], D)
def tablet(d, small):
    """a tablet lying landscape: the slab, its lit glass, the camera in the bezel"""
    gx, gy = (7, 23) if small else (6, 22)
    _slab(d, 0, 16, 128, 96, 14, 7 if small else 6, small)
    tile = d.light("blue", .55)
    if small:
        for x in (22, 56, 90):
            d.path(rr(x - 6, 36, 28, 22, 6), tile, ' fill-opacity=".55"')
            d.path(rr(x - 6, 70, 28, 22, 6), tile, ' fill-opacity=".55"')
    else:
        for i, x in enumerate((20, 46, 72, 98)):
            for y in (32, 58):
                d.path(rr(x - 6, y, 20, 18, 5), tile, ' fill-opacity=".5"')
        d.path(rr(18, 90, 92, 12, 6), tile, ' fill-opacity=".3"')
        circle(d, 3.5, 64, 1.6, d.m["ink"])


@item("dev-phone", ["phone-apple-iphone", "multimedia-player-apple-ipod-touch"], D)
def phone(d, small):
    """a phone standing up: the slab, its lit glass and the camera's island"""
    _slab(d, 28, 0, 72, 128, 16, 6 if small else 5, small)
    if not small:
        tile = d.light("blue", .55)
        for x in (42, 58, 74):
            for y in (30, 48, 66):
                d.path(rr(x - 2, y, 14, 13, 4), tile, ' fill-opacity=".5"')
        d.path(rr(40, 104, 48, 10, 5), tile, ' fill-opacity=".3"')
    d.path(rr(52, 10, 24, 8, 4) if small else rr(54, 10, 20, 7, 3.5), d.m["ink"])


# --- capture -------------------------------------------------------------------------------------

@item("dev-camera-video", ["camera-video"], D)
def camera_video(d, small):
    """a video camera from the side: the graphite body, the silver lens hood ahead of it, the record light"""
    hood = poly([(92, 44), (128, 28), (128, 100), (92, 84)], 4)
    solid(d, hood, d.metal())
    if not small:
        d.path(poly([(118, 34), (124, 32), (124, 96), (118, 94)], 2), d.m["ink"], ' fill-opacity=".6"')
    body = rr(0, 28, 96, 72, 14)
    solid(d, body, d.key())
    panel = rr(10, 44, 56, 40, 6)
    d.path(panel, d.m["key_top"])
    d.vol(panel)
    if not small:
        for y in (56, 64, 72):
            d.path(rr(18, y, 40, 3, 1.5), d.m["key_bottom"])
    d.halo(80, 44, 18, "red", .6)
    circle(d, 80, 44, 8 if small else 6.5, d.lit("red"))


# --- chips and cards -----------------------------------------------------------------------------

@item("dev-cpu", ["cpu"], D)
def cpu(d, small):
    """a processor: a graphite package ringed by silver pins, its lit die in the middle"""
    n = 4 if small else 6
    pin_w = 10 if small else 7
    span = 80
    step = span / n
    pins = []
    for i in range(n):
        c = 24 + step * (i + .5)
        pins += [rr(c - pin_w / 2, 0, pin_w, 20, pin_w / 2), rr(c - pin_w / 2, 108, pin_w, 20, pin_w / 2),
                 rr(0, c - pin_w / 2, 20, pin_w, pin_w / 2), rr(108, c - pin_w / 2, 20, pin_w, pin_w / 2)]
    for p in pins:
        d.path(p, d.silver())
    pkg = rr(12, 12, 104, 104, 12)
    solid(d, pkg, d.key())
    d.halo(64, 64, 44, "blue", .4)
    die = rr(36, 36, 56, 56, 8)
    solid(d, die, d.lit("blue"))
    if not small:
        circle(d, 26, 26, 3, d.m["muted_ink"])


@item("dev-memory", ["memory"], D)
def memory(d, small):
    """a memory module: a graphite board, its black chips in a row, gold contacts along the foot"""
    board = ("M8 28h112a8 8 0 0 1 8 8v56a4 4 0 0 1-4 4H70v-6h-8v6H4a4 4 0 0 1-4-4V36a8 8 0 0 1 8-8z")
    solid(d, board, d.key())
    xs = (8, 48, 88) if small else (8, 38, 68, 98)
    w = 32 if small else 22
    for x in xs:
        d.path(rr(x, 38, w, 32 if small else 30, 3), d.m["ink"])
        if not small:
            d.path(rr(x + 3, 41, w - 6, 3, 1.5), d.m["well_line"])
    gold = _gold(d)
    if small:
        d.path(rr(6, 80, 52, 10, 2), gold)
        d.path(rr(74, 80, 48, 10, 2), gold)
    else:
        for x in list(range(8, 60, 6)) + list(range(74, 122, 6)):
            d.path(rr(x, 80, 3.5, 12, 1.2), gold)


@item("dev-sim", ["auth-sim"], D)
def sim(d, small):
    """a SIM card: a white card with its cut corner, the gold chip set in it"""
    card = "M24 0h52l36 36v84a8 8 0 0 1-8 8H24a8 8 0 0 1-8-8V8a8 8 0 0 1 8-8z"
    d.sheet(card)
    d.vol(card, top=False)
    chip = rr(36, 48, 56, 56, 10)
    d.halo(64, 76, 34, "amber", .35)
    d.path(chip, d.lit("amber"))
    d.vol(chip)
    ink = d.deep("amber", .45)
    w = 4 if small else 3
    d.stroke("M36 76h56M64 48v20M64 84v20" if small else "M36 66h20M72 66h20M36 86h20M72 86h20M64 48v56", ink, w)
    if not small:
        d.path(rr(52, 66, 24, 20, 4), ink)


@item("dev-floppy", ["media-floppy"], D)
def floppy(d, small):
    """a floppy disk: the graphite square with its cut corner, the silver shutter, the paper label"""
    body = "M8 0h104l16 16v104a8 8 0 0 1-8 8H8a8 8 0 0 1-8-8V8a8 8 0 0 1 8-8z"
    solid(d, body, d.key())
    shutter = rr(28, 0, 64, 40, 4)
    d.path(shutter, d.silver())
    d.vol(shutter, top=False)
    d.path(rr(68, 8, 14, 24, 2) if not small else rr(66, 8, 16, 24, 2), d.m["ink"])
    label = rr(16, 60, 96, 60, 6)
    d.sheet(label)
    strip = "M22 60h84a6 6 0 0 1 6 6v8H16v-8a6 6 0 0 1 6-6z"
    d.path(strip, d.lit("blue"))
    if not small:
        for y, w in ((86, 60), (98, 44)):
            d.path(rr(26, y, w, 5, 2.5), d.m["text_line"])


# --- input ---------------------------------------------------------------------------------------

@item("dev-gamepad", ["input-gamepad", "input-gaming"], D)
def gamepad(d, small):
    """a game controller: the silver pad, a graphite cross, the face buttons with the first one lit"""
    body = ("M36 24h56c16 0 24 11 28 28l7 30c2.8 13-9 21-19 13L94 82H34L20 95c-10 8-21.8 0-19-13l7-30c4-17 12-28 28-28z")
    solid(d, body, d.silver())
    k = d.key()
    if small:
        d.path("M28 44h12v12h12v12H40v12H28V68H16V56h12z", k)
    else:
        d.path("M29 42h10v13h13v10H39v13H29V65H16V55h13z", k)
    pts = ((94, 46), (106, 58), (82, 58), (94, 70)) if not small else ((98, 50), (86, 66))
    r = 6 if not small else 8
    for i, (x, y) in enumerate(pts):
        if i == 0:
            d.halo(x, y, r * 2.6, "green", .55)
            circle(d, x, y, r, d.lit("green"))
        else:
            circle(d, x, y, r, k)


@item("dev-remote", ["input-tvremote"], D)
def remote(d, small):
    """a remote control standing up: the graphite stick, the lit power key, the silver ring of arrows"""
    body = rr(36, 0, 56, 128, 22)
    solid(d, body, d.key())
    d.halo(64, 20, 16, "red", .6)
    circle(d, 64, 20, 8 if small else 7, d.lit("red"))
    ring = cpath(64, 56, 19) + cpath(64, 56, 8)
    d.path(ring, d.silver(), ' fill-rule="evenodd"')
    if not small:
        for y in (88, 102):
            for x in (51, 64, 77):
                circle(d, x, y, 4, d.m["key_top"])
        d.path(rr(56, 114, 16, 4, 2), d.m["key_top"])
    else:
        d.path(rr(48, 88, 32, 10, 5), d.m["key_top"])
        d.path(rr(48, 104, 32, 10, 5), d.m["key_top"])


@item("dev-drawing-tablet", ["input-tablet"], D)
def drawing_tablet(d, small):
    """a drawing tablet: a graphite slab, its dark drawing area, the stroke the pen left lit"""
    slab = rr(0, 28, 128, 84, 12)
    solid(d, slab, d.key())
    area = rr(16, 40, 96, 60, 5)
    d.well(area)
    d.halo(56, 76, 30, "cyan", .45)
    d.stroke("M28 86c10-24 18-28 24-14s14 8 20-8" if not small else "M28 84c10-22 18-26 24-12s14 8 20-8",
             d.lit("cyan"), 8 if small else 5)
    d.add('<g transform="rotate(40 104 32)">')
    pen = "M98 0h12v40l-6 11-6-11z" if not small else "M97 0h14v40l-7 12-7-12z"
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (pen, d.m["frame_bottom"]))
    solid(d, pen, d.silver())
    d.add("</g>")


# --- machines ------------------------------------------------------------------------------------

@item("dev-ups", ["battery-ups"], D)
def ups(d, small):
    """an uninterruptible power supply: a graphite tower, its display showing the lit charge"""
    body = rr(24, 0, 80, 128, 12)
    solid(d, body, d.key())
    d.well(rr(34, 12, 60, 40, 6))
    d.halo(64, 32, 26, "green", .5)
    bolt = poly([(68, 18), (52, 35), (62, 35), (58, 47), (76, 29), (66, 29), (70, 18)], 1.5)
    d.path(bolt, d.lit("green"))
    if small:
        for y in (68, 84, 100):
            d.path(rr(36, y, 56, 8, 4), d.m["ink"])
    else:
        for y in range(66, 112, 10):
            d.path(rr(36, y, 56, 5, 2.5), d.m["ink"])
        circle(d, 88, 118, 3, d.m["muted_ink"])


@item("dev-scanner", ["scanner"], D)
def scanner(d, small):
    """a flatbed scanner: the silver lid over a graphite base, its light lit along the glass"""
    base = rr(0, 52, 128, 52, 12)
    solid(d, base, d.key())
    lid = rr(0, 28, 128, 28, 10)
    solid(d, lid, d.silver())
    d.path(rr(0, 50, 128, 6, 0), d.m["ink"], ' fill-opacity=".55"')
    d.halo(60, 72, 40, "cyan", .38)
    band = rr(12, 64, 104, 12 if small else 9, 4.5)
    d.path(band, d.lit("cyan"))
    if not small:
        circle(d, 112, 92, 4, d.m["key_top"])
        d.path(rr(14, 88, 26, 5, 2.5), d.m["muted_ink"])


@item("dev-printer", ["cups", "cupsprinter", "printer-laser"], D)
def printer(d, small):
    """a printer: paper going in at the back, a silver body, the page out at the front, the ready light"""
    d.sheet(rr(24, 0, 80, 40, 4))
    body = rr(0, 28, 128, 64, 12)
    solid(d, body, d.metal())
    d.well(rr(14, 74, 100, 10 if small else 8, 4))
    page = "M20 80h88v40a8 8 0 0 1-8 8H28a8 8 0 0 1-8-8z"
    d.sheet(page)
    if not small:
        for y, w in ((96, 56), (108, 40)):
            d.path(rr(32, y, w, 5, 2.5), d.m["text_line"])
    d.halo(104, 48, 16, "cyan", .6)
    d.path(rr(96, 44, 16, 8, 4) if not small else rr(92, 42, 22, 12, 6), d.lit("cyan"))


@item("dev-uav", ["uav", "uav-quadcopter"], D)
def uav(d, small):
    """a quadcopter from above: four rotors on silver arms, the graphite body with its lit eye"""
    w = 14 if small else 10
    d.stroke("M30 30L98 98M98 30L30 98", d.metal(), w)
    for x, y in ((26, 26), (102, 26), (26, 102), (102, 102)):
        rotor = cpath(x, y, 26 if not small else 24)
        d.path(rotor, d.m["key_top"], ' fill-opacity=".5"' if not small else "")
        if not small:
            d.add('<circle cx="%g" cy="%g" r="25.5" fill="none" stroke="%s" stroke-opacity=".7" stroke-width="1"/>' % (x, y, d.m["stone"]))
        circle(d, x, y, 8 if small else 6, d.silver())
    body = rr(44, 40, 40, 48, 14)
    solid(d, body, d.key())
    d.halo(64, 56, 16, "blue", .65)
    circle(d, 64, 56, 7 if small else 6, d.lit("blue"))


@item("dev-radio", ["audio-radio", "radio"], D)
def radio(d, small):
    """a radio: the silver aerial, a graphite cabinet, its speaker's grille and the lit tuning dial"""
    d.stroke("M84 32L112 2", d.silver(), 6 if small else 4)
    body = rr(0, 28, 128, 84, 14)
    solid(d, body, d.key())
    grille = cpath(40, 70, 28)
    d.path(grille, d.m["ink"])
    if not small:
        for r in (8, 15, 22):
            d.add('<circle cx="40" cy="70" r="%g" fill="none" stroke="%s" stroke-width="2.5"/>' % (r, d.m["well_line"]))
    else:
        circle(d, 40, 70, 10, d.m["key_bottom"])
    dial = rr(78, 44, 38, 28, 6)
    d.halo(97, 58, 26, "amber", .5)
    d.path(dial, d.lit("amber"))
    d.stroke("M96 48v20", d.deep("amber", .6), 4 if small else 3)
    circle(d, 88 if not small else 86, 92, 8 if not small else 9, d.silver())
    if not small:
        circle(d, 108, 92, 8, d.silver())


# --- keys ----------------------------------------------------------------------------------------

def _keycap(d, x=0, w=128, y=8, h=112):
    """a key: its graphite skirt and the slightly lighter dished top"""
    cap = rr(x, y, w, h, 20)
    solid(d, cap, d.key())
    top = rr(x + 10, y + 6, w - 20, h - 24, 14)
    d.path(top, d.lin([(0, d.m["key_top"], 1), (1, mix(d.m["key_top"], WHITE, .08), 1)]))
    d.path(top, d.lin([(0, WHITE, .12), (.5, WHITE, 0), (1, BLACK, .08)]))
    return x + w / 2, y + 6 + (h - 24) / 2


def _caps_arrow(cx, cy, s=1.0):
    return poly([(cx, cy - 30 * s), (cx + 28 * s, cy), (cx + 13 * s, cy), (cx + 13 * s, cy + 22 * s),
                 (cx - 13 * s, cy + 22 * s), (cx - 13 * s, cy), (cx - 28 * s, cy)], 4)


@item("dev-key-caps-enabled", ["keyboard-caps-enabled"], D)
def caps_enabled(d, small):
    """Caps Lock on: the key, its arrow lit"""
    cx, cy = _keycap(d)
    d.halo(cx, cy - 4, 34, "blue", .5)
    a = _caps_arrow(cx, cy - 6)
    d.path(a, d.lit("blue"))
    d.vol(a)


@item("dev-key-caps-locked", ["keyboard-caps-locked"], D)
def caps_locked(d, small):
    """Caps Lock held: the lit arrow with the bar under it"""
    cx, cy = _keycap(d)
    d.halo(cx, cy, 34, "blue", .5)
    a = _caps_arrow(cx, cy - 12, .86)
    d.path(a, d.lit("blue"))
    d.vol(a)
    bar = rr(cx - 24, cy + 18, 48, 10 if small else 8, 4)
    d.path(bar, d.lit("blue"))


@item("dev-key-caps-disabled", ["keyboard-caps-disabled"], D)
def caps_disabled(d, small):
    """Caps Lock off: the arrow, unlit"""
    cx, cy = _keycap(d)
    a = _caps_arrow(cx, cy - 6)
    d.path(a, d.m["muted_ink"] if not d.porc else d.m["stone"])


@item("dev-key-enter", ["keyboard-enter"], D)
def key_enter(d, small):
    """the Enter key: its return arrow, lit"""
    cx, cy = _keycap(d)
    d.halo(cx, cy, 34, "blue", .45)
    d.stroke("M%g %gv14a8 8 0 0 1-8 8H%g" % (cx + 24, cy - 26, cx - 22), d.lit("blue"), 12 if small else 10)
    d.stroke("M%g %gl-14 14 14 14" % (cx - 12, cy - 18), d.lit("blue"), 12 if small else 10)


@item("dev-key-space", ["keyboard-spacebar"], D)
def key_space(d, small):
    """the space bar: a long key, its mark lit"""
    cx, cy = _keycap(d, 0, 128, 32, 64)
    d.halo(cx, cy, 30, "blue", .45)
    d.stroke("M%g %gv10h56v-10" % (cx - 28, cy - 8), d.lit("blue"), 10 if small else 8)

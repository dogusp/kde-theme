"""Ion app icons, round 3: KDE's developer tools and system helpers.

Code, text and translation light in violet (apps_kde_office.py), profilers and version control in
green (the terminal's colour), screen and input helpers in cyan (hardware), keys and safes in amber
(security), the window manager in blue (Plasma). Keylines and the one-ion rule as in core.py.
"""

import math

from core import app, rr
from apps_kde_parts import arrow, bubble, circle, cpath, eo, gear, lens, lines, poly, ring, sector, solid, window


# --- developer tools

@app("kdiff3", ["org.kde.kdiff3", "kdiff3"])
def kdiff3(d, small):
    """KDiff3: three versions side by side, merged into the lit one below"""
    xs = (24, 66) if small else (24, 52, 80)
    w = 38 if small else 24
    for x in xs:
        p = rr(x, 24, w, 40, 5)
        d.sheet(p)
        d.vol(p, top=False)
        if not small:
            lines(d, x + 5, (32, 40, 48), (14, 10, 12), 4)
    d.halo(64, 86, 30, "green", .5)
    out = rr(32, 72, 64, 32, 6)
    solid(d, out, d.lit("green"))
    ink = d.deep("green", .6)
    lines(d, 40, (80, 90) if not small else (82,), (40, 28) if not small else (48,), 5 if not small else 7, ink)


@app("kcachegrind", ["org.kde.kcachegrind", "kcachegrind"])
def kcachegrind(d, small):
    """KCachegrind: the call graph, the costly call lit"""
    w = 7 if small else 5
    d.stroke("M64 38V52M64 52L40 72M64 52L88 72" + ("" if small else "M40 72v14"), d.silver(), w)
    for x, y, bw in ((64, 30, 36), (40, 78, 28)) + (() if small else ((40, 94, 24),)):
        solid(d, rr(x - bw / 2, y - 8, bw, 16, 5), d.key())
    d.halo(88, 78, 24, "green", .55)
    solid(d, rr(72, 68, 32, 20 if small else 18, 6), d.lit("green"))


@app("hotspot", ["hotspot"])
def hotspot(d, small):
    """Hotspot: a flame graph, warming from the root up to the hottest frame, lit"""
    h = 16 if not small else 20
    rows = ((88, ((24, 80),)), (70, ((24, 50), (78, 26))), (52, ((24, 28), (56, 18), (78, 18)))) if not small else \
        ((84, ((24, 80),)), (62, ((24, 44), (72, 32))))
    for i, (y, bars) in enumerate(rows):
        for x, w in bars:
            solid(d, rr(x, y, w, h - 3, 4), d.deep("red", (.62, .45, .28)[i]))
    top = (24, 34, 40) if not small else (24, 40, 44)
    d.halo(top[0] + top[2] / 2, top[1] + 6, 26, "red", .55)
    solid(d, rr(top[0], top[1], top[2], h - 3, 4), d.lit("red"))


@app("massif-visualizer", ["org.kde.massif-visualizer", "massif-visualizer"])
def massif(d, small):
    """Massif Visualizer: the heap over time, stacked, its peak lit"""
    base = "M24 100V84l16-8 14 6 14-14 16 6 20-10v36z"
    mid = "M24 84l16-14 14 4 14-20 16 8 20-14v16l-20 10-16-6-14 14-14-6-16 8z"
    top = "M24 76l16-18 14 6 14-30 16 14 20-18v18l-20 14-16-8-14 20-14-4-16 14z" if not small else \
          "M24 72l16-16 14 6 14-28 16 12 20-16v26l-20 14-16-8-14 20-14-4-16 14z"
    solid(d, base, d.key(), top=False)
    if not small:
        solid(d, mid, d.metal(), top=False)
    d.halo(68, 40, 28, "green", .5)
    solid(d, top, d.lit("green"))


@app("okteta", ["org.kde.okteta", "okteta"])
def okteta(d, small):
    """Okteta: the bytes of a chip laid open on a page, the cursor's byte lit"""
    body = rr(26, 30, 64, 64, 8)
    n = 3 if small else 4
    for k in range(n):
        o = 40 + k * (44 / (n - 1)) - 3.5
        d.path(rr(o, 22, 7, 10, 2) + rr(o, 92, 7, 10, 2) + rr(18, o, 10, 7, 2), d.silver())
    solid(d, body, d.key())
    page = rr(52, 44, 52, 60, 6)
    d.sheet(page)
    d.vol(page, top=False)
    rows = (56, 72, 88) if small else (54, 64, 74, 84, 94)
    h = 9 if small else 6
    for j, y in enumerate(rows):
        for i, x in enumerate((60, 80)):
            if (i, j) == (1, 1):
                continue
            d.path(rr(x, y - h / 2, 16, h, h / 2), d.m["stone"])
    d.halo(88, rows[1], 18, "violet", .6)
    solid(d, rr(78, rows[1] - h / 2 - 2, 20, h + 4, h / 2 + 2), d.lit("violet"))


@app("umbrello", ["org.kde.umbrello", "umbrello"])
def umbrello(d, small):
    """Umbrello: two classes and the line between them, one class lit"""
    def cls(x, y, w, h, head, body):
        p = rr(x, y, w, h, 6)
        d.path(p, body)
        d.path("M%g %gh%ga6 6 0 0 1 6 6v8H%gv-8a6 6 0 0 1 6-6z" % (x + 6, y, w - 12, x), head)
        d.vol(p, top=False)
    d.stroke("M48 62V82h26", d.silver(), 6 if small else 4.5)
    d.path(poly([(74, 76), (84, 82), (74, 88)], 1.5), d.silver())
    cls(24, 24, 48, 40, d.key(), d.paper())
    if not small:
        lines(d, 30, (44, 53), (30, 22), 4)
    d.halo(90, 82, 24, "violet", .5)
    cls(76, 64, 28, 36, d.lit("violet"), d.paper())


@app("lokalize", ["org.kde.lokalize", "lokalize"])
def lokalize(d, small):
    """Lokalize: a Latin A and its translation, a CJK character, on two cards; the target lit"""
    w = 5 if small else 4
    src = rr(22, 22, 54, 54, 9)
    d.sheet(src)
    d.vol(src, top=False)
    d.add('<path d="M36 64L49 33L62 64M41 53h16" fill="none" stroke="%s" stroke-width="%g" '
          'stroke-linecap="round" stroke-linejoin="round"/>' % (d.m["ink"], w))
    tgt = rr(52, 52, 54, 54, 9)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="4"/>' % (tgt, d.m["frame_bottom"]))
    d.halo(79, 79, 34, "violet", .5)
    solid(d, tgt, d.lit("violet"))
    d.add('<path d="M79 62v5M65 70h28M71 73c3 11 10 18 21 21M87 73c-3 11-10 18-21 21" fill="none" stroke="%s" '
          'stroke-width="%g" stroke-linecap="round"/>' % (d.m["paper_top"], w))


@app("kirigami-gallery", ["kirigami-gallery"])
def kirigami_gallery(d, small):
    """Kirigami Gallery: the toolkit's controls laid out, the switch on"""
    phone = rr(32, 20, 64, 88, 12)
    solid(d, phone, d.key())
    d.path(rr(38, 28, 52, 72, 6), d.paper())
    if not small:
        d.path(rr(44, 36, 40, 8, 4), d.m["stone"])
        d.path(rr(44, 80, 40, 12, 6), d.m["stone"])
        circle(d, 50, 86, 4, d.silver())
    d.halo(64, 60, 22, "violet", .6)
    sw = rr(48, 52, 32, 16, 8) if not small else rr(44, 50, 40, 20, 10)
    solid(d, sw, d.lit("violet"))
    circle(d, 72 if not small else 74, 60, 6 if not small else 7.5, d.m["paper_top"])


@app("iconexplorer", ["org.kde.iconexplorer", "cuttlefish"])
def iconexplorer(d, small):
    """Icon Explorer: the grid of icons, one looked at through the lens"""
    s, g = (18, 8) if not small else (26, 8)
    n = 3 if not small else 2
    for i in range(n):
        for j in range(n):
            if (i, j) == (0, 0):
                continue
            solid(d, rr(24 + i * (s + g), 24 + j * (s + g), s, s, 5), d.key())
    lens(d, 52, 52, 24 if not small else 26, small, glass=True, ion="violet")
    d.path(rr(44, 44, 16, 16, 4), d.lit("violet"))


@app("kdesvn", ["kdesvn"])
def kdesvn(d, small):
    """KDESvn: a repository's history, a branch leaving the trunk and coming back"""
    w = 8 if small else 6
    d.stroke("M44 24V104", d.silver(), w)
    d.stroke("M44 44c0 12 36 8 36 22v6c0 12-36 10-36 22", d.silver(), w)
    r = 9 if small else 8
    for y in ((36, 64, 92) if small else (32, 52, 74, 96)):
        circle(d, 44, y, r, d.m["key_top"])
        circle(d, 44, y, r - 3, d.m["paper_top"])
    d.halo(80, 68, 24, "green", .6)
    solid(d, cpath(80, 68, r + 4), d.lit("green"))


@app("kapptemplate", ["kapptemplate"])
def kapptemplate(d, small):
    """KAppTemplate: the build's gear round a lit start button, a new app set going"""
    eo(d, gear(64, 64, 44, 36, 10 if small else 12, r=2), d.silver())
    d.halo(64, 64, 30, "green", .6)
    solid(d, cpath(64, 64, 27), d.lit("green"))
    d.path(poly([(56, 49), (79, 64), (56, 79)], 3), d.paper())


# --- system helpers

@app("kgpg", ["kgpg"])
def kgpg(d, small):
    """KGpg: the padlock and its key"""
    d.stroke("M40 56V44a16 16 0 0 1 32 0v12", d.silver(), 9 if small else 7.5)
    body = rr(28, 54, 56, 46, 9)
    solid(d, body, d.key())
    circle(d, 56, 74, 5.5 if small else 5, d.m["ink"])
    d.path(rr(53.5, 76, 5, 12, 2), d.m["ink"])
    d.halo(88, 70, 26, "amber", .55)
    d.add('<g transform="rotate(-45 88 70)">')
    eo(d, ring(88, 54, 5, 12), d.lit("amber"))
    solid(d, "M84.5 65h7v28l-3.5 4-3.5-4z", d.lit("amber"))
    d.path(rr(91, 76, 7, 4, 1.5), d.lit("amber"))
    if not small:
        d.path(rr(91, 84, 5, 4, 1.5), d.lit("amber"))
    d.add("</g>")


@app("kmag", ["kmag"])
def kmag(d, small):
    """KMag: the screen's pixels, enlarged under the lens"""
    n, s = (4, 10) if not small else (3, 14)
    for i in range(n):
        for j in range(n):
            if (i + j) % 2:
                d.path(rr(26 + i * (s + 2), 26 + j * (s + 2), s, s, 2), d.m["stone"])
    lens(d, 60, 60, 28, small, glass=True, ion="cyan")
    c = 9 if not small else 11
    for i in range(2):
        for j in range(2):
            d.path(rr(60 - c - 1 + i * (c + 2), 60 - c - 1 + j * (c + 2), c, c, 2),
                   d.light("cyan", .15) if (i + j) % 2 == 0 else d.m["muted_ink"])


@app("kmousetool", ["kmousetool"])
def kmousetool(d, small):
    """KMouseTool: the mouse that clicks for you once it rests, the waiting ring lit"""
    d.halo(64, 64, 44, "cyan", .3)
    eo(d, ring(64, 64, 31, 40) if small else ring(64, 64, 33, 40), d.key())
    solid(d, sector(64, 64, 31 if small else 33, 40, 0, 250), d.lit("cyan"), top=False)
    mouse = "M64 40c10 0 16 7 16 16v16c0 9-6 16-16 16s-16-7-16-16V56c0-9 6-16 16-16z"
    solid(d, mouse, d.silver())
    d.stroke("M64 44v12", d.m["rib"], 3.5 if small else 3)


@app("kfontview", ["kfontview"])
def kfontview(d, small):
    """KFontView: a font's letter on a specimen page, under the lens"""
    page = rr(24, 24, 64, 80, 8)
    d.sheet(page)
    d.vol(page, top=False)
    d.path("M40 80l12-36h8l12 36h-8l-3-9H51l-3 9zM53 64h10l-5-15z", d.m["key_bottom"], ' fill-rule="evenodd"')
    if not small:
        lines(d, 32, (90,), (40,), 4)
    lens(d, 82, 80, 16, small, glass=False, ion="violet")


@app("kup", ["kup"])
def kup(d, small):
    """Kup: the drive backed up, the circling arrow over it lit"""
    drive = rr(24, 70, 80, 30, 8)
    solid(d, drive, d.metal())
    circle(d, 90, 85, 3.5 if small else 3, d.light("green", .2))
    if not small:
        for x in (34, 42, 50):
            d.path(rr(x, 81, 4, 8, 2), d.m["rib"])
    d.halo(64, 44, 28, "green", .5)
    w = 9 if small else 7.5
    d.stroke("M84 44a20 20 0 1 1-6-14", d.lit("green"), w)
    d.path(poly([(72, 22), (90, 24), (84, 40)], 2.5), d.lit("green"))


@app("krename", ["org.kde.krename", "krename"])
def krename(d, small):
    """KRename: many files at once, a new name being written across them"""
    for k, (x, y) in enumerate(((44, 24), (36, 32), (28, 40))):
        p = rr(x, y, 52, 60, 7)
        d.sheet(p) if k == 2 else solid(d, p, d.key() if k == 0 else d.metal(), top=False)
    d.halo(64, 80, 28, "violet", .5)
    solid(d, rr(24, 70, 80, 20, 7), d.lit("violet"))
    d.path(rr(32, 77, 32 if not small else 36, 6, 3), d.deep("violet", .6))
    d.path(rr(70, 73, 4, 14, 1.5), d.m["paper_top"])


@app("kteatime", ["org.kde.kteatime", "kteatime"])
def kteatime(d, small):
    """KTeaTime: a cup of tea brewing"""
    if not small:
        d.stroke("M52 26c-4 5 4 7 0 12M66 24c-4 5 4 7 0 12", d.silver(), 3.5, ' stroke-opacity=".6"')
    d.stroke("M90 58h2a11 11 0 0 1 0 22h-4", d.silver(), 8 if small else 6.5)
    d.path(rr(26, 96, 76, 8, 4), d.silver())
    cup = "M28 46h64v30a20 20 0 0 1-20 20H48a20 20 0 0 1-20-20z"
    d.sheet(cup)
    d.vol(cup, top=False)
    d.halo(60, 56, 26, "amber", .55)
    d.add('<ellipse cx="60" cy="50" rx="28" ry="%g" fill="%s"/>' % (6 if not small else 7, d.lit("amber")))
    d.stroke("M74 48l10-20", d.m["stone"], 3 if not small else 4)
    d.path(rr(80, 22, 14, 10, 3), d.lit("amber"))


@app("ktimer", ["ktimer"])
def ktimer(d, small):
    """KTimer: the hourglass, its sand running"""
    for y in (24, 96):
        solid(d, rr(32, y, 64, 8, 4), d.silver())
    glass = "M40 32h48c0 16-14 22-18 32 4 10 18 16 18 32H40c0-16 14-22 18-32-4-10-18-16-18-32z"
    d.path(glass, d.screen(), ' fill-opacity=".55"')
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (glass, d.m["screen_line"]))
    d.halo(64, 80, 26, "amber", .55)
    solid(d, "M46 44h36c-3 6-9 10-14 14h-8c-5-4-11-8-14-14z", d.lit("amber"), top=False)
    solid(d, "M64 74c8 4 18 10 20 22H44c2-12 12-18 20-22z", d.lit("amber"))
    d.stroke("M64 60v14", d.lit("amber"), 3)


@app("kwin", ["kwin"])
def kwin(d, small):
    """KWin: windows managed, the active one in front lit"""
    window(d, 24, 24, 60, 48, d.metal(), bar_h=12)
    d.halo(76, 72, 32, "blue", .45)
    x, y, w, h = window(d, 44, 48, 60, 52, d.lit("blue"), bar_h=14 if small else 12)
    if not small:
        lines(d, 52, (70, 80), (36, 26), 4.5)


@app("plasmavault", ["plasmavault"])
def plasmavault(d, small):
    """Plasma Vault: the safe, its dial lit"""
    door = rr(24, 28, 80, 72, 10)
    solid(d, door, d.key())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-opacity=".5" stroke-width="2"/>' % (rr(30, 34, 68, 60, 6), d.m["frame_bottom"]))
    for y in (44, 84):
        d.path(rr(96, y - 6, 6, 12, 2), d.silver())
    d.halo(60, 64, 26, "amber", .55)
    eo(d, ring(60, 64, 9, 20 if small else 18), d.lit("amber"))
    d.stroke("M60 46v-4" if not small else "M60 44v-2", d.deep("amber", .3), 3.5)
    circle(d, 60, 64, 5, d.silver())


@app("plasma-browser-integration", ["plasma-browser-integration"])
def browser_integration(d, small):
    """Plasma Browser Integration: the browser and the desktop joined, a puzzle piece in the page"""
    x, y, w, h = window(d, 24, 28, 80, 72, d.key(), bar_h=14 if small else 12)
    d.halo(64, 70, 28, "blue", .5)
    piece = ("M44 60a4 4 0 0 1 4-4h8c2 0 2.6-1.6 1.8-3.2A7 7 0 1 1 70.2 52.8C69.4 54.4 70 56 72 56h8a4 4 0 0 1 4 4v8c0 2 1.6 2.6 3.2 1.8"
             "A7 7 0 1 1 87.2 82.2C85.6 81.4 84 82 84 84v6a4 4 0 0 1-4 4H48a4 4 0 0 1-4-4z")
    solid(d, piece, d.lit("blue"))


@app("baloo", ["baloo"])
def baloo(d, small):
    """Baloo: the file index: cards in their drawer, one tab lit"""
    for k, y in enumerate((30, 42, 54)):
        p = rr(32 - k * 2, y, 64 + k * 4, 40, 6)
        d.sheet(p) if k == 2 else solid(d, p, d.metal() if k else d.key(), top=False)
    d.halo(48, 36, 20, "green", .6)
    solid(d, rr(38, 24, 24, 14, 4), d.lit("green"))
    drawer = rr(24, 70, 80, 34, 8)
    solid(d, drawer, d.key())
    d.path(rr(52, 80, 24, 7, 3.5), d.silver())


@app("kxstitch", ["org.kde.kxstitch", "kxstitch"])
def kxstitch(d, small):
    """KXStitch: big cross stitches on the cloth's grid, the needle drawing the thread"""
    cloth = rr(22, 22, 84, 84, 10)
    d.sheet(cloth)
    d.vol(cloth, top=False)
    if not small:
        g = "".join("M%g 26V102M26 %gH102" % (v, v) for v in range(33, 100, 11))
        d.stroke(g, d.m["stone"], 1)
    s, w = (36, 11) if small else (24, 6.5)
    cells = ((0, 1), (1, 0)) if small else ((0, 2), (1, 1), (2, 0), (0, 1))
    ox, oy = (24, 24) if small else (26, 26)
    d.halo(60, 56, 34, "red", .45)
    for i, j in cells:
        x, y, k = ox + i * s, oy + j * s, w / 2 + 2
        d.stroke("M%g %gL%g %gM%g %gL%g %g" % (x + k, y + k, x + s - k, y + s - k, x + s - k, y + k, x + k, y + s - k),
                 d.lit("red"), w)
    d.stroke("M74 100L100 74", d.silver(), 5 if small else 4)


@app("ktip", ["ktip"])
def ktip(d, small):
    """the tip of the day: a lit bulb"""
    d.halo(64, 52, 38, "amber", .45)
    bulb = "M64 24a26 26 0 0 1 15 47.3V78a4 4 0 0 1-4 4H53a4 4 0 0 1-4-4v-6.7A26 26 0 0 1 64 24z"
    solid(d, bulb, d.lit("amber"))
    for y in (86, 94):
        solid(d, rr(50, y, 28, 6, 3), d.silver(), top=False)
    d.path(rr(56, 100, 16, 4, 2), d.metal())
    if not small:
        d.path("M52 40a14 14 0 0 1 10-6", "none", ' stroke="%s" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"' % d.m["paper_top"])

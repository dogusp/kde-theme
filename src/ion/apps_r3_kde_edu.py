"""Ion app icons, round 3: more of KDE's education and science apps (the cyan family, as apps_kde_edu.py).

The thing being learnt is the object; the part the learner works on is lit in cyan. Keylines and the
one-ion rule as in core.py.
"""

import math

from core import app, rr
from apps_kde_parts import circle, cpath, lines, poly, sector, solid


@app("kmplot", ["org.kde.kmplot", "kmplot"])
def kmplot(d, small):
    """KmPlot: a function's curve over its axes"""
    sheet = rr(24, 24, 80, 80, 10)
    d.sheet(sheet)
    d.vol(sheet, top=False)
    w = 4 if small else 3
    d.stroke("M64 32v64M32 64h64", d.m["stone"], w)
    d.halo(64, 64, 34, "cyan", .45)
    pts = []
    for k in range(41):
        x = 30 + k * 68 / 40
        pts.append("%s%.2f %.2f" % ("M" if k == 0 else "L", x, 64 - 22 * math.sin((x - 64) / 68 * 2 * math.pi)))
    d.stroke("".join(pts), d.lit("cyan"), 8 if small else 6)


@app("ktouch", ["org.kde.ktouch", "ktouch"])
def ktouch(d, small):
    """KTouch: the keyboard, the key to press next lit"""
    board = rr(24, 40, 80, 52, 9)
    solid(d, board, d.key())
    rows, n, h, gap = ((48, 62), 4, 10, 4) if small else ((47, 59, 71), 6, 8, 3.2)
    kw = (68 - (n - 1) * gap) / n
    lit = (len(rows) - 2, 2)
    for r, y in enumerate(rows):
        for k in range(n):
            if (r, k) != lit:
                d.path(rr(30 + k * (kw + gap), y, kw, h, 2.5), d.silver())
    space_y = rows[-1] + h + (4 if small else 3.2)
    d.path(rr(44, space_y, 40, h, 2.5), d.silver())
    x, y = 30 + lit[1] * (kw + gap), rows[lit[0]]
    d.halo(x + kw / 2, y + h / 2, 20, "cyan", .7)
    solid(d, rr(x - 1, y - 1, kw + 2, h + 2, 3), d.lit("cyan"))


@app("minuet", ["org.kde.minuet", "minuet"])
def minuet(d, small):
    """Minuet: the piano's keys, the note to find lit"""
    keys = 4 if small else 6
    kw = 72 / keys
    lit = 2 if small else 3
    for k in range(keys):
        if k == lit:
            continue
        p = rr(28 + k * kw, 32, kw - 2, 64, 4)
        d.sheet(p)
    x = 28 + lit * kw
    d.halo(x + kw / 2, 84, 22, "cyan", .6)
    solid(d, rr(x, 32, kw - 2, 64, 4), d.lit("cyan"))
    for k in range(keys - 1):
        if (k + 1) % 4 == 3:
            continue
        solid(d, rr(28 + (k + 1) * kw - kw * .32 - 1, 32, kw * .64, 38, 3), d.key(), top=False)


@app("parley", ["parley"])
def parley(d, small):
    """Parley: flash cards, the front one turning over"""
    d.add('<g transform="rotate(-10 52 60)">')
    back = rr(26, 34, 56, 40, 6)
    d.sheet(back)
    if not small:
        lines(d, 34, (44, 53), (30, 22), 4.5)
    d.vol(back, top=False)
    d.add("</g>")
    d.halo(76, 76, 30, "cyan", .5)
    front = rr(48, 56, 56, 40, 6)
    solid(d, front, d.lit("cyan"))
    # the card turning over: a round arrow, what tells a flash card from a page
    ink = d.m["paper_top"]
    w = 6 if small else 5
    d.stroke("M64 82a12 12 0 1 0 4-12", ink, w)
    d.path(poly([(62, 62), (74, 70), (60, 76)], 1.5), ink)


@app("blinken", ["org.kde.blinken", "blinken"])
def blinken(d, small):
    """Blinken: the four lights of the memory game, one flashing"""
    gap = 4 if small else 3
    shades = [None, d.key(), d.metal(), d.key()]
    for i in range(4):
        p = sector(64, 64, 14, 40, i * 90 + gap, (i + 1) * 90 - gap)
        if i == 0:
            continue
        solid(d, p, shades[i])
    d.halo(82, 46, 28, "cyan", .55)
    solid(d, sector(64, 64, 14, 40, gap, 90 - gap), d.lit("cyan"))
    circle(d, 64, 64, 9, d.silver())


@app("kgeography", ["org.kde.kgeography", "kgeography"])
def kgeography(d, small):
    """KGeography: the folded map, a pin standing on the region asked for"""
    panels = ["M24 38l26-8v66l-26 8z", "M50 30l28 8v66l-28-8z", "M78 38l26-8v66l-26 8z"]
    for k, p in enumerate(panels):
        solid(d, p, d.paper() if k != 1 else d.two(d.m["paper_bottom"], d.m["stone"]), top=False)
        if d.porc:
            d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1"/>' % (p, d.m["paper_edge"]))
    if not small:
        # coastlines: the map is a map
        d.add('<path d="M30 70c6-4 10 2 16-2M56 52c6 4 12-2 16 2M84 78c6-2 10 4 14 0" fill="none" stroke="%s" '
              'stroke-width="3" stroke-linecap="round"/>' % d.m["paper_edge"])
    d.halo(64, 52, 30, "red", .55)
    pin = "M64 22a18 18 0 0 1 18 18c0 14-18 34-18 34S46 54 46 40a18 18 0 0 1 18-18z"
    solid(d, pin, d.lit("red"))
    circle(d, 64, 40, 7 if small else 6.5, d.m["paper_top"])
    d.add('<ellipse cx="64" cy="78" rx="10" ry="3" fill="%s" fill-opacity=".25"/>' % d.screen())


@app("step", ["step"])
def step(d, small):
    """Step: the physics of a pendulum, the bob swinging"""
    solid(d, rr(28, 24, 72, 8, 4), d.silver(), top=False)
    w = 4.5 if small else 3.5
    d.stroke("M64 30L84 80", d.silver(), w)
    if not small:
        for a in (-30, -16):
            t = math.radians(a)
            x, y = 64 + 54 * math.sin(t), 30 + 54 * math.cos(t)
            circle(d, x, y, 8, d.m["stone"], ' fill-opacity="%g"' % (.35 if a == -30 else .6))
        d.stroke("M44 92a54 54 0 0 0 42 0", d.m["stone"], 2.5, ' stroke-dasharray="3 5"')
    d.halo(86, 84, 24, "cyan", .6)
    solid(d, cpath(86, 84, 14 if small else 12), d.lit("cyan"))


@app("rocs", ["rocs"])
def rocs(d, small):
    """Rocs: a graph of nodes and edges, the start node lit"""
    nodes = [(38, 40), (90, 36), (64, 72), (36, 92), (94, 90)]
    edges = [(0, 2), (1, 2), (2, 3), (2, 4), (0, 1), (3, 4)] if not small else [(0, 2), (1, 2), (2, 3), (2, 4)]
    for a, b in edges:
        d.stroke("M%d %dL%d %d" % (nodes[a] + nodes[b]), d.silver(), 6 if small else 4.5)
    r = 11 if small else 9.5
    for k, (x, y) in enumerate(nodes):
        if k != 2:
            solid(d, cpath(x, y, r), d.key())
    d.halo(64, 72, 26, "cyan", .55)
    solid(d, cpath(64, 72, r + 4), d.lit("cyan"))


@app("cantor", ["org.kde.cantor", "cantor"])
def cantor(d, small):
    """Cantor: a worksheet of maths, the cell being worked on lit"""
    page = rr(28, 24, 72, 80, 8)
    d.sheet(page)
    d.vol(page, top=False)
    cells = ((34, 16), (60, 22)) if small else ((32, 12), (50, 18), (76, 14))
    for y, h in cells:
        d.path(rr(36, y, 4, h, 2), d.m["stone"])
        lines(d, 46, (y + h / 2 - 2.5,), (40 if y % 2 else 30,), 5, d.m["text_line"])
    y = 84 if small else 92
    d.halo(64, y - 4, 24, "cyan", .55)
    solid(d, rr(32, y - 14, 64, 20 if small else 18, 6), d.lit("cyan"))
    d.stroke("M42 %gl5 4-5 4" % (y - 8 - (1 if small else 0)), d.deep("cyan", .6), 4 if small else 3)


@app("artikulate", ["org.kde.artikulate", "artikulate"])
def artikulate(d, small):
    """Artikulate: a word spoken, the sound of it lit"""
    mic = rr(30, 30, 28, 44, 14)
    solid(d, mic, d.silver())
    d.stroke("M24 64a20 20 0 0 0 40 0M44 84v14M34 100h20", d.m["key_top"] if not d.porc else d.m["key_bottom"], 5 if small else 4)
    d.halo(84, 56, 28, "cyan", .5)
    w = 8 if small else 6.5
    for r in ((12, 26) if small else (10, 20, 30)):
        d.stroke("M%g %gA%g %g 0 0 1 %g %g" % (70 + r * .5, 56 - r * .87, r, r, 70 + r * .5, 56 + r * .87), d.lit("cyan"), w)

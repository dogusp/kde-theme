"""Ion app icons, round 3: more of KDE's games (the amber family, as apps_kde_games.py).

Each game is its one object or its board, the piece that plays lit in amber. Keylines and the
one-ion rule as in core.py.
"""

import math

from core import app, rr
from apps_kde_parts import circle, cpath, poly, solid, sparkle


def _board(d, small, x=24, y=24, w=80, h=80):
    b = rr(x, y, w, h, 12)
    solid(d, b, d.key())
    return b


@app("bomber", ["org.kde.bomber", "bomber"])
def bomber(d, small):
    """a plane over the town, its bomb on the way down"""
    town = ((24, 76, 14), (40, 64, 14), (56, 82, 14), (72, 70, 14), (88, 60, 16)) if not small else \
        ((24, 80, 22), (78, 70, 26))
    for x, top, w in town:
        solid(d, rr(x, top, w, 104 - top, 3), d.metal(), top=False)
    plane = "M28 34h40l12-8h6l-6 10h18a4 4 0 0 1 0 8H36l-8-6z"
    solid(d, plane, d.silver())
    d.halo(70, 56, 20, "amber", .6)
    bomb = "M70 46c5 0 8 5 8 11s-3 11-8 11-8-5-8-11 3-11 8-11z" if not small else "M70 46c6 0 10 6 10 13s-4 13-10 13-10-6-10-13 4-13 10-13z"
    solid(d, bomb, d.lit("amber"))


@app("granatier", ["org.kde.granatier", "granatier"])
def granatier(d, small):
    """the bomb, its fuse burning"""
    body = cpath(58, 72, 30)
    d.path(body, d.key())
    d.vol(body)
    d.path(rr(68, 36, 18, 14, 3), d.metal(), ' transform="rotate(40 77 43)"')
    d.stroke("M82 36c2-6 6-8 10-8", d.silver(), 4.5 if small else 3.5)
    d.halo(94, 28, 20, "amber", .7)
    d.path(sparkle(94, 28, 12 if small else 10, .28), d.lit("amber"))
    circle(d, 48, 62, 5 if small else 4.5, d.m["paper_top"], ' fill-opacity=".5"')


@app("kapman", ["org.kde.kapman", "kapman"])
def kapman(d, small):
    """the round eater, its mouth open towards the dots"""
    for x in ((92,) if small else (84, 98)):
        circle(d, x, 64, 5.5 if small else 4.5, d.silver())
    d.halo(52, 64, 40, "amber", .4)
    a = math.radians(34)
    r, cx, cy = 36, 52, 64
    mouth = "M%g %gL%.2f %.2fA%g %g 0 1 0 %.2f %.2fz" % (cx, cy, cx + r * math.cos(a), cy - r * math.sin(a), r, r,
                                                       cx + r * math.cos(a), cy + r * math.sin(a))
    solid(d, mouth, d.lit("amber"))
    circle(d, 54, 46, 5 if small else 4.5, d.deep("amber", .6))


@app("katomic", ["org.kde.katomic", "katomic"])
def katomic(d, small):
    """a molecule to build: atoms on their bonds, one lit"""
    atoms = ((40, 44, 13), (88, 44, 11), (46, 88, 11), (70, 66, 17))
    w = 8 if small else 6
    d.stroke("M40 44L70 66M88 44L70 66M46 88L70 66", d.silver(), w)
    for x, y, r in atoms[:3]:
        solid(d, cpath(x, y, r + (2 if small else 0)), d.key())
    d.halo(70, 66, 28, "amber", .55)
    solid(d, cpath(70, 66, 19 if small else 17), d.lit("amber"))


@app("kblocks", ["org.kde.kblocks", "kblocks"])
def kblocks(d, small):
    """falling blocks: the stack, the lit piece coming down into its gap"""
    s = 20
    for x, y in ((24, 84), (44, 84), (84, 84), (24, 64), (84, 64)):
        solid(d, rr(x + 1, y + 1, s - 2, s - 2, 4), d.key())
    d.halo(64, 60, 30, "amber", .5)
    for x, y in ((44, 44), (64, 44), (84, 44), (64, 64)):
        solid(d, rr(x + 1, y + 1, s - 2, s - 2, 4), d.lit("amber"))


@app("kbreakout", ["org.kde.kbreakout", "kbreakout"])
def kbreakout(d, small):
    """the wall of bricks, the ball, the bat"""
    rows = ((28, (24, 52, 80)), (42, (24, 52, 80))) if not small else ((28, (24, 66)), (46, (24, 66)))
    w = 24 if not small else 38
    for y, xs in rows:
        for x in xs:
            solid(d, rr(x, y, w, 10 if not small else 14, 3), d.metal() if y == rows[0][0] else d.key())
    solid(d, rr(44, 94, 40, 9, 4.5), d.silver())
    d.halo(70, 74, 22, "amber", .65)
    solid(d, cpath(70, 74, 10 if small else 8), d.lit("amber"))


@app("kdiamond", ["org.kde.kdiamond", "kdiamond"])
def kdiamond(d, small):
    """three gems in a row to match, the middle one lit"""
    def gem(cx, cy, s, paint, facets):
        p = poly([(cx - s, cy - s * .35), (cx - s * .5, cy - s), (cx + s * .5, cy - s), (cx + s, cy - s * .35), (cx, cy + s)], 2)
        solid(d, p, paint)
        if facets:
            d.path("M%g %gL%g %gL%g %gz" % (cx - s * .5, cy - s * .35, cx + s * .5, cy - s * .35, cx, cy + s * .9), d.m["paper_top"],
                   ' fill-opacity=".16"')
    gem(36, 70, 12 if not small else 14, d.silver(), False)
    gem(92, 70, 12 if not small else 14, d.key(), False)
    d.halo(64, 58, 30, "amber", .5)
    gem(64, 58, 24, d.lit("amber"), not small)


@app("kfourinline", ["org.kde.kfourinline", "kfourinline"])
def kfourinline(d, small):
    """four in a line: the stand's holes, four discs lit along its bottom row"""
    n = 3 if small else 4
    board = rr(24, 28, 80, 72, 10)
    solid(d, board, d.key())
    sx, sy = 72 / n, 64 / n
    r = min(sx, sy) * .36
    d.halo(64, 32 + sy * (n - .5), 34, "amber", .45)
    for i in range(n):
        for j in range(n):
            x, y = 28 + sx * (i + .5), 32 + sy * (j + .5)
            if j == n - 1:
                solid(d, cpath(x, y, r), d.lit("amber"))
            elif (i, j) in ((1, n - 2), (2, n - 2), (2, n - 3)):
                solid(d, cpath(x, y, r), d.silver())
            else:
                circle(d, x, y, r, d.m["ink"])


@app("kiriki", ["org.kde.kiriki", "kiriki"])
def kiriki(d, small):
    """two dice thrown, one lit"""
    def die(x, y, s, rot, paint, pips, ink):
        d.add('<g transform="rotate(%g %g %g)">' % (rot, x + s / 2, y + s / 2))
        solid(d, rr(x, y, s, s, 9), paint)
        for px, py in pips:
            circle(d, x + s * px, y + s * py, s * .085, ink)
        d.add("</g>")
    die(26, 28, 44, -10, d.paper(), ((.28, .28), (.72, .72)) if small else ((.28, .28), (.5, .5), (.72, .72)), d.m["key_bottom"])
    d.halo(76, 76, 30, "amber", .5)
    die(56, 54, 46, 8, d.lit("amber"), ((.28, .28), (.72, .28), (.28, .72), (.72, .72)) if small else
        ((.28, .28), (.72, .28), (.28, .72), (.72, .72), (.5, .5)), d.deep("amber", .6))


@app("kjumpingcube", ["org.kde.kjumpingcube", "kjumpingcube"])
def kjumpingcube(d, small):
    """the board of cubes, one full of dots and about to jump"""
    cells = {(24, 24): 1, (64, 64): 2, (24, 64): 3, (64, 24): 4}
    r = 5.5 if small else 4.5
    for (x, y), n in cells.items():
        lit = n == 4
        if lit:
            d.halo(x + 20, y + 20, 30, "amber", .55)
        solid(d, rr(x + 2, y + 2, 36, 36, 8), d.lit("amber") if lit else d.key())
        ink = d.deep("amber", .6) if lit else d.m["silver_top"]
        pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)]}[n]
        for px, py in pips:
            circle(d, x + 20 + px * 9, y + 20 + py * 9, r, ink)


@app("klines", ["org.kde.klines", "klines"])
def klines(d, small):
    """balls on the board, five of a colour lined up and lit"""
    _board(d, small)
    n = 4 if small else 5
    step = 72 / n
    pos = [28 + step * (i + .5) for i in range(n)]
    r = step * .36
    for i, j in ((0, 0), (n - 1, 1), (1, n - 1), (n - 1, n - 1)):
        circle(d, pos[i], pos[j], r, d.silver())
    d.halo(64, pos[2], 40, "amber", .4)
    for k in range(n):
        solid(d, cpath(pos[k], pos[2], r), d.lit("amber"))


@app("kolf", ["org.kde.kolf", "kolf"])
def kolf(d, small):
    """the green with its hole, the flag lit, the ball on the lip"""
    green = "M24 88c0-10 18-16 40-16s40 6 40 16-18 16-40 16-40-6-40-16z"
    solid(d, green, d.metal())
    d.path("M56 88c0-2.4 3.6-4 8-4s8 1.6 8 4-3.6 4-8 4-8-1.6-8-4z", d.m["ink"])
    d.stroke("M64 88V28", d.silver(), 4.5 if small else 3.5)
    d.halo(78, 38, 24, "amber", .6)
    solid(d, "M66 26l28 10a2 2 0 0 1 0 3.8L66 50z", d.lit("amber"))
    circle(d, 86, 90, 6 if small else 5, d.m["paper_top"])


@app("kshisen", ["org.kde.kshisen", "kshisen"])
def kshisen(d, small):
    """two matching tiles, the path that joins them lit"""
    for x, y in ((24, 52), (72, 52)):
        d.path(rr(x + 3, y + 5, 32, 44, 6), d.m["stone"])
        face = rr(x, y, 32, 44, 6)
        d.sheet(face)
        d.vol(face, top=False)
        circle(d, x + 16, y + 22, 8 if small else 7, d.deep("amber", .25))
    d.halo(64, 34, 26, "amber", .55)
    d.stroke("M40 50V32h48v18", d.lit("amber"), 8 if small else 6)


@app("skladnik", ["org.kde.skladnik", "skladnik"])
def skladnik(d, small):
    """the warehouse keeper's crate, pushed onto its mark"""
    for x, y in ((24, 24), (24, 44), (24, 64), (24, 84), (44, 84), (84, 24)) if not small else ((24, 24), (24, 64), (64, 24)):
        solid(d, rr(x + 1, y + 1, 18 if not small else 38, 18 if not small else 38, 3), d.metal(), top=False)
    d.halo(72, 70, 30, "amber", .5)
    crate = rr(52, 50, 40, 40, 5)
    solid(d, crate, d.lit("amber"))
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="%g"/>' % (rr(57, 55, 30, 30, 2), d.deep("amber", .45), 3.5 if small else 2.5))
    d.stroke("M58 56l28 28M86 56L58 84", d.deep("amber", .45), 4 if small else 3)



"""Ion app icons: KDE's education and science apps (the cyan family).

Keylines and the one-ion rule as in core.py.
"""

import math

from core import app, rr
from apps_kde_parts import circle, cpath, poly, solid


@app("marble", ["org.kde.marble", "marble"])
def marble(d, small):
    d.halo(64, 64, 52, "cyan", .32)
    globe = cpath(64, 64, 40)
    d.path(globe, d.lit("cyan"))
    land = d.deep("cyan", .45)
    d.path("M38.3 33.4A40 40 0 0 0 33.4 89.7C40 84 44 76 50 72s4-12 8-16 8-6 6-12-10-4-14-8-8-4-11.7-2.6z", land)
    d.path("M98.6 44A40 40 0 0 1 94.6 89.7C88 86 84 80 82 74s-8-8-8-14 6-8 10-10 8-8 14.6-6z", land)
    if not small:
        d.path("M60 88c3-3 9-3 11 0s-1 7-5 7-8-4-6-7z", land)
    if not small:
        for r in (40, 22):
            d.add('<ellipse cx="64" cy="64" rx="%g" ry="40" fill="none" stroke="%s" stroke-opacity=".25" stroke-width="1.2"/>' % (r, d.m["paper_top"]))
        for y, rx in ((44, 34.6), (84, 34.6)):
            d.add('<path d="M%g %gh%g" stroke="%s" stroke-opacity=".25" stroke-width="1.2"/>' % (64 - rx, y, 2 * rx, d.m["paper_top"]))
        d.add('<path d="M24 64h80" stroke="%s" stroke-opacity=".25" stroke-width="1.2"/>' % d.m["paper_top"])
    d.vol(globe)
    d.stroke("M40 50a28 28 0 0 1 14-16", d.m["paper_top"], 3, ' stroke-opacity=".45"')


def star(cx, cy, r0, r1, n=5, rot=0, rr_=1.5):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r0
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.sin(a), cy - r * math.cos(a)))
    return poly(pts, rr_)


@app("kstars", ["org.kde.kstars", "kstars"])
def kstars(d, small):
    sky = cpath(64, 64, 40)
    d.path(sky, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (sky, d.m["screen_line"]))
    if not small:
        for x, y, r in ((40, 48, 1.6), (86, 40, 2), (92, 70, 1.4), (46, 86, 2), (76, 92, 1.4), (34, 68, 1.2), (60, 34, 1.2)):
            circle(d, x, y, r, d.m["paper_top"], ' fill-opacity=".7"')
        d.stroke("M40 48L60 34M86 40L92 70", d.m["paper_top"], 1, ' stroke-opacity=".2"')
    d.halo(64, 66, 32, "cyan", .55)
    s = star(64, 66, 9 if small else 8, 24 if small else 22, 4, 0, 2)
    solid(d, s, d.lit("cyan"))


@app("kalzium", ["org.kde.kalzium", "kalzium"])
def kalzium(d, small):
    w = 6.5 if small else 3.5
    for a in (0, 60, 120):
        d.add('<ellipse cx="64" cy="64" rx="40" ry="15" fill="none" stroke="%s" stroke-width="%g" transform="rotate(%d 64 64)"/>'
              % (d.silver(), w, a))
    d.halo(64, 64, 26, "cyan", .6)
    solid(d, cpath(64, 64, 15 if small else 11), d.lit("cyan"))
    if not small:
        for a, deg in ((math.radians(20), 0), (math.radians(200), 60), (math.radians(110), 120)):
            x, y = 40 * math.cos(a), 15 * math.sin(a)
            r = math.radians(deg)
            circle(d, 64 + x * math.cos(r) - y * math.sin(r), 64 + x * math.sin(r) + y * math.cos(r), 4, d.light("cyan", .2))


@app("kalgebra", ["org.kde.kalgebra", "kalgebra", "kalgebrabackend"])
def kalgebra(d, small):
    """mathematics: a drawn root sign over an x on a sheet"""
    page = rr(24, 28, 80, 72, 8)
    d.sheet(page)
    d.vol(page, top=False)
    d.halo(52, 66, 34, "cyan", .45)
    d.stroke("M32 70l8-4 10 20 14-46h32", d.deep("cyan", .05), 9 if small else 7.5)
    ink = d.m["ink"] if d.porc else d.m["key_bottom"]
    d.stroke("M72 54l16 20M88 54l-16 20", ink, 7 if small else 5.5)

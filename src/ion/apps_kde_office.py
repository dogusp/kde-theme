"""Ion app icons: KDE's writing, characters, code and comparison apps (the violet family).

Text and code light in violet; a diff keeps green for what was added. Keylines and the one-ion rule
as in core.py.
"""

from core import app, rr
from apps_kde_parts import bubble, circle, solid


@app("kcharselect", ["org.kde.kcharselect", "kcharselect", "accessories-character-map"])
def kcharselect(d, small):
    cells = [(x, y) for y in (28, 54) for x in (28, 54, 80)] + [(28, 80)]
    if small:
        cells = [(24, 24), (64, 24), (24, 64)]
    for x, y in cells:
        t = rr(x, y, 20 if not small else 36, 20 if not small else 36, 5 if not small else 7)
        solid(d, t, d.key() if not small else d.metal())
        if not small:
            d.path(rr(x + 6, y + 8.5, 8, 3, 1.5), d.m["muted_ink"])
    d.halo(78, 78, 32, "violet", .5)
    tile = rr(52, 52, 52, 52, 12) if not small else rr(60, 60, 44, 44, 10)
    solid(d, tile, d.lit("violet"))
    # an omega-like character, drawn, not set: an open bowl on two feet
    cx, cy, k = (78, 79, 1) if not small else (82, 83, .82)
    w = 5.5 if not small else 7.5
    d.stroke("M%g %gh%gv-%gc-%g-%g-%g-%g-%g-%ga%g %g 0 0 1 %g 0c0 %g-%g %g-%g %gv%gh%g"
             % (cx - 14 * k, cy + 13 * k, 7 * k, 5 * k, 5 * k, 3 * k, 8 * k, 7.5 * k, 8 * k, 13 * k, 13 * k, 13 * k, 26 * k,
                5.5 * k, 3 * k, 10 * k, 8 * k, 13 * k, 5 * k, 7 * k), d.deep("violet", .62), w)


@app("kdevelop", ["org.kde.kdevelop", "kdevelop"])
def kdevelop(d, small):
    win = rr(24, 28, 80, 72, 10)
    solid(d, win, d.key())
    d.path(rr(28, 40, 72, 56, 6), d.screen())
    if not small:
        for x in (32, 40, 48):
            circle(d, x, 34, 2.2, d.m["muted_ink"])
    d.halo(64, 68, 30, "violet", .5)
    w = 8 if small else 6.5
    lit = d.lit("violet")
    d.stroke("M48 56l-12 12 12 12M80 56l12 12-12 12", lit, w)
    d.stroke("M70 52l-12 32", d.light("violet", .25), w)


@app("kompare", ["org.kde.kompare", "kompare"])
def kompare(d, small):
    for x in (24, 68):
        p = rr(x, 28, 36, 72, 6)
        d.sheet(p)
        d.vol(p, top=False)
    ys = (40, 56, 72, 88) if small else (38, 48, 58, 68, 78, 88)
    h = 7 if small else 5
    for x in (30, 74):
        for i, y in enumerate(ys):
            d.path(rr(x, y - h / 2, 24 if i % 2 else 18, h, h / 2), d.m["text_line"])
    band = ys[1] if small else ys[2]
    d.path(rr(26, band - h, 32, 2 * h, 3), d.deep("red", .05), ' fill-opacity=".85"')
    d.halo(86, band, 24, "green", .5)
    d.path(rr(70, band - h, 32, 2 * h, 3), d.lit("green"))
    d.stroke("M60 %gh8" % band, d.silver(), 3)


@app("ghostwriter", ["io.github.wereturtle.ghostwriter", "org.kde.ghostwriter", "ghostwriter"])
def ghostwriter(d, small):
    d.halo(64, 60, 44, "violet", .4)
    ghost = ("M32 58a32 32 0 0 1 64 0v40c0 2.2-2.6 3.3-4.2 1.8L86 94l-6.8 6.4a2 2 0 0 1-2.8 0L69.6 94l-6.8 6.4a2 2 0 0 1-2.8 0"
             "L53.2 94l-6.8 6.4a2 2 0 0 1-2.8 0L36.8 94l-.6.6C34.6 96.2 32 95 32 92.8z")
    solid(d, ghost, d.lit("violet"))
    eye = d.deep("violet", .7)
    d.path(rr(50, 50, 9 if small else 8, 14 if small else 12, 4.5), eye)
    d.path(rr(69, 50, 9 if small else 8, 14 if small else 12, 4.5), eye)


@app("kmouth", ["org.kde.kmouth", "kmouth"])
def kmouth(d, small):
    d.halo(64, 58, 46, "violet", .36)
    b = bubble(24, 30, 80, 56, 16)
    solid(d, b, d.lit("violet"))
    bars = ((40, 10), (50, 22), (60, 32), (70, 18), (80, 26), (90, 12)) if not small else ((42, 14), (56, 30), (72, 22), (86, 12))
    w = 6 if not small else 8
    for x, h in bars:
        d.path(rr(x - w / 2, 58 - h / 2, w, h, w / 2), d.deep("violet", .6))

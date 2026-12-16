"""Ion app icons: more of KDE's apps (downloads, podcasts, social, travel, science, school, games,
music and video streaming, the Calligra suite).

Each lights in its family's ion as in the other apps_kde_* files: the internet blue, text violet,
education and science cyan, games and tools amber, video and music streams red.
Keylines and the one-ion rule as in core.py.
"""

import math

from core import app, rr
from apps_kde_parts import circle, cpath, lines, poly, sector, solid

G = "kde-more"


@app("kget", ["org.kde.kget", "kget"], G)
def kget(d, small):
    """the download manager: a lit progress ring round an arrow"""
    d.path(sector(64, 64, 30, 40, 0, 359.9), d.m["key_top"])
    d.halo(64, 64, 48, "green", .35)
    solid(d, sector(64, 64, 30, 40, 0, 250), d.lit("green"))
    w = 9 if small else 8
    d.stroke("M64 46v30M52 66l12 12 12-12", d.silver(), w)


@app("kasts", ["org.kde.kasts", "kasts"], G)
def kasts(d, small):
    """podcasts: a lit source and its waves"""
    w = 8 if small else 6.5
    d.stroke("M44.5 80.5a28 28 0 1 1 39 0", d.silver(), w)
    if not small:
        d.stroke("M35.5 91a41 41 0 1 1 57 0", d.silver(), w)
    d.halo(64, 58, 24, "violet", .6)
    solid(d, cpath(64, 58, 13), d.lit("violet"))
    solid(d, poly([(58, 74), (70, 74), (74, 104), (54, 104)], 3), d.lit("violet"))


@app("tokodon", ["org.kde.tokodon", "tokodon"], G)
def tokodon(d, small):
    """the fediverse: a lit at sign"""
    d.halo(64, 64, 48, "blue", .38)
    w = 11 if small else 9
    lit = d.lit("blue")
    d.add('<circle cx="62" cy="64" r="13" fill="none" stroke="%s" stroke-width="%g"/>' % (lit, w))
    d.stroke("M75 50v18a10 10 0 0 0 20 0v-4a33 33 0 1 0-13 26", lit, w)


@app("itinerary", ["org.kde.itinerary", "itinerary"], G)
def itinerary(d, small):
    """travel: a ticket, its stub lit"""
    t = "M28 34h72a4 4 0 0 1 4 4v15a11 11 0 0 0 0 22v15a4 4 0 0 1-4 4H28a4 4 0 0 1-4-4V75a11 11 0 0 0 0-22V38a4 4 0 0 1 4-4z"
    d.sheet(t)
    d.vol(t, top=False)
    d.halo(90, 64, 26, "cyan", .55)
    stub = "M78 34h22a4 4 0 0 1 4 4v15a11 11 0 0 0 0 22v15a4 4 0 0 1-4 4H78z"
    solid(d, stub, d.lit("cyan"))
    if small:
        lines(d, 36, (52, 68), (32, 22), 7)
    else:
        lines(d, 36, (48, 58, 74), (30, 22, 26), 5)
        d.add('<path d="M78 38v52" stroke="%s" stroke-width="2" stroke-dasharray="3 3"/>' % d.deep("cyan", .5))


@app("merkuro", ["org.kde.merkuro", "merkuro", "org.kde.merkuro.calendar", "org.kde.merkuro.contact", "org.kde.merkuro.mail"], G)
def merkuro(d, small):
    """Merkuro: the small planet on its orbit"""
    w = 5 if small else 4
    d.add('<ellipse cx="64" cy="64" rx="42" ry="14" fill="none" stroke="%s" stroke-width="%g" transform="rotate(-20 64 64)"/>'
          % (d.silver(), w))
    d.halo(64, 64, 40, "violet", .45)
    planet = cpath(64, 64, 28)
    solid(d, planet, d.lit("violet"))
    ink = d.deep("violet", .35)
    for x, y, r in (((54, 56, 6), (74, 72, 5), (70, 50, 3.5)) if not small else ((54, 56, 6.5), (74, 72, 5.5))):
        circle(d, x, y, r, ink)
    # the near half of the orbit passes in front of the planet
    d.add('<g transform="rotate(-20 64 64)"><path d="M22 64a42 14 0 0 0 84 0" fill="none" stroke="%s" stroke-width="%g"/></g>'
          % (d.silver(), w))


@app("kile", ["org.kde.kile", "kile"], G)
def kile(d, small):
    """LaTeX: a page with a drawn sum sign"""
    page = rr(32, 24, 64, 80, 8)
    d.sheet(page)
    d.vol(page, top=False)
    d.halo(64, 64, 30, "violet", .5)
    d.stroke("M80 40H48l17 24-17 24h32", d.lit("violet"), 10 if small else 8)


@app("labplot", ["org.kde.labplot", "org.kde.labplot2", "labplot", "labplot2"], G)
def labplot(d, small):
    """data plotting: bars, the tallest lit"""
    bars = ((24, 72, d.metal()), (46, 52, d.silver()), (68, 32, None), (90, 60, d.metal())) if not small else \
        ((24, 66, d.silver()), (52, 30, None), (80, 52, d.silver()))
    bw = 14 if not small else 24
    for x, y, paint in bars:
        p = rr(x, y, bw, 104 - y, 4)
        if paint is None:
            d.halo(x + bw / 2, y + 16, 28, "cyan", .55)
            solid(d, p, d.lit("cyan"))
        else:
            solid(d, p, paint)


@app("kig", ["org.kde.kig", "kig"], G)
def kig(d, small):
    """geometry: a triangle in its circle"""
    w = 5 if small else 4
    d.add('<circle cx="64" cy="64" r="40" fill="none" stroke="%s" stroke-width="%g"/>' % (d.silver(), w))
    pts = [(64 + 40 * math.sin(math.radians(a)), 64 - 40 * math.cos(math.radians(a))) for a in (-20, 115, 230)]
    d.halo(64, 64, 34, "cyan", .45)
    solid(d, poly(pts, 2), d.lit("cyan"))
    for x, y in pts:
        circle(d, x, y, 6 if small else 5, d.m["paper_top"])


@app("kturtle", ["org.kde.kturtle", "kturtle"], G)
def kturtle(d, small):
    """the turtle, from above"""
    ink = d.deep("green", .2)
    for x, y in ((40, 44), (88, 44), (40, 88), (88, 88)):
        d.add('<ellipse cx="%g" cy="%g" rx="9" ry="8" fill="%s"/>' % (x, y, ink))
    solid(d, cpath(64, 26, 11), d.deep("green", .15))
    d.halo(64, 66, 36, "green", .45)
    shell = "M64 36c20 0 30 14 30 30s-10 30-30 30-30-14-30-30 10-30 30-30z"
    solid(d, shell, d.lit("green"))
    if not small:
        d.add('<path d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round"/>'
              % (poly([(64, 52), (76, 59), (76, 73), (64, 80), (52, 73), (52, 59)], 2)
                 + "M64 52V37M76 59l15-6M76 73l15 6M64 80v15M52 73l-15 6M52 59l-15-6", d.deep("green", .3)))


@app("kbruch", ["org.kde.kbruch", "kbruch"], G)
def kbruch(d, small):
    """fractions: a pie, one piece lifted out"""
    d.halo(64, 64, 48, "cyan", .38)
    solid(d, sector(62, 66, .01, 38, 90, 360), d.lit("cyan"))
    solid(d, sector(70, 58, .01, 38, 2, 88), d.silver())


@app("kigo", ["org.kde.kigo", "kigo"], G)
def kigo(d, small):
    """Go: a lit board, a black stone and a white one"""
    d.halo(64, 64, 50, "amber", .32)
    board = rr(24, 24, 80, 80, 9)
    solid(d, board, d.lit("amber"))
    ink = d.deep("amber", .5)
    pts = (44, 64, 84) if small else (36, 50, 64, 78, 92)
    for p in pts:
        d.add('<path d="M%g %gV%gM%g %gH%g" stroke="%s" stroke-width="%g"/>' % (p, pts[0], pts[-1], pts[0], p, pts[-1], ink, 2.5 if small else 1.5))
    r = 12 if small else 10
    d.add('<circle cx="%g" cy="%g" r="%g" fill="%s"/>' % (pts[1] if small else 50, pts[1] if small else 50, r, d.screen()))
    d.add('<circle cx="%g" cy="%g" r="%g" fill="%s"/>' % (pts[2] if small else 78, pts[2] if small else 78, r, d.m["paper_top"]))
    d.stroke("M%g %ga%g %g 0 0 1 4-3" % ((pts[1] if small else 50) - r * .55, (pts[1] if small else 50) - 1, r, r),
             d.m["paper_top"], 2, ' stroke-opacity=".35"')


@app("kruler", ["org.kde.kruler", "kruler"], G)
def kruler(d, small):
    """the screen ruler"""
    d.halo(64, 64, 48, "amber", .32)
    d.add('<g transform="rotate(-35 64 64)">')
    body = rr(16, 48, 96, 32, 6)
    solid(d, body, d.lit("amber"))
    ink = d.deep("amber", .6)
    step = 12 if small else 8
    for i, x in enumerate(range(24, 108, step)):
        long_ = i % 2 == 0
        d.path(rr(x - 1.5, 48, 3 if small else 2.5, 16 if long_ else 10, 1.2), ink)
    d.add("</g>")


@app("audiotube", ["org.kde.audiotube", "audiotube"], G)
def audiotube(d, small):
    """music streaming: headphones"""
    d.stroke("M30 78V64a34 34 0 0 1 68 0v14", d.silver(), 9 if small else 8)
    d.halo(64, 84, 46, "red", .35)
    for x in (24, 82):
        solid(d, rr(x, 64, 22, 38, 9), d.lit("red"))


@app("plasmatube", ["org.kde.plasmatube", "plasmatube"], G)
def plasmatube(d, small):
    """video streaming: a feed of videos, the first one playing"""
    d.halo(64, 48, 40, "red", .4)
    top = rr(24, 24, 80, 48, 9)
    solid(d, top, d.lit("red"))
    d.path(poly([(56, 36), (76, 48), (56, 60)], 3), d.m["paper_top"])
    for x in (24, 68):
        p = rr(x, 78, 36, 26, 6)
        solid(d, p, d.key())
    if not small:
        for x in (30, 74):
            d.path(rr(x, 96, 18, 3, 1.5), d.m["muted_ink"])


# --- Calligra -------------------------------------------------------------------------------------

@app("calligrawords", ["calligrawords", "org.kde.calligra.words", "calligra", "org.kde.calligra", "kword", "words"], G)
def calligrawords(d, small):
    """Calligra Words: a page, its heading lit"""
    page = rr(32, 24, 64, 80, 8)
    d.sheet(page)
    d.vol(page, top=False)
    d.halo(56, 40, 26, "blue", .55)
    d.path(rr(40, 34, 36, 10 if small else 8, 4), d.lit("blue"))
    if small:
        lines(d, 40, (56, 70, 84), (48, 40, 44), 7)
    else:
        lines(d, 40, (52, 61, 70, 79, 88), (48, 44, 48, 36, 42), 4.5)


@app("calligrasheets", ["calligrasheets", "org.kde.calligra.sheets", "kspread", "sheets"], G)
def calligrasheets(d, small):
    """Calligra Sheets: a grid, one cell lit"""
    page = rr(24, 28, 80, 72, 8)
    d.sheet(page)
    d.vol(page, top=False)
    cols, rows = ((28, 52, 76), (32, 54, 76)) if small else ((28, 46, 64, 82), (32, 46, 60, 74, 88))
    cw, ch = (22, 20) if small else (16, 12)
    for y in rows:
        for x in cols:
            if (x, y) == (cols[1], rows[1]):
                continue
            d.path(rr(x + 1, y + 1, cw - 2, ch - 2, 2), d.m["text_line"] if y > rows[0] else d.m["stone"])
    d.halo(cols[1] + cw / 2, rows[1] + ch / 2, 22, "green", .6)
    solid(d, rr(cols[1] - 1, rows[1] - 1, cw + 2, ch + 2, 3), d.lit("green"))


@app("calligrastage", ["calligrastage", "org.kde.calligra.stage", "kpresenter", "stage"], G)
def calligrastage(d, small):
    """Calligra Stage: a slide on its easel, its chart lit"""
    d.stroke("M64 88v14M64 88l-18 16M64 88l18 16", d.silver(), 5 if small else 4)
    slide = rr(24, 28, 80, 60, 7)
    d.sheet(slide)
    d.vol(slide, top=False)
    d.halo(52, 58, 22, "amber", .6)
    solid(d, sector(52, 58, .01, 16, 0, 270), d.lit("amber"))
    d.path(sector(55, 55, .01, 16, 270, 360), d.deep("amber", .35))
    if not small:
        lines(d, 76, (46, 56, 66), (20, 16, 18), 4.5)

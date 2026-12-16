"""Ion app icons: the launcher's categories (applications-*), in the app frame like an app.

One object each, lit in the ion of the apps it gathers: the internet blue, office violet (text),
graphics red (painting), multimedia red, development green (the terminal), games amber, education and
science cyan, utilities amber, the system green, accessories blue, other violet.
Keylines and the one-ion rule as in core.py.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, eo, gear, poly, ring, solid

G = "categories"


@app("cat-internet", ["applications-internet", "applications-webbrowsers", "internet-web-browser"], G)
def internet(d, small):
    """the internet: a lit globe, its meridians"""
    d.halo(64, 64, 52, "blue", .35)
    solid(d, cpath(64, 64, 40), d.lit("blue"))
    ink = d.deep("blue", .55)
    w = 5 if small else 3.5
    d.add('<ellipse cx="64" cy="64" rx="17" ry="38.5" fill="none" stroke="%s" stroke-width="%g"/>' % (ink, w))
    d.stroke("M26 64h76" if small else "M25.5 64h77M30 46h68M30 82h68", ink, w)
    if not small:
        d.stroke("M64 25.5v77", ink, w)


@app("cat-office", ["applications-office"], G)
def office(d, small):
    """office: the briefcase"""
    d.stroke("M50 40v-6a6 6 0 0 1 6-6h16a6 6 0 0 1 6 6v6", d.silver(), 8 if small else 7)
    d.halo(64, 70, 46, "violet", .38)
    body = rr(24, 38, 80, 62, 11)
    solid(d, body, d.lit("violet"))
    d.stroke("M25 64h78", d.deep("violet", .45), 3)
    d.path(rr(57, 57, 14, 14, 3.5), d.silver())


@app("cat-graphics", ["applications-graphics"], G)
def graphics(d, small):
    """graphics: a pen's nib"""
    d.path(rr(48, 22, 32, 16, 4), d.silver())
    d.halo(64, 68, 38, "red", .45)
    nib = poly([(50, 36), (78, 36), (88, 66), (64, 106), (40, 66)], 4)
    solid(d, nib, d.lit("red"))
    ink = d.deep("red", .6)
    d.stroke("M64 70v30", ink, 4 if small else 3)
    circle(d, 64, 64, 6.5 if small else 5.5, ink)


@app("cat-multimedia", ["applications-multimedia"], G)
def multimedia(d, small):
    """multimedia: a note and a lit play button"""
    silver = d.silver()
    d.path("M44 26l26-4v10l-20 3v47h-6z", silver)
    d.add('<ellipse cx="38" cy="82" rx="12" ry="10" fill="%s"/>' % silver)
    d.add('<circle cx="78" cy="78" r="30" fill="%s"/>' % d.m["frame_bottom"])
    d.halo(78, 78, 30, "red", .5)
    solid(d, cpath(78, 78, 26), d.lit("red"))
    d.path(poly([(70, 64), (94, 78), (70, 92)], 3), d.m["paper_top"])


@app("cat-development", ["applications-development"], G)
def development(d, small):
    """development: braces"""
    d.halo(64, 64, 40, "green", .4)
    w = 10 if small else 8.5
    lit = d.lit("green")
    d.stroke("M52 26c-10 0-13 4-13 12v12c0 8-3 12-11 14 8 2 11 6 11 14v12c0 8 3 12 13 12", lit, w)
    d.stroke("M76 26c10 0 13 4 13 12v12c0 8 3 12 11 14-8 2-11 6-11 14v12c0 8-3 12-13 12", lit, w)
    if not small:
        circle(d, 64, 64, 5, d.silver())


@app("cat-games", ["applications-games"], G)
def games(d, small):
    """games: a lit die"""
    d.halo(64, 64, 50, "amber", .35)
    die = rr(28, 28, 72, 72, 16)
    d.add('<g transform="rotate(-10 64 64)">')
    solid(d, die, d.lit("amber"))
    ink = d.deep("amber", .62)
    pips = ((46, 46), (82, 82), (64, 64), (82, 46), (46, 82)) if not small else ((47, 47), (64, 64), (81, 81))
    for x, y in pips:
        circle(d, x, y, 7.5 if small else 6.5, ink)
    d.add("</g>")


@app("cat-education", ["applications-education"], G)
def education(d, small):
    """education: the mortarboard"""
    d.path("M40 60v18c0 6 11 13 24 13s24-7 24-13V60l-24 11z", d.silver())
    d.halo(64, 50, 44, "cyan", .38)
    board = poly([(64, 28), (106, 48), (64, 68), (22, 48)], 4)
    solid(d, board, d.lit("cyan"))
    w = 4 if small else 3
    d.stroke("M64 48l32 10v22", d.silver(), w)
    d.path(rr(92, 78, 8, 16 if small else 14, 3), d.silver())


@app("cat-science", ["applications-science"], G)
def science(d, small):
    """science: a flask, its lit liquid"""
    body = "M54 30h20v22l22 38a8 8 0 0 1-6.9 12H38.9a8 8 0 0 1-6.9-12l22-38z"
    d.sheet(body)
    d.halo(64, 86, 34, "cyan", .55)
    liquid = "M43.6 72h40.8l11.6 18a8 8 0 0 1-6.9 12H38.9a8 8 0 0 1-6.9-12z"
    solid(d, liquid, d.lit("cyan"), top=False)
    d.vol(body, top=False)
    d.path(rr(48, 24, 32, 9, 4.5), d.silver())
    if not small:
        for x, y, r in ((56, 86, 3.5), (70, 92, 2.5), (66, 80, 2)):
            circle(d, x, y, r, d.light("cyan", .55))


@app("cat-utilities", ["applications-utilities"], G)
def utilities(d, small):
    """utilities: a wrench and a screwdriver"""
    d.add('<g transform="rotate(45 64 64)">')
    solid(d, rr(58, 44, 12, 62, 6), d.silver())
    solid(d, "M57 23.9A14 14 0 1 0 71 23.9V36H57z", d.silver())
    d.add("</g>")
    d.add('<g transform="rotate(-45 64 64)">')
    d.path(rr(60.5, 22, 7, 46, 2.5), d.metal())
    d.halo(64, 86, 24, "amber", .55)
    solid(d, rr(55, 64, 18, 42, 8), d.lit("amber"))
    d.add("</g>")


@app("cat-system", ["applications-system"], G)
def system(d, small):
    """the system: a lit gear"""
    d.halo(64, 64, 52, "green", .35)
    eo(d, gear(64, 64, 41, 32, 10 if small else 12, 13 if small else 12, 2), d.lit("green"))


@app("cat-accessories", ["applications-accessories"], G)
def accessories(d, small):
    """accessories: scissors"""
    blade_a = poly([(48, 72), (84, 22), (88, 26), (58, 78)], 2)
    blade_b = poly([(80, 72), (44, 22), (40, 26), (70, 78)], 2)
    solid(d, blade_a, d.silver())
    solid(d, blade_b, d.silver())
    circle(d, 64, 54, 3.5, d.m["rib"])
    d.halo(64, 88, 34, "blue", .5)
    t = 7 if small else 6
    for cx in (46, 82):
        eo(d, ring(cx, 86, 13 - t, 15), d.lit("blue"))


@app("cat-other", ["applications-other"], G)
def other(d, small):
    """other: a box"""
    d.path(poly([(24, 43), (64, 63), (64, 104), (24, 84)], 3), d.metal())
    d.path(poly([(104, 43), (64, 63), (64, 104), (104, 84)], 3), d.key())
    d.halo(64, 44, 36, "violet", .5)
    top = poly([(64, 22), (104, 42), (64, 62), (24, 42)], 3)
    solid(d, top, d.lit("violet"))

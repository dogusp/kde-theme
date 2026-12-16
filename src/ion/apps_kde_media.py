"""Ion app icons: KDE's music, video, painting, photo and scanning apps (the red and amber family).

Video and painting light in red, music and colour in amber; the scanner's beam is cyan, the colour
of light it is. Keylines and the one-ion rule as in core.py.
"""

import math

from core import app, rr
from apps_kde_parts import circle, cpath, eo, lines, poly, solid


@app("elisa", ["org.kde.elisa", "elisa"])
def elisa(d, small):
    rec = cpath(64, 64, 40)
    d.path(rec, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (rec, d.m["screen_line"]))
    if not small:
        for r in (35, 30, 25):
            d.add('<circle cx="64" cy="64" r="%g" fill="none" stroke="%s" stroke-opacity=".07" stroke-width="1"/>' % (r, d.m["paper_top"]))
    d.path("M64 64L35.7 35.7A40 40 0 0 1 64 24z", d.m["paper_top"], ' fill-opacity=".07"')
    d.path("M64 64L92.3 92.3A40 40 0 0 1 64 104z", d.m["paper_top"], ' fill-opacity=".05"')
    d.vol(rec)
    d.halo(64, 64, 30, "amber", .6)
    label = cpath(64, 64, 17 if small else 15)
    solid(d, label, d.lit("amber"))
    circle(d, 64, 64, 4 if small else 3.5, d.m["screen_bottom"])


@app("dragonplayer", ["org.kde.dragonplayer", "dragonplayer"])
def dragonplayer(d, small):
    glass = rr(24, 32, 80, 64, 10)
    d.path(glass, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (glass, d.m["screen_line"]))
    if not small:
        d.path(rr(32, 86, 64, 3, 1.5), d.m["screen_line"])
        d.path(rr(32, 86, 24, 3, 1.5), d.deep("red", .1))
    d.halo(66, 62, 30, "red", .5)
    play = poly([(54, 44), (84, 62), (54, 80)], 5) if not small else poly([(52, 42), (86, 64), (52, 86)], 5)
    solid(d, play, d.lit("red"))


@app("haruna", ["org.kde.haruna", "haruna"])
def haruna(d, small):
    """a film reel, lit"""
    d.halo(64, 64, 52, "red", .34)
    holes = [(64 + 22 * math.sin(math.radians(a)), 64 - 22 * math.cos(math.radians(a))) for a in range(0, 360, 72)]
    reel = cpath(64, 64, 40) + "".join(cpath(x, y, 10 if small else 9.5) for x, y in holes)
    eo(d, reel, d.lit("red"))
    solid(d, cpath(64, 64, 7 if small else 6), d.silver())


@app("kdenlive", ["org.kde.kdenlive", "kdenlive"])
def kdenlive(d, small):
    body = rr(24, 56, 80, 44, 8)
    solid(d, body, d.key())
    if small:
        d.path(rr(32, 68, 64, 8, 3), d.m["muted_ink"])
        d.path(rr(32, 82, 40, 8, 3), d.m["muted_ink"])
    else:
        for x, y, w in ((32, 66, 30), (66, 66, 30), (32, 78, 20), (56, 78, 40)):
            d.path(rr(x, y, w, 7, 2.5), d.m["muted_ink"])
        d.path(rr(52, 62, 3, 32, 1.5), d.light("red", .2))
    d.halo(60, 40, 34, "red", .45)
    arm = rr(24, 34, 80, 16, 4)
    stripes = "".join("M%d 34h10l-7 16h-10z" % x for x in (40, 62, 84))
    d.add('<g transform="rotate(-12 26 52)">')
    solid(d, arm, d.lit("red"))
    d.path(stripes, d.deep("red", .55))
    d.add("</g>")


@app("krita", ["org.kde.krita", "krita"])
def krita(d, small):
    d.halo(40, 88, 32, "red", .5)
    d.add('<g transform="rotate(45 64 64)">')
    if small:
        handle, ferrule, tip = ("M55 22a9 9 0 0 1 18 0v38H55z", rr(53, 58, 22, 18, 3),
                                "M54 76h20c0 13-3.2 24-10 34-6.8-10-10-21-10-34z")
    else:
        handle, ferrule, tip = ("M58 22a6 6 0 0 1 12 0v40H58z", rr(55, 60, 18, 16, 3),
                                "M56 76h16c0 14-2.6 26-8 36-5.4-10-8-22-8-36z")
    solid(d, handle, d.key())
    solid(d, ferrule, d.silver())
    if not small:
        d.path(rr(55, 66, 18, 2.5, 1), d.m["rib"], ' fill-opacity=".5"')
    solid(d, tip, d.lit("red"))
    d.add("</g>")


@app("kolourpaint", ["org.kde.kolourpaint", "kolourpaint"])
def kolourpaint(d, small):
    pal = ("M24 64c0-20 18-34 42-34 22 0 38 12 38 28 0 10-8 14-17 12-7-1.6-11 3-9 9 2.4 7.4-2 15-14 15C39 94 24 82 24 64z")
    d.sheet(pal)
    d.vol(pal, top=False)
    wells = [(42, 52, "blue"), (60, 44, "green"), (80, 46, "violet"), (42, 74, None)] if not small else \
        [(44, 52, "blue"), (70, 44, "green"), (44, 76, None)]
    for x, y, c in wells:
        if c:
            circle(d, x, y, 8 if small else 7, d.deep(c, .15))
    x, y, _ = wells[-1]
    d.halo(x, y, 20, "amber", .55)
    solid(d, cpath(x, y, 10 if small else 8.5), d.lit("amber"))


@app("kcolorchooser", ["org.kde.kcolorchooser", "kcolorchooser"])
def kcolorchooser(d, small):
    """a colour picker: a pipette dipped in a lit well of colour"""
    d.halo(46, 82, 32, "amber", .5)
    solid(d, cpath(46, 82, 22 if small else 20), d.lit("amber"))
    d.add('<g transform="rotate(45 64 64)">')
    k = 1.25 if small else 1
    bulb = rr(64 - 11 * k, 6, 22 * k, 30, 11 * k)
    solid(d, bulb, d.key())
    solid(d, rr(64 - 14 * k, 34, 28 * k, 9, 3), d.silver())
    tube = rr(64 - 7 * k, 42, 14 * k, 44, 5 * k)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (tube, d.m["frame_bottom"]))
    d.sheet(tube)
    d.path(rr(64 - 4.5 * k, 66, 9 * k, 18, 3.5 * k), d.lit("amber"))
    d.path(poly([(64 - 6 * k, 85), (64 + 6 * k, 85), (64 + 2, 100), (64 - 2, 100)], 1.5), d.silver())
    d.add("</g>")


@app("digikam", ["org.kde.digikam", "digikam", "showfoto", "org.kde.showfoto"])
def digikam(d, small):
    body = "M24 52a12 12 0 0 1 12-12h8l5-8h30l5 8h8a12 12 0 0 1 12 12v32a12 12 0 0 1-12 12H36a12 12 0 0 1-12-12z"
    solid(d, body, d.key())
    if not small:
        d.path(rr(84, 46, 12, 6, 3), d.silver())
    circle(d, 64, 68, 24, d.silver())
    d.halo(64, 68, 30, "red", .45)
    circle(d, 64, 68, 20, d.lit("red"))
    glass = cpath(64, 68, 15)
    d.path(glass, d.screen())
    d.add('<circle cx="64" cy="68" r="8" fill="%s"/>' % d.deep("blue", .75))
    d.stroke("M56 62a10 10 0 0 1 6-4", d.m["paper_top"], 2.5, ' stroke-opacity=".5"')


@app("skanpage", ["org.kde.skanpage", "skanpage", "org.kde.skanlite", "skanlite"])
def skanpage(d, small):
    page = rr(36, 24, 56, 56, 4)
    d.sheet(page)
    if not small:
        lines(d, 44, (32, 40, 48), (40, 32, 36), 4)
    body = rr(24, 68, 80, 32, 8)
    solid(d, body, d.key())
    d.path(rr(32, 88, 20, 4, 2), d.m["muted_ink"])
    d.halo(64, 60, 30, "cyan", .55)
    beam = rr(28, 57, 72, 7 if small else 6, 3)
    solid(d, beam, d.lit("cyan"))

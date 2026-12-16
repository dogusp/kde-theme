"""Ion app icons: KDE's games (the amber family; cards keep the heart's red).

Keylines and the one-ion rule as in core.py.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, solid


@app("kmahjongg", ["org.kde.kmahjongg", "kmahjongg"])
def kmahjongg(d, small):
    for x, y, lit in ((24, 32, False), (52, 40, True)) if not small else ((24, 30, False), (50, 40, True)):
        side = rr(x + 4, y + 6, 48, 60, 8)
        d.path(side, d.m["stone"])
        face = rr(x, y, 48, 60, 8)
        d.sheet(face)
        d.vol(face, top=False)
        if not lit:
            continue
        d.halo(x + 24, y + 30, 24, "amber", .6)
        for cx, cy in ((x + 15, y + 17), (x + 33, y + 43)) if not small else ():
            circle(d, cx, cy, 6.5, d.deep("amber", .2))
        solid(d, cpath(x + 24, y + 30, 11 if small else 9), d.lit("amber"))
        if small:
            circle(d, x + 24, y + 30, 4, d.deep("amber", .4))
        else:
            circle(d, x + 24, y + 30, 3.5, d.deep("amber", .4))


@app("kmines", ["org.kde.kmines", "kmines"])
def kmines(d, small):
    d.halo(64, 64, 50, "amber", .3)
    tile = rr(28, 28, 72, 72, 14)
    solid(d, tile, d.lit("amber"))
    ink = d.m["screen_bottom"]
    w = 6 if small else 5
    d.stroke("M64 40v48M40 64h48M47 47l34 34M81 47L47 81", ink, w)
    mine = cpath(64, 64, 16 if small else 15)
    d.path(mine, d.two(d.m["key_top"], d.m["screen_bottom"]))
    d.vol(mine)
    circle(d, 58.5, 58.5, 4 if small else 3.5, d.m["paper_top"], ' fill-opacity=".75"')


@app("kpat", ["org.kde.kpat", "kpat"])
def kpat(d, small):
    d.add('<g transform="rotate(-14 64 100)">')
    back = rr(30, 26, 44, 64, 7)
    solid(d, back, d.deep("blue", .3))
    d.path(rr(35, 31, 34, 54, 4), "none", ' stroke="%s" stroke-opacity=".35" stroke-width="1.5"' % d.m["paper_top"])
    d.add("</g>")
    d.add('<g transform="rotate(10 64 100)">')
    card = rr(52, 30, 46, 66, 7)
    d.sheet(card)
    d.vol(card, top=False)
    d.halo(75, 63, 22, "red", .55)
    heart = "M75 78C64 70 59 64 59 57.5c0-5 3.8-8.5 8.2-8.5 3.4 0 6 2 7.8 4.8 1.8-2.8 4.4-4.8 7.8-4.8 4.4 0 8.2 3.5 8.2 8.5C91 64 86 70 75 78z"
    solid(d, heart, d.lit("red"))
    if not small:
        circle(d, 60, 39, 3, d.deep("red", .1))
        circle(d, 90, 87, 3, d.deep("red", .1))
    d.add("</g>")


@app("knights", ["org.kde.knights", "knights"])
def knights(d, small):
    d.halo(66, 54, 38, "amber", .45)
    base = rr(32, 90, 64, 12, 5)
    solid(d, base, d.silver())
    collar = rr(40, 82, 48, 10, 4)
    solid(d, collar, d.metal())
    head = ("M46 82c0-12 4-20 12-27l-10 3c-5 1.5-9.5-1.5-10-6.5-.4-3.4 1.4-6 4.5-8.5l14-11 3-8 5 6c15 1.5 27 13 27 31"
             " 0 9-2.4 15-5 21z")
    solid(d, head, d.lit("amber"))
    circle(d, 60, 43, 3 if small else 2.6, d.deep("amber", .65))
    if not small:
        d.stroke("M71 36c7 4 12 11 13 20", d.deep("amber", .35), 3)


@app("palapeli", ["org.kde.palapeli", "palapeli"])
def palapeli(d, small):
    d.halo(64, 64, 48, "amber", .32)
    piece = ("M28 44a8 8 0 0 1 8-8h14c3 0 4-2.4 2.6-5A10 10 0 1 1 71.4 31c-1.4 2.6-.4 5 2.6 5H92a8 8 0 0 1 8 8v14"
             "c0 3-2.4 4-5 2.6A10 10 0 1 0 95 79.4c2.6-1.4 5-.4 5 2.6V92a8 8 0 0 1-8 8H36a8 8 0 0 1-8-8z")
    solid(d, piece, d.lit("amber"))

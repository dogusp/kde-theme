"""Ion app icons: Plasma's own helpers and small KDE utilities (clipboard, emoji, QR, webcam).

Keylines and the one-ion rule as in core.py.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, lines, solid


@app("emojier", ["org.kde.plasma.emojier", "preferences-desktop-emoticons"])
def emojier(d, small):
    d.halo(64, 64, 52, "amber", .32)
    face = cpath(64, 64, 40)
    solid(d, face, d.lit("amber"))
    ink = d.deep("amber", .62)
    d.path(rr(48, 46, 9 if small else 8, 15 if small else 13, 4.5), ink)
    d.path(rr(71, 46, 9 if small else 8, 15 if small else 13, 4.5), ink)
    d.stroke("M46 74c5 8 11 12 18 12s13-4 18-12", ink, 7 if small else 6)


@app("qrca", ["org.kde.qrca", "qrca"])
def qrca(d, small):
    card = rr(28, 28, 72, 72, 10)
    d.sheet(card)
    d.vol(card, top=False)
    ink = d.m["ink"] if not d.porc else d.m["key_bottom"]
    for x, y in ((36, 36), (72, 36), (36, 72)):
        d.path(rr(x, y, 20, 20, 5), ink)
        d.path(rr(x + 4, y + 4, 12, 12, 3), d.m["paper_top"])
        d.path(rr(x + 7, y + 7, 6, 6, 1.5), ink)
    mods = ((72, 72), (84, 72), (78, 80), (72, 88), (88, 88), (62, 40), (62, 52), (40, 62), (52, 62)) if not small else \
        ((74, 74), (86, 86), (74, 86))
    for x, y in mods:
        d.path(rr(x, y, 6 if not small else 8, 6 if not small else 8, 1.5), ink)
    d.halo(64, 64, 34, "cyan", .55)
    beam = rr(24, 61, 80, 7 if small else 6, 3)
    solid(d, beam, d.lit("cyan"))


@app("kamoso", ["org.kde.kamoso", "kamoso"])
def kamoso(d, small):
    stand = "M52 82h24l6 14a3 3 0 0 1-2.8 4H48.8a3 3 0 0 1-2.8-4z"
    solid(d, stand, d.silver(), top=False)
    d.halo(64, 54, 42, "red", .34)
    head = cpath(64, 54, 32)
    solid(d, head, d.lit("red"))
    circle(d, 64, 54, 17, d.silver())
    glass = cpath(64, 54, 13)
    d.path(glass, d.screen())
    circle(d, 64, 54, 6, d.deep("blue", .75))
    d.stroke("M57 48a9 9 0 0 1 5-3.5", d.m["paper_top"], 2.5, ' stroke-opacity=".55"')
    if not small:
        circle(d, 64, 30, 2.5, d.deep("red", .6))


@app("klipper", ["org.kde.klipper", "klipper"])
def klipper(d, small):
    d.halo(64, 30, 28, "green", .55)
    board = rr(28, 28, 72, 76, 10)
    solid(d, board, d.key())
    page = rr(36, 40, 56, 56, 5)
    d.sheet(page)
    if small:
        lines(d, 44, (56, 70), (40, 28), 6)
    else:
        lines(d, 44, (54, 63, 72, 81), (40, 32, 38, 24), 4.5)
    clip = "M50 26a6 6 0 0 1 6-6h16a6 6 0 0 1 6 6v6a4 4 0 0 1 4 4v4H46v-4a4 4 0 0 1 4-4z"
    solid(d, clip, d.lit("green"))
    circle(d, 64, 27, 3, d.deep("green", .55))

"""Ion app icons: KDE's system tools: disks, hardware, logs, search, keys and helpers (green and cyan).

System tools light in green, hardware and keys in cyan; the wallet keeps amber (its clasp is gold)
and help keeps the life buoy's red. Keylines and the one-ion rule as in core.py.
"""

import math

from core import app, rr
from apps_kde_parts import arrow, circle, cpath, lens, lines, poly, sector, solid


@app("filelight", ["org.kde.filelight", "filelight"])
def filelight(d, small):
    d.halo(80, 50, 40, "green", .4)
    gap = 3 if small else 2
    inner = [(0, 130), (130, 230), (230, 360)]
    outer = [(0, 100), (100, 160), (160, 250), (250, 360)] if not small else [(0, 100), (100, 220), (220, 360)]
    shades = [d.key(), d.metal(), d.key(), d.metal()]
    r0, r1, r2, r3 = (14, 26, 29, 40) if not small else (14, 25, 28, 40)
    for i, (a, b) in enumerate(inner):
        p = sector(64, 64, r0, r1, a + gap, b - gap)
        solid(d, p, d.deep("green", .35) if i == 0 else shades[i + 1])
    for i, (a, b) in enumerate(outer):
        p = sector(64, 64, r2, r3, a + gap * .7, b - gap * .7)
        solid(d, p, d.lit("green") if i == 0 else shades[i])
    circle(d, 64, 64, 10, d.silver())


@app("partitionmanager", ["org.kde.partitionmanager", "partitionmanager"])
def partitionmanager(d, small):
    drive = rr(24, 36, 80, 56, 10)
    solid(d, drive, d.metal())
    d.well(rr(32, 46, 64, 22 if small else 20, 5))
    d.halo(46, 56, 26, "green", .55)
    d.path(rr(34, 48, 26, 18 if small else 16, 3.5), d.lit("green"))
    d.path(rr(63, 48, 14, 18 if small else 16, 3.5), d.m["key_top"])
    d.path(rr(80, 48, 14, 18 if small else 16, 3.5), d.deep("cyan", .45))
    if not small:
        for x in (32, 96):
            circle(d, x, 84, 2.5, d.m["rib"])
        d.path(rr(66, 82, 22, 4, 2), d.m["rib"])


@app("kinfocenter", ["org.kde.kinfocenter", "kinfocenter", "hwinfo", "preferences-devices-cpu"])
def kinfocenter(d, small):
    pins = (44, 56, 72, 84) if not small else (48, 64, 80)
    pw = 5 if not small else 7
    for p in pins:
        d.path(rr(p - pw / 2, 26, pw, 76, pw / 2), d.silver())
        d.path(rr(26, p - pw / 2, 76, pw, pw / 2), d.silver())
    chip = rr(34, 34, 60, 60, 9)
    solid(d, chip, d.key())
    d.halo(64, 64, 26, "cyan", .55)
    die = rr(48, 48, 32, 32, 6)
    solid(d, die, d.lit("cyan"))
    if not small:
        circle(d, 42, 42, 2.5, d.m["rib"])


@app("ksystemlog", ["org.kde.ksystemlog", "ksystemlog", "utilities-log-viewer"])
def ksystemlog(d, small):
    page = rr(32, 24, 64, 80, 8)
    d.sheet(page)
    d.vol(page, top=False)
    rows = (36, 52, 68, 84) if small else (34, 46, 58, 70, 82, 94)
    lit_row = rows[1] if small else rows[2]
    h = 8 if small else 6
    for y in rows:
        if y == lit_row:
            continue
        d.path(rr(40, y - h / 2, h, h, h / 2), d.m["stone"])
        d.path(rr(40 + h + 4, y - h / 2, 40 - h if y % 3 else 32 - h, h, h / 2), d.m["text_line"])
    d.halo(64, lit_row, 30, "green", .5)
    band = rr(28, lit_row - (h + 6) / 2, 72, h + 6, (h + 6) / 2)
    solid(d, band, d.lit("green"))
    d.path(rr(36, lit_row - h / 2, h, h, h / 2), d.deep("green", .55))


@app("kjournaldbrowser", ["org.kde.kjournaldbrowser", "kjournaldbrowser"])
def kjournaldbrowser(d, small):
    glass = rr(24, 32, 80, 64, 10)
    d.path(glass, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (glass, d.m["screen_line"]))
    rows = (48, 64, 80) if small else (44, 54, 64, 74, 84)
    lit_row = rows[1] if small else rows[2]
    h = 7 if small else 5
    for y in rows:
        if y != lit_row:
            d.path(rr(34, y - h / 2, 12, h, h / 2), d.m["key_top"])
            d.path(rr(50, y - h / 2, 40 if y % 20 else 30, h, h / 2), d.m["muted_ink"])
    d.halo(60, lit_row, 28, "green", .5)
    d.path(rr(34, lit_row - h / 2, 12, h, h / 2), d.deep("green", .15))
    d.path(rr(50, lit_row - h / 2, 44, h, h / 2), d.lit("green"))


@app("kfind", ["org.kde.kfind", "kfind", "preferences-desktop-baloo"])
def kfind(d, small):
    page = rr(28, 24, 52, 64, 7)
    d.sheet(page)
    if not small:
        lines(d, 36, (34, 42), (30, 36), 4)
    d.vol(page, top=False)
    lens(d, 62, 62, 22, small)


@app("kwalletmanager", ["org.kde.kwalletmanager", "org.kde.kwalletmanager5", "kwalletmanager", "kwalletmanager2"])
def kwalletmanager(d, small):
    d.sheet(rr(36, 28, 44, 28, 4))
    d.path(rr(46, 26, 44, 26, 4), d.deep("blue", .15))
    body = rr(24, 40, 80, 56, 10)
    solid(d, body, d.deep("amber", .55))
    d.halo(90, 68, 24, "amber", .6)
    flap = "M64 54h40v28H64a8 8 0 0 1-8-8V62a8 8 0 0 1 8-8z"
    solid(d, flap, d.lit("amber"))
    circle(d, 68, 68, 5 if small else 4.5, d.silver())


@app("kleopatra", ["org.kde.kleopatra", "kleopatra", "org.kde.kwatchgnupg", "kwatchgnupg"])
def kleopatra(d, small):
    page = rr(24, 32, 80, 56, 7)
    d.sheet(page)
    d.vol(page, top=False)
    if small:
        lines(d, 34, (42, 54), (40, 28), 6)
    else:
        d.path(rr(34, 40, 36, 6, 3), d.m["stone"])
        lines(d, 34, (52, 60, 68), (40, 30, 34), 4)
    d.halo(84, 78, 26, "cyan", .55)
    d.path("M76 84l-4 18 12-6 12 6-4-18z", d.deep("cyan", .4))
    seal = poly([(84 + (17 if i % 2 == 0 else 14) * math.sin(math.radians(i * 22.5)),
                  76 - (17 if i % 2 == 0 else 14) * math.cos(math.radians(i * 22.5))) for i in range(16)], 1.5)
    solid(d, seal, d.lit("cyan"))
    circle(d, 84, 76, 7, d.deep("cyan", .35))


@app("kdebugsettings", ["org.kde.kdebugsettings", "kdebugsettings"])
def kdebugsettings(d, small):
    w = 5 if small else 4
    legs = "M44 58l-12-6M42 72H28M44 86l-12 8M84 58l12-6M86 72h14M84 86l12 8"
    d.stroke(legs, d.silver(), w)
    d.stroke("M58 34l-6-8M70 34l6-8", d.silver(), w)
    head = cpath(64, 42, 12)
    solid(d, head, d.key())
    d.halo(64, 74, 32, "green", .45)
    body = "M64 50c14 0 22 12 22 26s-8 24-22 24-22-10-22-24 8-26 22-26z"
    solid(d, body, d.lit("green"))
    d.stroke("M64 54v44", d.deep("green", .55), w - .5)
    if not small:
        for x, y in ((55, 68), (73, 68), (56, 84), (72, 84)):
            circle(d, x, y, 3, d.deep("green", .45))


@app("yakuake", ["org.kde.yakuake", "yakuake"])
def yakuake(d, small):
    d.path(rr(20, 24, 88, 6, 3), d.silver())
    glass = "M24 28h80v44a10 10 0 0 1-10 10H34a10 10 0 0 1-10-10z"
    d.path(glass, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (glass, d.m["screen_line"]))
    d.halo(48, 54, 26, "green", .45)
    w = 8.5 if small else 7
    d.stroke("M40 44l11 10-11 10", d.lit("green"), w)
    d.path(rr(58, 60, 22 if small else 24, w, w / 2), d.light("green", .18))
    tab = "M52 82h24v8a8 8 0 0 1-8 8h-8a8 8 0 0 1-8-8z"
    solid(d, tab, d.silver(), top=False)
    d.stroke("M59 88l5 4 5-4", d.m["rib"], 3)


@app("sweeper", ["org.kde.sweeper", "sweeper"])
def sweeper(d, small):
    d.add('<g transform="rotate(35 64 64)">')
    d.path(rr(60, 14, 8, 56, 4), d.metal())
    d.vol(rr(60, 14, 8, 56, 4))
    band = rr(52, 64, 24, 10, 3)
    solid(d, band, d.silver())
    d.add("</g>")
    d.halo(48, 92, 30, "amber", .5)
    d.add('<g transform="rotate(35 64 64)">')
    bristles = "M53 74h22l9 34a3 3 0 0 1-3 3.6H47a3 3 0 0 1-3-3.6z"
    solid(d, bristles, d.lit("amber"))
    if not small:
        d.stroke("M58 80l-3 28M64 80v28M70 80l3 28", d.deep("amber", .3), 2)
    d.add("</g>")


@app("isoimagewriter", ["org.kde.isoimagewriter", "isoimagewriter"])
def isoimagewriter(d, small):
    plug = rr(50, 24, 28, 28, 4)
    solid(d, plug, d.silver())
    for x in (56, 68):
        d.path(rr(x, 32, 5, 6, 1.5), d.m["rib"])
    body = rr(40, 48, 48, 56, 10)
    solid(d, body, d.key())
    d.halo(64, 76, 26, "green", .55)
    solid(d, arrow(64, 58, 94, 10, 26, 14, 2), d.lit("green"))


@app("kmenuedit", ["org.kde.kmenuedit", "kmenuedit", "preferences-desktop-menu-edit"])
def kmenuedit(d, small):
    panel = rr(24, 28, 64, 72, 10)
    solid(d, panel, d.key())
    rows = (44, 64, 84) if small else (40, 54, 68, 82)
    lit_row = rows[1]
    for y in rows:
        if y == lit_row:
            continue
        d.path(rr(32, y - 4, 8, 8, 2.5), d.m["muted_ink"])
        d.path(rr(44, y - 2.5, 32, 5, 2.5), d.m["muted_ink"])
    d.halo(56, lit_row, 28, "green", .45)
    row = rr(28, lit_row - 7, 56, 14, 5)
    solid(d, row, d.lit("green"))
    d.path(rr(33, lit_row - 4, 8, 8, 2.5), d.deep("green", .5))
    d.add('<g transform="translate(84 80) rotate(45)">')
    d.add('<path d="M-6 -22h12v34l-6 10-6-10z" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % d.m["frame_bottom"])
    pen = "M-6 -22h12v34l-6 10-6-10z"
    d.path(pen, d.silver())
    d.path("M-6 -22h12v-2a4 4 0 0 0-4-4h-4a4 4 0 0 0-4 4z", d.m["stone"])
    d.path("M-2.6 16.2L0 20.5l2.6-4.3z", d.m["rib"])
    d.add("</g>")


@app("khelpcenter", ["org.kde.khelpcenter", "khelpcenter", "help-browser", "system-help"])
def khelpcenter(d, small):
    d.halo(64, 64, 50, "red", .2)
    inner = 22 if not small else 20
    ring = "M64 24a40 40 0 1 0 0 80 40 40 0 1 0 0-80zm0 %ga%g %g 0 1 1 0 %g %g %g 0 1 1 0-%gz" % (
        40 - inner, inner, inner, 2 * inner, inner, inner, 2 * inner)
    d.sheet(ring)
    for a in (45, 135, 225, 315):
        d.path(sector(64, 64, inner, 40, a - 22, a + 22), d.lit("red"))
    d.vol(ring)

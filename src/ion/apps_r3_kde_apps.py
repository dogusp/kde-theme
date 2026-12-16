"""Ion app icons, round 3: more of KDE's applications: browsing, files, music, video, notes, time, money.

Each lights in its family's ion as the other apps_kde_* files do: the internet and files blue, music
amber, video red, time and PIM blue, money green (what grows), attention red. Keylines and the
one-ion rule as in core.py.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, lines, poly, sector, solid, window


# --- the web and files

@app("falkon", ["org.kde.falkon", "falkon", "qupzilla"])
def falkon(d, small):
    """Falkon: a falcon's wing swept over the globe"""
    g = cpath(58, 70, 30)
    solid(d, g, d.key())
    if not small:
        d.add('<path d="M28 70h60M58 40c-10 8-14 18-14 30s4 22 14 30M58 40c10 8 14 18 14 30s-4 22-14 30" fill="none" '
              'stroke="%s" stroke-opacity=".5" stroke-width="2.5"/>' % d.m["rib"])
    d.halo(80, 44, 34, "blue", .5)
    wing = "M44 62C54 40 76 26 104 24c-6 10-14 17-24 22 8 0 14-1 20-4-6 10-16 16-28 18 4 2 9 2 14 1-8 7-20 9-30 7-4 0-8-2-12-6z"
    solid(d, wing, d.lit("blue"))


@app("konqueror", ["konqueror"])
def konqueror(d, small):
    """Konqueror: the window that browses files and the web alike, the globe in it"""
    x, y, w, h = window(d, 24, 28, 80, 72, d.key(), bar_h=14 if small else 12)
    if not small:
        lines(d, 32, (50, 60, 70), (16, 22, 12), 4.5)
    d.halo(76, 76, 26, "blue", .55)
    r = 22 if small else 18
    cx, cy = (64, 70) if small else (76, 74)
    solid(d, cpath(cx, cy, r), d.lit("blue"))
    ink = d.deep("blue", .55)
    k = r / 18
    d.add('<path d="M%g %gh%gM%g %gc%g %g %g %g %g %gM%g %gc%g %g %g %g %g %g" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>'
          % (cx - r + 2, cy, 2 * r - 4, cx, cy - r + 1, -7 * k, 5 * k, -7 * k, 2 * r * .9 - 5 * k, 0, 2 * r - 2,
             cx, cy - r + 1, 7 * k, 5 * k, 7 * k, 2 * r * .9 - 5 * k, 0, 2 * r - 2, ink, 3.5 if small else 2.5))


@app("krusader", ["krusader_user", "krusader_root"])
def krusader(d, small):
    """Krusader: the twin-panel commander, one row picked in the left panel"""
    body = rr(24, 28, 80, 72, 10)
    solid(d, body, d.key())
    for x in (30, 66):
        d.sheet(rr(x, 40, 32, 54, 4))
    rows = (54, 70, 84) if small else (48, 56, 64, 72, 80, 88)
    h = 7 if small else 4.5
    for x in (30, 66):
        for y in rows:
            d.path(rr(x + 5, y - h / 2, 18 if (y // 8) % 2 else 22, h, h / 2), d.m["text_line"])
    sel = rows[0] if small else rows[2]
    d.halo(46, sel, 22, "blue", .55)
    solid(d, rr(28, sel - (h + 6) / 2, 36, h + 6, (h + 6) / 2), d.lit("blue"))
    if small:
        d.path(rr(40, 32, 16, 3, 1.5), d.m["silver_top"])


@app("smb4k", ["smb4k"])
def smb4k(d, small):
    """SMB4K: a shared folder on the network, the link under it lit"""
    d.path("M32 28h16c2 0 3.6.8 4.6 2.2L56 34h36a4 4 0 0 1 4 4v8H28V32a4 4 0 0 1 4-4z", d.metal())
    front = "M28 46a4 4 0 0 1 4-4h60a4 4 0 0 1 4 4v24a6 6 0 0 1-6 6H34a6 6 0 0 1-6-6z"
    solid(d, front, d.key())
    d.path(rr(60, 76, 8, 12, 1), d.metal())
    d.halo(64, 92, 26, "blue", .55)
    solid(d, rr(24, 86, 80, 12, 6), d.lit("blue"))
    for x in ((40, 88) if small else (36, 64, 92)):
        circle(d, x, 92, 3.5 if small else 3, d.deep("blue", .6))


# --- music and video

@app("amarok", ["org.kde.amarok", "amarok"])
def amarok(d, small):
    """Amarok: its wolf, the head seen from the front, cut in facets"""
    d.halo(64, 64, 46, "blue", .45)
    head = poly([(30, 24), (52, 42), (76, 42), (98, 24), (102, 62), (84, 86), (64, 104), (44, 86), (26, 62)], 3)
    solid(d, head, d.lit("blue"))
    # the lower face in shade: the facets that make it a wolf and not a cat
    d.path(poly([(26, 62), (52, 70), (64, 104), (44, 86)], 2), d.deep("blue", .3), ' fill-opacity=".55"')
    d.path(poly([(102, 62), (76, 70), (64, 104), (84, 86)], 2), d.deep("blue", .45), ' fill-opacity=".55"')
    if not small:
        d.path(poly([(36, 32), (50, 44), (40, 52)], 1.5), d.deep("blue", .35), ' fill-opacity=".6"')
        d.path(poly([(92, 32), (78, 44), (88, 52)], 1.5), d.deep("blue", .35), ' fill-opacity=".6"')
    eye = d.m["paper_top"]
    d.path(poly([(42, 60), (56, 62), (52, 67)], 1), eye)
    d.path(poly([(86, 60), (72, 62), (76, 67)], 1), eye)
    d.path(poly([(56, 90), (72, 90), (64, 100)], 2), d.screen())


@app("juk", ["org.kde.juk", "juk"])
def juk(d, small):
    """JuK: the jukebox, its arch lit"""
    cab = "M28 104V60a36 36 0 0 1 72 0v44z"
    solid(d, cab, d.key())
    d.halo(64, 58, 30, "amber", .55)
    arch = "M38 72V60a26 26 0 0 1 52 0v12z"
    solid(d, arch, d.lit("amber"))
    if not small:
        for x in (48, 56, 64, 72, 80):
            d.path(rr(x - 1.5, 44 if x == 64 else 48 if x in (56, 72) else 54, 3, 18, 1.5), d.deep("amber", .5))
    grille = (82, 90, 98) if not small else (84, 94)
    for y in grille:
        d.path(rr(40, y - 2, 48, 4 if not small else 5, 2), d.m["rib"])


@app("k3b", ["k3b"])
def k3b(d, small):
    """K3b: burning a disc, the flame at its rim"""
    disc = cpath(58, 58, 34)
    d.path(disc, d.silver())
    if not small:
        d.add('<circle cx="58" cy="58" r="24" fill="none" stroke="%s" stroke-opacity=".35" stroke-width="1.5"/>' % d.m["frame_line"])
        d.path(sector(58, 58, 12, 33, 300, 340), d.m["paper_top"], ' fill-opacity=".5"')
    d.vol(disc)
    circle(d, 58, 58, 11, d.m["key_bottom"])
    circle(d, 58, 58, 5, d.m["frame_bottom"])
    d.halo(84, 78, 30, "red", .55)
    flame = "M64 20c6 10 20 18 20 34a20 20 0 0 1-40 0c0-8 3.6-13.6 9-18 0 7 3 11 7 12-2.4-10 .6-20 4-28z"
    d.add('<g transform="translate(84 74) scale(.95) translate(-64 -50)">')
    solid(d, flame, d.lit("red"))
    d.add("</g>")


@app("kaffeine", ["kaffeine"])
def kaffeine(d, small):
    """Kaffeine: a cup of coffee and a film, the play mark on the cup"""
    if not small:
        d.stroke("M50 28c-4 5 4 7 0 12M64 26c-4 5 4 7 0 12", d.silver(), 3.5, ' stroke-opacity=".6"')
    d.stroke("M88 56h4a12 12 0 0 1 0 24h-6", d.silver(), 8 if small else 6.5)
    cup = "M28 46h64v34a20 20 0 0 1-20 20H48a20 20 0 0 1-20-20z"
    d.sheet(cup)
    d.vol(cup, top=False)
    d.halo(60, 70, 24, "red", .55)
    play = poly([(52, 58), (72, 70), (52, 82)], 3) if not small else poly([(50, 56), (74, 70), (50, 84)], 3)
    solid(d, play, d.lit("red"))


@app("kwave", ["kwave"])
def kwave(d, small):
    """Kwave: a sound's wave on the glass, the selected part lit"""
    glass = rr(24, 32, 80, 64, 10)
    d.path(glass, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (glass, d.m["screen_line"]))
    hs = (8, 16, 26, 18, 30, 22, 12, 6) if not small else (10, 24, 34, 20, 10)
    w = 6 if not small else 8
    gap = (64 - len(hs) * w) / (len(hs) - 1)
    lo, hi = (3, 5) if not small else (1, 3)
    d.halo(64, 64, 30, "amber", .45)
    for i, hgt in enumerate(hs):
        x = 32 + i * (w + gap)
        lit = lo <= i <= hi
        d.path(rr(x, 64 - hgt, w, 2 * hgt, w / 2), d.lit("amber") if lit else d.m["muted_ink"])


# --- notes, time, money

@app("knotes", ["knotes"])
def knotes(d, small):
    """KNotes: a sticky note, its corner turned up"""
    d.halo(60, 60, 44, "amber", .35)
    note = "M28 32a4 4 0 0 1 4-4h64a4 4 0 0 1 4 4v48l-20 20H32a4 4 0 0 1-4-4z"
    solid(d, note, d.lit("amber"))
    d.path("M100 80H84a4 4 0 0 0-4 4v16z", d.deep("amber", .35))
    ink = d.deep("amber", .55)
    if small:
        lines(d, 38, (44, 60), (44, 32), 7, ink)
    else:
        lines(d, 38, (42, 54, 66, 78), (48, 40, 46, 28), 5, ink)


@app("kalarm", ["kalarm"])
def kalarm(d, small):
    """KAlarm: the alarm clock, its bells ringing"""
    d.stroke("M44 96l-6 6M84 96l6 6", d.silver(), 6 if small else 5)
    d.halo(64, 66, 40, "red", .35)
    for cx, rot in ((38, -30), (90, 30)):
        d.add('<g transform="rotate(%d %d 38)">' % (rot, cx))
        solid(d, "M%d 28a12 12 0 0 1 12 12H%dA12 12 0 0 1 %d 28z" % (cx, cx - 12, cx), d.lit("red"))
        d.add("</g>")
    face = cpath(64, 68, 32)
    solid(d, face, d.key())
    circle(d, 64, 68, 25, d.m["paper_top"])
    d.stroke("M64 68V52M64 68l10 6", d.m["key_bottom"], 5 if small else 4)
    circle(d, 64, 68, 3, d.m["key_bottom"])


@app("ktimetracker", ["org.kde.ktimetracker", "ktimetracker"])
def ktimetracker(d, small):
    """KTimeTracker: the task list, a stopwatch on it running"""
    page = rr(24, 24, 60, 76, 8)
    d.sheet(page)
    d.vol(page, top=False)
    rows = (36, 52) if small else (36, 46, 56, 66)
    for y in rows:
        circle(d, 34, y, 3.5 if small else 3, d.m["stone"])
        d.path(rr(42, y - (3.5 if small else 2.5), 32 if y % 20 else 26, 7 if small else 5, 2.5), d.m["text_line"])
    d.halo(80, 78, 26, "blue", .55)
    d.path(rr(76, 48, 8, 8, 2), d.silver())
    solid(d, cpath(80, 78, 22), d.lit("blue"))
    circle(d, 80, 78, 15, d.m["paper_top"])
    d.stroke("M80 78V68", d.deep("blue", .5), 4.5 if small else 3.5)


@app("kronometer", ["org.kde.kronometer", "kronometer"])
def kronometer(d, small):
    """Kronometer: the stopwatch, the time run so far lit"""
    d.path(rr(56, 22, 16, 9, 3), d.silver())
    d.path(rr(61, 28, 6, 8, 1), d.metal())
    d.stroke("M90 40l6-6", d.silver(), 7 if small else 6)
    body = cpath(64, 70, 34)
    solid(d, body, d.key())
    circle(d, 64, 70, 27, d.m["paper_top"])
    d.halo(76, 60, 26, "green", .45)
    solid(d, sector(64, 70, 0, 27, 0, 120), d.lit("green"), top=False)
    if not small:
        for a in range(0, 360, 30):
            import math
            t = math.radians(a)
            d.path(rr(64 + 22 * math.sin(t) - 1.2, 70 - 22 * math.cos(t) - 1.2, 2.4, 2.4, 1.2), d.m["stone"])
    circle(d, 64, 70, 4, d.m["key_bottom"])


@app("kmymoney", ["kmymoney"])
def kmymoney(d, small):
    """KMyMoney: a banknote and the coins beside it"""
    d.halo(56, 56, 40, "green", .38)
    note = rr(24, 32, 64, 44, 7)
    solid(d, note, d.lit("green"))
    ink = d.deep("green", .55)
    circle(d, 56, 54, 10 if small else 9, ink)
    if not small:
        d.add('<path d="%s" fill="none" stroke="%s" stroke-width="2"/>' % (rr(30, 38, 52, 32, 4), ink))
    for y in (92, 84, 76):
        coin = "M68 %dc0-4 7-7 16-7s16 3 16 7v4c0 4-7 7-16 7s-16-3-16-7z" % y
        solid(d, coin, d.silver(), top=(y == 76))
    d.add('<ellipse cx="84" cy="76" rx="16" ry="7" fill="%s"/>' % d.m["silver_top"])
    if not small:
        d.add('<ellipse cx="84" cy="76" rx="10" ry="4" fill="none" stroke="%s" stroke-opacity=".5" stroke-width="1.5"/>' % d.m["frame_line"])


@app("skrooge", ["org.kde.skrooge", "skrooge", "skrooge-black"])
def skrooge(d, small):
    """Skrooge: the accounts as bars, the trend over them rising"""
    bars = ((28, 70), (50, 58), (72, 76), (94, 50)) if not small else ((28, 68), (56, 56), (84, 76))
    w = 16 if not small else 20
    for x, top in bars:
        solid(d, rr(x - (0 if not small else 2), top + 10, w if x < 94 else 10, 104 - top - 10, 3), d.key(), top=False)
    d.halo(70, 52, 34, "green", .45)
    d.stroke("M28 76l24-18 18 10 30-30" if not small else "M28 78l26-20 18 10 28-28", d.lit("green"), 9 if small else 7)
    d.path(poly([(86, 34), (104, 32), (102, 50)], 2.5), d.lit("green"))


@app("akonadi", ["akonadi"])
def akonadi(d, small):
    """Akonadi: the store under mail, calendar and contacts: a database holding a letter"""
    body = "M28 40v48c0 7 16 12 36 12s36-5 36-12V40"
    solid(d, body + "z", d.key(), top=False)
    if not small:
        for y in (56, 72):
            d.stroke("M28 %dc0 7 16 12 36 12s36-5 36-12" % y, d.m["frame_bottom"], 2.5)
    d.add('<ellipse cx="64" cy="40" rx="36" ry="12" fill="%s"/>' % d.metal())
    d.halo(64, 46, 30, "blue", .55)
    env = rr(44, 22, 40, 28, 4)
    solid(d, env, d.lit("blue"))
    d.stroke("M47 26l17 12 17-12", d.deep("blue", .55), 4.5 if small else 3.5)

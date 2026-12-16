"""Ion app icons: KDE's mail, calendar, contacts, chat, feeds and remote apps (the blue family).

Communication lights in blue; a feed keeps its amber and transfers their green, so they read apart
from mail and chat. Keylines and the one-ion rule as in core.py.
"""

from core import app, rr
from apps_kde_parts import arrow, bubble, circle, cpath, lines, monitor, solid


@app("kmail", ["org.kde.kmail2", "org.kde.kmail", "kmail", "mail-client", "internet-mail"])
def kmail(d, small):
    d.halo(64, 74, 46, "blue", .36)
    d.path(rr(24, 44, 80, 52, 8), d.deep("blue"))
    letter = rr(34, 28, 60, 52, 4)
    d.sheet(letter)
    if not small:
        lines(d, 42, (36, 45, 54), (30, 44, 36), 4.5)
    front = ("M24 56.6c0-2.9 3.2-4.7 5.7-3.2L64 74l34.3-20.6c2.5-1.5 5.7.3 5.7 3.2V88a8 8 0 0 1-8 8H32a8 8 0 0 1-8-8z")
    solid(d, front, d.lit("blue"))


@app("kontact", ["org.kde.kontact", "kontact"])
def kontact(d, small):
    tiles = [(28, 28), (66, 28), (28, 66), (66, 66)]
    d.halo(45, 45, 34, "blue", .5)
    for i, (x, y) in enumerate(tiles):
        t = rr(x, y, 34, 34, 8)
        solid(d, t, d.lit("blue") if i == 0 else d.key())
    w = 5.5 if small else 4.5
    # mail: an envelope's fold on the lit tile
    d.stroke("M36 39l9 7 9-7", d.deep("blue", .6), w)
    d.path(rr(35.5, 37, 19, 16, 3), "none", ' stroke="%s" stroke-width="%s"' % (d.deep("blue", .6), w * .8))
    # calendar: a page with its top band
    d.path(rr(74, 36, 18, 18, 3), d.paper())
    d.path("M77 36h12a3 3 0 0 1 3 3v3H74v-3a3 3 0 0 1 3-3z", d.m["stone"])
    # contact: a head and shoulders
    circle(d, 45, 78, 4.5 if small else 4, d.paper())
    d.path("M37 92a8 6 0 0 1 16 0z" if not small else "M36.5 93a8.5 7 0 0 1 17 0z", d.paper())
    # notes: lines
    for y, ww in ((76, 18), (83, 14), (90, 18)) if not small else ((77, 18), (87, 14)):
        d.path(rr(74, y - 1.75, ww, 3.5 if not small else 5, 1.75), d.paper())


@app("korganizer", ["org.kde.korganizer", "korganizer", "office-calendar", "korgac", "korg-todo"])
def korganizer(d, small):
    page = rr(28, 32, 72, 68, 8)
    d.sheet(page)
    d.halo(64, 38, 40, "blue", .4)
    head = "M36 32h56a8 8 0 0 1 8 8v12H28V40a8 8 0 0 1 8-8z"
    solid(d, head, d.lit("blue"))
    for x in (46, 82):
        d.path(rr(x - 3, 24, 6, 16, 3), d.silver())
    if small:
        cells = [(x, y) for y in (62, 80) for x in (36, 56, 76)]
        s, today = 16, (56, 80)
    else:
        cells = [(x, y) for y in (60, 73, 86) for x in (36, 52, 68, 84)]
        s, today = 9, (68, 73)
    for c in cells:
        d.path(rr(c[0], c[1], s, s if small else 9, 2.5), d.deep("blue", .1) if c == today else d.m["text_line"])
    d.vol(page, top=False)


@app("kaddressbook", ["org.kde.kaddressbook", "kaddressbook", "office-address-book"])
def kaddressbook(d, small):
    card = rr(36, 24, 60, 80, 8)
    d.sheet(card)
    d.vol(card, top=False)
    d.halo(66, 52, 30, "blue", .5)
    head = cpath(66, 46, 11 if small else 10)
    solid(d, head, d.lit("blue"))
    body = "M46 76a20 16 0 0 1 40 0v2H46z" if small else "M48 74a18 14 0 0 1 36 0v2H48z"
    solid(d, body, d.lit("blue"))
    if not small:
        lines(d, 50, (84, 92), (32, 22), 4)
    for y in ((40, 64, 88) if small else (36, 52, 68, 84)):
        d.path(rr(30, y - 3, 12, 6, 3), d.silver())


@app("akregator", ["org.kde.akregator", "akregator"])
def akregator(d, small):
    page = rr(40, 24, 64, 76, 8)
    d.sheet(page)
    d.vol(page, top=False)
    d.path(rr(48, 32, 48, 12 if not small else 14, 3), d.m["stone"])
    if not small:
        lines(d, 76, (54, 63, 72), (20, 20, 14), 4.5)
    d.halo(46, 82, 30, "amber", .5)
    badge = rr(24, 60, 44, 44, 11)
    solid(d, badge, d.lit("amber"))
    ink = d.deep("amber", .62)
    if small:
        d.stroke("M35 75a17 17 0 0 1 17 17", ink, 7.5)
        circle(d, 37, 90, 5.5, ink)
    else:
        d.stroke("M35 71a22 22 0 0 1 22 22", ink, 5.5)
        d.stroke("M35 82a11 11 0 0 1 11 11", ink, 5.5)
        circle(d, 36.5, 91.5, 4, ink)


@app("neochat", ["org.kde.neochat", "neochat"])
def neochat(d, small):
    d.halo(64, 60, 44, "blue", .4)
    b = bubble(24, 32, 80, 54, 16)
    solid(d, b, d.lit("blue"))
    for x in (46, 64, 82):
        circle(d, x, 59, 6 if small else 5, d.deep("blue", .55))


@app("konversation", ["org.kde.konversation", "konversation"])
def konversation(d, small):
    d.halo(76, 46, 34, "blue", .45)
    back = bubble(48, 28, 56, 40, 12, "right")
    solid(d, back, d.lit("blue"))
    front = bubble(24, 52, 56, 38, 12)
    d.sheet(front)
    d.vol(front, top=False)
    if small:
        lines(d, 34, (64, 74), (34, 24), 6)
    else:
        lines(d, 34, (62, 70, 78), (36, 28, 32), 4.5)


@app("kdeconnect", ["org.kde.kdeconnect", "org.kde.kdeconnect.app", "kdeconnect", "preferences-kde-connect"])
def kdeconnect(d, small):
    lid = rr(24, 36, 56, 40, 6)
    solid(d, lid, d.key())
    d.path(rr(28, 40, 48, 32, 3), d.screen())
    base = "M24 78h60v2a4 4 0 0 1-4 4H28a4 4 0 0 1-4-4z"
    solid(d, base, d.silver(), top=False)
    d.halo(84, 66, 30, "blue", .5)
    phone = rr(68, 32, 36, 64, 8)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (phone, d.m["frame_bottom"]))
    solid(d, phone, d.key())
    glass = rr(71, 36, 30, 56, 5)
    d.path(glass, d.lit("blue"))
    d.vol(glass)
    if not small:
        d.path(rr(80, 86, 12, 2.5, 1.25), d.deep("blue", .55))


@app("krdc", ["org.kde.krdc", "krdc", "preferences-system-network-remote"])
def krdc(d, small):
    gx, gy, gw, gh = monitor(d, small=small)
    d.halo(64, 56, 36, "blue", .45)
    glass = rr(gx, gy, gw, gh, 4.5)
    d.path(glass, d.lit("blue"))
    d.vol(glass)
    if not small:
        d.path(rr(gx + 6, gy + 6, 30, 20, 3), d.deep("blue", .25))
        d.path(rr(gx + 6, gy + 6, 30, 5, 2.5), d.deep("blue", .4))
    pointer = "M60 42v28l7.5-7 5 11.5 5.5-2.5-5-11 10.5-.5z"
    if small:
        pointer = "M58 38v32l8.5-8 5.5 12.5 6.5-3-5.5-12 11.5-.5z"
    d.path(pointer, d.paper(), ' stroke="%s" stroke-width="2.5" stroke-linejoin="round"' % d.deep("blue", .6))


@app("krfb", ["org.kde.krfb", "krfb"])
def krfb(d, small):
    gx, gy, gw, gh = monitor(d, small=small)
    d.halo(64, 66, 34, "blue", .55)
    lit = d.lit("blue")
    w = 7 if small else 5.5
    if small:
        d.stroke("M50 56a19 19 0 0 1 28 0", lit, w)
    else:
        d.stroke("M44 50a28 28 0 0 1 40 0", lit, w)
        d.stroke("M52 60a16 16 0 0 1 24 0", lit, w)
    circle(d, 64, 70, 6 if small else 5, d.light("blue", .35))


@app("ktorrent", ["org.kde.ktorrent", "ktorrent"])
def ktorrent(d, small):
    d.halo(48, 64, 36, "green", .45)
    solid(d, arrow(48, 28, 96, 14, 34, 22), d.lit("green"))
    solid(d, arrow(82, 100, 32, 14, 34, 22), d.silver())

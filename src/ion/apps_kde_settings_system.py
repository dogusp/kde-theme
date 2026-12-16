"""Ion app icons: System Settings, security and people (amber), the system (green), notifications (red).

The colour of each area is listed in apps_kde_settings_look.py. Keylines and the one-ion rule as in
core.py.
"""

from core import app, rr
from apps_kde_parts import bubble, circle, cpath, eo, gear, lens, lines, monitor, poly, ring, sector, solid, window

G = "settings"

SHIELD = "M64 22l34 12v26c0 22-14 38-34 46-20-8-34-24-34-46V34z"


# --- security, privacy and people (amber) --------------------------------------------------------

@app("pref-security", ["preferences-security", "preferences-security-apparmor"], G)
def security(d, small):
    """security: a lit shield with a check"""
    d.halo(64, 62, 46, "amber", .38)
    solid(d, SHIELD, d.lit("amber"))
    d.stroke("M49 63l10 10 21-22", d.deep("amber", .62), 9 if small else 7.5)


@app("pref-adblock", ["preferences-web-browser-adblock"], G)
def adblock(d, small):
    """blocking: the shield, barred"""
    d.halo(64, 62, 46, "amber", .38)
    solid(d, SHIELD, d.lit("amber"))
    d.stroke("M48 62h32", d.deep("amber", .62), 10 if small else 8.5)


@app("pref-lock", ["preferences-desktop-user-password", "preferences-desktop-screensaver", "preferences-web-browser-ssl"], G)
def lock(d, small):
    """screen locking: the padlock"""
    d.stroke("M46 56V44a18 18 0 0 1 36 0v12", d.silver(), 10 if small else 9)
    d.halo(64, 80, 36, "amber", .45)
    body = rr(32, 54, 64, 50, 11)
    solid(d, body, d.lit("amber"))
    ink = d.deep("amber", .62)
    circle(d, 64, 74, 7 if small else 6.5, ink)
    d.path(rr(61, 76, 6, 14, 3), ink)


@app("pref-firewall", ["preferences-security-firewall", "preferences-system-firewall"], G)
def firewall(d, small):
    """the firewall: a wall with a lit flame over it"""
    d.halo(64, 44, 30, "amber", .55)
    flame = "M64 20c6 10 20 18 20 34a20 20 0 0 1-40 0c0-8 3.6-13.6 9-18 0 7 3 11 7 12-2.4-10 .6-20 4-28z"
    solid(d, flame, d.lit("amber"))
    rows = ((62, ((24, 38), (66, 38))), (82, ((24, 18), (46, 36), (86, 18)))) if small else \
        ((62, ((24, 24), (52, 24), (80, 24))), (76, ((24, 10), (38, 24), (66, 24), (94, 10))), (90, ((24, 24), (52, 24), (80, 24))))
    h = 16 if small else 11
    for y, bricks in rows:
        for x, w in bricks:
            solid(d, rr(x, y, w, h, 2.5), d.metal())


@app("pref-crypto", ["preferences-desktop-cryptography"], G)
def crypto(d, small):
    """cryptography: a lit key"""
    d.halo(46, 50, 30, "amber", .5)
    d.add('<g transform="rotate(40 64 64)">')
    shaft = "M58 59h46a4 4 0 0 1 4 4v2a4 4 0 0 1-4 4h-2v10h-10V69h-6v8H76v-8H58z"
    solid(d, shaft, d.lit("amber"))
    eo(d, ring(42, 64, 7 if small else 8, 22), d.lit("amber"))
    d.add("</g>")


@app("pref-feedback", ["preferences-desktop-feedback"], G)
def feedback(d, small):
    """user feedback: a bubble with a lit heart"""
    b = bubble(24, 26, 80, 60, 16)
    d.sheet(b)
    d.vol(b, top=False)
    d.halo(64, 56, 24, "amber", .6)
    heart = "M64 72C52 64 44 57 44 49a10 10 0 0 1 20-3 10 10 0 0 1 20 3c0 8-8 15-20 23z"
    solid(d, heart, d.lit("amber"))


def _bust(cx, top, s=1.0):
    """a person: a head and shoulders; returns (head, body) paths"""
    head = cpath(cx, top + 14 * s, 14 * s)
    body = "M%g %ga%g %g 0 0 1 %g 0v%ga%g %g 0 0 1-%g %gH%ga%g %g 0 0 1-%g-%gz" % (
        cx - 26 * s, top + 54 * s, 26 * s, 22 * s, 52 * s, 2 * s, 4 * s, 4 * s, 4 * s, 4 * s, cx - 22 * s, 4 * s, 4 * s, 4 * s, 4 * s)
    return head, body


@app("pref-users", ["preferences-system-users"], G)
def users(d, small):
    """users: two people, the front one lit"""
    h, b = _bust(82, 28, .78)
    solid(d, h, d.silver())
    solid(d, b, d.silver())
    d.halo(54, 62, 36, "amber", .45)
    h, b = _bust(54, 40)
    for p in (h, b):
        d.add('<path d="%s" fill="none" stroke="%s" stroke-width="4"/>' % (p, d.m["frame_bottom"]))
    solid(d, b, d.lit("amber"))
    solid(d, h, d.lit("amber"))


@app("pref-user", ["preferences-desktop-user"], G)
def user(d, small):
    """a user: the person on a lit disc"""
    d.halo(64, 64, 50, "amber", .35)
    solid(d, cpath(64, 64, 40), d.lit("amber"))
    ink = d.deep("amber", .62)
    circle(d, 64, 52, 13 if small else 12, ink)
    d.path("M40 92a24 22 0 0 1 48 0 40 40 0 0 1-48 0z", ink)


@app("pref-login", ["preferences-system-login"], G)
def login(d, small):
    """the login screen: a person and a password field on a display"""
    gx, gy, gw, gh = monitor(d, small=small)
    d.path(rr(gx, gy, gw, gh, 4.5), d.screen())
    d.halo(64, 48, 22, "amber", .6)
    solid(d, cpath(64, 48, 10 if small else 9), d.lit("amber"))
    d.path(rr(44, 64, 40, 9 if small else 8, 4), d.m["key_top"])
    if not small:
        for x in (52, 58, 64, 70, 76):
            circle(d, x, 68, 1.6, d.m["paper_top"])


@app("pref-cookies", ["preferences-web-browser-cookies"], G)
def cookies(d, small):
    """cookies: a lit cookie, a bite gone"""
    d.halo(64, 64, 50, "amber", .35)
    c = "M104 64A40 40 0 1 1 74 25.3a10 10 0 0 0 13 13 10 10 0 0 0 14.6 12.3A40 40 0 0 1 104 64z"
    solid(d, c, d.lit("amber"))
    ink = d.deep("amber", .55)
    for x, y, r in (((48, 50, 6), (66, 76, 6.5), (44, 78, 4.5), (80, 58, 4.5)) if not small else ((48, 52, 7), (68, 76, 7))):
        circle(d, x, y, r, ink)


@app("pref-identification", ["preferences-web-browser-identification"], G)
def identification(d, small):
    """browser identification: an ID card"""
    card = rr(24, 32, 80, 64, 9)
    d.sheet(card)
    d.vol(card, top=False)
    d.halo(46, 60, 22, "amber", .6)
    d.path(rr(32, 42, 28, 36, 5), d.lit("amber"))
    h, b = _bust(46, 48, .42)
    ink = d.deep("amber", .55)
    d.path(h, ink)
    d.path(b, ink)
    lines(d, 66, (48, 60, 72) if not small else (52, 68), (28, 22, 26) if not small else (28, 22), 5 if not small else 7)


@app("pref-cache", ["preferences-web-browser-cache"], G)
def cache(d, small):
    """the cache: a stack of lit disks"""
    d.halo(64, 52, 40, "amber", .4)
    for i, y in enumerate((80, 62, 44)):
        side = "M28 %gv14a36 10 0 0 0 72 0V%gz" % (y, y)
        solid(d, side, d.deep("amber", .3) if i < 2 else d.lit("amber"), top=False)
    d.add('<ellipse cx="64" cy="44" rx="36" ry="10" fill="%s"/>' % d.light("amber", .35))


# --- the system (green) ---------------------------------------------------------------------------

@app("pref-power", ["preferences-system-power-management"], G)
def power(d, small):
    """power management: the battery, charged"""
    shell = rr(24, 40, 72, 48, 11)
    solid(d, shell, d.silver())
    d.path(rr(98, 54, 8, 20, 3), d.silver())
    d.well(rr(30, 46, 60, 36, 6))
    d.halo(50, 64, 30, "green", .55)
    solid(d, rr(34, 50, 40, 28, 4), d.lit("green"))


@app("pref-time", ["preferences-system-time"], G)
def time(d, small):
    """date and time: a clock with a lit rim"""
    d.halo(64, 64, 52, "green", .35)
    eo(d, ring(64, 64, 31, 40), d.lit("green"))
    face = cpath(64, 64, 31)
    d.sheet(face)
    ink = d.m["ink"] if d.porc else d.m["key_bottom"]
    w = 6 if small else 5
    d.stroke("M64 64V44M64 64l13 8", ink, w)
    circle(d, 64, 64, 4, ink)
    if not small:
        for x, y in ((64, 38), (90, 64), (64, 90), (38, 64)):
            circle(d, x, y, 2, d.m["text_line"])


@app("pref-locale", ["preferences-desktop-locale"], G)
def locale(d, small):
    """region and language: a flag on a pole"""
    d.path(rr(30, 24, 7, 80, 3.5), d.silver())
    d.halo(66, 46, 36, "green", .45)
    flag = "M37 28c12-6 22-6 32 0s20 6 32 0v40c-12 6-22 6-32 0s-20-6-32 0z"
    solid(d, flag, d.lit("green"))
    if not small:
        d.stroke("M44 40c8-3 15-3 22 1", d.light("green", .45), 3)


@app("pref-services", ["preferences-system-session-services", "preferences-system-services"], G)
def services(d, small):
    """background services: two gears, the small one lit"""
    eo(d, gear(50, 72, 30, 23, 10, 9), d.silver())
    d.halo(86, 42, 24, "green", .6)
    eo(d, gear(86, 42, 19, 14, 8, 5.5), d.lit("green"))


@app("pref-startup", ["preferences-system-startup"], G)
def startup(d, small):
    """autostart: the power sign on a lit disc"""
    d.halo(64, 64, 52, "green", .35)
    solid(d, cpath(64, 64, 40), d.lit("green"))
    ink = d.deep("green", .62)
    w = 9 if small else 7.5
    d.stroke("M50 48a21 21 0 1 0 28 0", ink, w)
    d.stroke("M64 40v24", ink, w)


@app("pref-default-apps", ["preferences-desktop-default-applications"], G)
def default_apps(d, small):
    """default applications: an app's tile, a lit check on it"""
    tile = rr(24, 24, 64, 64, 15)
    solid(d, tile, d.silver())
    d.path(rr(38, 38, 36, 36, 9), d.key())
    d.add('<circle cx="84" cy="84" r="25" fill="%s"/>' % d.m["frame_bottom"])
    d.halo(84, 84, 26, "green", .5)
    solid(d, cpath(84, 84, 21), d.lit("green"))
    d.stroke("M74 84l7 7 13-14", d.deep("green", .62), 6 if small else 5)


@app("pref-filetypes", ["preferences-desktop-filetype-association"], G)
def filetypes(d, small):
    """file associations: a document and its lit link"""
    page = "M28 32a8 8 0 0 1 8-8h26l18 18v52a8 8 0 0 1-8 8H36a8 8 0 0 1-8-8z"
    d.sheet(page)
    d.path("M62 24v10a8 8 0 0 0 8 8h10z", d.m["fold"])
    if not small:
        lines(d, 36, (52, 61, 70), (32, 26, 20), 4)
    d.add('<circle cx="84" cy="84" r="25" fill="%s"/>' % d.m["frame_bottom"])
    d.halo(84, 84, 26, "green", .5)
    solid(d, cpath(84, 84, 21), d.lit("green"))
    ink = d.deep("green", .62)
    w = 5 if small else 4
    d.add('<g transform="rotate(-45 84 84)">')
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="%g"/>' % (rr(70, 79, 16, 10, 5), ink, w))
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="%g"/>' % (rr(82, 79, 16, 10, 5), ink, w))
    d.add("</g>")


@app("pref-search", ["preferences-system-search", "preferences-desktop-search", "plasma-search"], G)
def search(d, small):
    """search: the magnifier"""
    lens(d, 54, 54, 30, small)


@app("pref-windows", ["preferences-system-windows", "preferences-system-windows-behavior", "preferences-system-windows-actions",
                      "preferences-system-windows-move"], G)
def windows(d, small):
    """window management: two windows, the front one's title bar lit"""
    window(d, 24, 24, 56, 48, d.m["stone"], 12 if small else 10, 7, d.key())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (rr(44, 48, 60, 56, 8), d.m["frame_bottom"]))
    d.halo(74, 54, 30, "green", .55)
    window(d, 44, 48, 60, 56, d.lit("green"), 16 if small else 13, 8)
    if not small:
        lines(d, 52, (72, 81, 90), (36, 28, 32), 4)


@app("pref-virtual", ["preferences-desktop-virtual"], G)
def virtual(d, small):
    """virtual desktops: four screens, one lit"""
    for x, y in ((24, 32), (68, 32), (24, 68), (68, 68)):
        p = rr(x, y, 36, 28, 6)
        if (x, y) == (68, 32):
            d.halo(86, 46, 26, "green", .55)
            solid(d, p, d.lit("green"))
        else:
            d.well(p)


@app("pref-tabbox", ["preferences-system-tabbox"], G)
def tabbox(d, small):
    """the task switcher: three windows in a row, the chosen one ringed"""
    for x in (22, 90):
        d.path(rr(x, 46, 16, 36, 4), d.key())
    d.halo(64, 64, 34, "green", .45)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="%g"/>' % (rr(42, 30, 44, 68, 10), d.lit("green"), 6 if small else 5))
    card = rr(48, 36, 32, 56, 5)
    d.sheet(card)
    if not small:
        d.path("M53 36h22a5 5 0 0 1 5 5v4H48v-4a5 5 0 0 1 5-5z", d.m["stone"])


@app("pref-screenedges", ["preferences-desktop-gestures-screenedges"], G)
def screenedges(d, small):
    """screen edges: a lit corner the pointer runs into"""
    glass = rr(24, 32, 80, 64, 10)
    d.path(glass, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (glass, d.m["screen_line"]))
    d.halo(96, 40, 34, "green", .6)
    corner = "M70 32h24a10 10 0 0 1 10 10v24a34 34 0 0 0-34-34z"
    solid(d, corner, d.lit("green"))
    ptr = poly([(54, 52), (78, 60), (68, 64), (76, 74), (71, 78), (63, 68), (57, 75)], 1.5)
    d.path(ptr, d.paper())


@app("pref-activities", ["preferences-desktop-activities"], G)
def activities(d, small):
    """activities: layers of desktops, the top one lit"""
    for y in (84, 68):
        solid(d, poly([(64, y - 16), (104, y), (64, y + 16), (24, y)], 5), d.key(), top=False)
    d.halo(64, 50, 34, "green", .5)
    solid(d, poly([(64, 36), (104, 52), (64, 68), (24, 52)], 5), d.lit("green"))


@app("pref-performance", ["preferences-system-performance"], G)
def performance(d, small):
    """performance: a dial, its needle up"""
    d.path(sector(64, 76, 30, 40, -100, 100), d.m["key_top"])
    d.halo(46, 56, 32, "green", .5)
    solid(d, sector(64, 76, 30, 40, -100, 20), d.lit("green"))
    d.add('<g transform="rotate(20 64 76)">')
    solid(d, poly([(60, 76), (64, 42), (68, 76)], 2), d.silver())
    d.add("</g>")
    solid(d, cpath(64, 76, 8), d.silver())


@app("pref-smart", ["preferences-smart-status"], G)
def smart(d, small):
    """disk health: a drive with a lit pulse"""
    drive = rr(24, 36, 80, 56, 10)
    solid(d, drive, d.key())
    d.halo(64, 64, 30, "green", .55)
    d.stroke("M32 66h16l6-14 10 26 8-18 4 6h20", d.lit("green"), 7 if small else 5.5)
    if not small:
        for x in (32, 96):
            circle(d, x, 84, 2.2, d.m["rib"])


@app("pref-other", ["preferences-other"], G)
def other(d, small):
    """more: three dots, the middle one lit"""
    for x in (34, 94):
        solid(d, cpath(x, 64, 10), d.silver())
    d.halo(64, 64, 22, "green", .6)
    solid(d, cpath(64, 64, 11), d.lit("green"))


# --- notifications (red) --------------------------------------------------------------------------

@app("pref-notification", ["preferences-desktop-notification"], G)
def notification(d, small):
    """notifications: a banner with a lit badge"""
    d.path(rr(32, 70, 64, 26, 8), d.m["stone"])
    card = rr(24, 34, 72, 44, 10)
    d.sheet(card)
    d.vol(card, top=False)
    lines(d, 34, (46, 58) if not small else (48,), (40, 28) if not small else (40,), 6 if not small else 9)
    d.add('<circle cx="92" cy="36" r="17" fill="%s"/>' % d.m["frame_bottom"])
    d.halo(92, 36, 20, "red", .6)
    solid(d, cpath(92, 36, 13), d.lit("red"))


@app("pref-bell", ["preferences-desktop-notification-bell"], G)
def bell(d, small):
    """notifications: the bell"""
    d.halo(64, 60, 44, "red", .38)
    body = "M64 24c-17 0-28 13-28 30v18l-8 12v4h72v-4l-8-12V54c0-17-11-30-28-30z"
    solid(d, body, d.lit("red"))
    clap = "M54 92h20a10 10 0 0 1-20 0z"
    solid(d, clap, d.silver())

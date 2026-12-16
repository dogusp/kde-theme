"""Ion app icons: System Settings, appearance (violet) and networking and accounts (blue).

System Settings' sidebar reads by colour, like macOS's: every module is one object in the Ion frame
with one lit part, and the lit part's ion says the area:

    violet  appearance: themes, colours, fonts, icons, cursors, wallpaper, effects
    blue    networking and accounts: Wi-Fi, Bluetooth, proxy, sharing, online accounts, accessibility
    cyan    input and output devices (apps_kde_settings_devices.py)
    amber   security, privacy and people (apps_kde_settings_system.py)
    green   the system itself: power, time, region, services, search, windows, desktops
    red     what calls for attention: notifications, sound

Keylines and the one-ion rule as in core.py.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, monitor, poly, sector, solid, sparkle, window

G = "settings"


# --- appearance (violet) -------------------------------------------------------------------------

@app("pref-theme-global", ["preferences-desktop-theme-global", "preferences-desktop-theme"], G)
def theme_global(d, small):
    """appearance: a disc half silver, half lit"""
    d.halo(76, 64, 44, "violet", .4)
    disc = cpath(64, 64, 40)
    d.path(disc, d.silver())
    d.add('<g transform="rotate(30 64 64)">')
    d.path("M64 24a40 40 0 0 1 0 80z", d.lit("violet"))
    d.add("</g>")
    d.vol(disc)


@app("pref-color", ["preferences-desktop-color"], G)
def color(d, small):
    """colours: a wheel of the six ions, the violet piece lit"""
    order = ("red", "amber", "green", "cyan", "blue", "violet")
    gap = 3 if small else 2
    r0 = 16 if small else 18
    d.halo(46, 40, 30, "violet", .5)
    for i, c in enumerate(order):
        p = sector(64, 64, r0, 40, i * 60 + gap, (i + 1) * 60 - gap)
        solid(d, p, d.lit(c) if c == "violet" else d.deep(c, .15), top=c == "violet")


def _letter_a(d, small, bar):
    w = 15 if small else 13
    d.stroke("M34 100L64 28L94 100", d.silver(), w)
    d.stroke("M46 78h36", bar, w - 2 if small else w - 3)


@app("pref-font", ["preferences-desktop-font"], G)
def font(d, small):
    """fonts: a drawn capital A, its bar lit"""
    d.halo(64, 78, 30, "violet", .5)
    _letter_a(d, small, d.lit("violet"))


@app("pref-font-installer", ["preferences-desktop-font-installer"], G)
def font_installer(d, small):
    """the font installer: the A, and a lit arrow into it"""
    _letter_a(d, small, d.silver())
    d.halo(92, 84, 22, "violet", .55)
    badge = cpath(92, 84, 18 if small else 16)
    d.add('<circle cx="92" cy="84" r="%g" fill="%s"/>' % ((18 if small else 16) + 3, d.m["frame_bottom"]))
    solid(d, badge, d.lit("violet"))
    d.stroke("M92 74v18M84 85l8 8 8-8", d.deep("violet", .62), 5 if small else 4)


@app("pref-icons", ["preferences-desktop-icons"], G)
def icons(d, small):
    """icons: four shapes, one of them lit"""
    solid(d, cpath(44, 44, 16), d.silver())
    d.halo(84, 44, 24, "violet", .55)
    solid(d, rr(68, 28, 32, 32, 9), d.lit("violet"))
    solid(d, poly([(44, 69), (62, 99), (26, 99)], 4), d.silver())
    solid(d, rr(68, 68, 32, 32, 9 if small else 4), d.key())


@app("pref-cursors", ["preferences-desktop-cursors"], G)
def cursors(d, small):
    """the pointer"""
    pts = [(40, 22), (40, 96), (57, 80), (69, 105), (82, 99), (70, 74), (93, 74)]
    p = poly(pts, 3)
    d.halo(56, 62, 40, "violet", .4)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (p, d.m["frame_bottom"], 6 if small else 5))
    d.path(p, d.lit("violet"))
    d.vol(p)


@app("pref-wallpaper", ["preferences-desktop-wallpaper"], G)
def wallpaper(d, small):
    """a display and its picture"""
    gx, gy, gw, gh = monitor(d, small=small)
    glass = rr(gx, gy, gw, gh, 4.5)
    d.halo(64, 50, 34, "violet", .4)
    d.path(glass, d.lit("violet"))
    circle(d, 82, 44, 6 if small else 5, d.light("violet", .55))
    d.path("M28 64l18-12 14 10 16-14 24 18v9.5a4.5 4.5 0 0 1-4.5 4.5h-63a4.5 4.5 0 0 1-4.5-4.5z", d.deep("violet", .4))
    d.path("M28 72l20-10 16 8 14-6 22 10v1.5a4.5 4.5 0 0 1-4.5 4.5h-63a4.5 4.5 0 0 1-4.5-4.5z", d.deep("violet", .62))
    d.vol(glass)


@app("pref-plasma", ["preferences-desktop-plasma-theme", "preferences-desktop-plasma", "preferences-desktop", "plasma", "plasmashell"], G)
def plasma(d, small):
    """the desktop: a screen, the bar and the dock as one lit L, a window on it"""
    gx, gy, gw, gh = monitor(d, small=small)
    t, s, r = (9, 11, 4.5) if small else (7, 9, 4.5)
    d.halo(gx + 10, gy + 10, 30, "violet", .5)
    L = ("M%g %ga%g %g 0 0 1 %g-%gH%ga%g %g 0 0 1 %g %gV%gH%gV%gH%ga%g %g 0 0 1-%g-%gz"
         % (gx, gy + r, r, r, r, r, gx + gw - r, r, r, r, r, gy + t, gx + s, gy + gh, gx + r, r, r, r, r))
    solid(d, L, d.lit("violet"))
    if small:
        d.path(rr(gx + s + 8, gy + t + 7, 36, 20, 3), d.paper())
    else:
        win = rr(gx + s + 10, gy + t + 7, 38, 24, 3)
        d.path(win, d.paper())
        d.path("M%g %gh32a3 3 0 0 1 3 3v2h-38v-2a3 3 0 0 1 3-3z" % (gx + s + 13, gy + t + 7), d.m["stone"])


@app("pref-app-style", ["preferences-desktop-theme-applications"], G)
def app_style(d, small):
    """application style: a window of controls, the switch lit"""
    x, y, w, h = window(d, 24, 28, 80, 72, d.m["stone"], 14 if small else 12)
    d.halo(52, 60, 26, "violet", .55)
    sw = rr(34, 52, 40, 20, 10) if small else rr(34, 50, 34, 16, 8)
    solid(d, sw, d.lit("violet"))
    circle(d, 64 if small else 60, 62 if small else 58, 7 if small else 5.5, d.m["paper_top"])
    if small:
        d.path(rr(34, 80, 60, 12, 5), d.key())
    else:
        d.path(rr(34, 76, 14, 14, 4), d.key())
        d.stroke("M37.5 83l3 3 5-6", d.m["paper_top"], 2.2)
        d.path(rr(54, 77, 38, 12, 5), d.key())


@app("pref-window-deco", ["preferences-desktop-theme-windowdecorations"], G)
def window_deco(d, small):
    """window decorations: a window whose title bar is lit"""
    d.halo(64, 38, 40, "violet", .45)
    bh = 26 if small else 22
    x, y, w, h = window(d, 24, 28, 80, 72, d.lit("violet"), bh, 10)
    cy = 28 + bh / 2
    for i, cx in enumerate((92, 80, 68) if not small else (90, 74)):
        circle(d, cx, cy, 4 if not small else 5, d.deep("violet", .55) if i else d.m["paper_top"])
    if not small:
        d.path(rr(34, cy - 2.5, 20, 5, 2.5), d.deep("violet", .55))


@app("pref-splash", ["preferences-system-splash"], G)
def splash(d, small):
    """the splash screen: a dark screen, a spinner on it"""
    glass = rr(24, 32, 80, 64, 10)
    d.path(glass, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (glass, d.m["screen_line"]))
    r0, r1 = (12, 22) if small else (13, 21)
    d.path(sector(64, 64, r0, r1, 0, 359.9), d.m["key_bottom"])
    d.halo(64, 64, 30, "violet", .5)
    solid(d, sector(64, 64, r0, r1, 0, 250), d.lit("violet"))


@app("pref-effects", ["preferences-desktop-effects", "preferences-system-windows-effect"], G)
def effects(d, small):
    """desktop effects: sparkles"""
    d.halo(56, 70, 38, "violet", .45)
    solid(d, sparkle(56, 70, 34 if small else 32, .2), d.lit("violet"))
    solid(d, sparkle(92, 36, 14 if small else 12, .22), d.silver())
    if not small:
        circle(d, 92, 88, 5, d.silver())


@app("pref-animations", ["preferences-desktop-animations"], G)
def animations(d, small):
    """animations: a ball in motion, its trail behind it"""
    h = 9 if small else 7
    for y, x0, o in (((50, 26, .55), (64, 22, .8), (78, 26, .55)) if not small else ((52, 24, .7), (76, 24, .7))):
        d.path(rr(x0, y - h / 2, 52 - x0 + 24, h, h / 2), d.silver(), ' fill-opacity="%g"' % o)
    d.halo(80, 64, 32, "violet", .5)
    solid(d, cpath(80, 64, 24), d.lit("violet"))


# --- networking and accounts (blue) --------------------------------------------------------------

@app("pref-network", ["preferences-system-network", "preferences-system-network-connection", "network-manager"], G)
def network(d, small):
    """Wi-Fi and internet: the fan"""
    d.halo(64, 86, 50, "blue", .4)
    bands = ((0, 15), (25, 40), (50, 64)) if small else ((0, 13), (23, 36), (46, 60))
    for r0, r1 in bands:
        p = sector(64, 98, r0 or .01, r1, -45, 45)
        solid(d, p, d.lit("blue"))


@app("pref-bluetooth", ["preferences-system-bluetooth"], G)
def bluetooth(d, small):
    """Bluetooth: the rune on a lit pebble"""
    d.halo(64, 64, 48, "blue", .4)
    peb = rr(38, 24, 52, 80, 26)
    solid(d, peb, d.lit("blue"))
    d.stroke("M50 50l28 26-14 13V39l14 13-28 26", d.m["paper_top"], 7.5 if small else 6)


@app("pref-proxy", ["preferences-system-network-proxy"], G)
def proxy(d, small):
    """the proxy: a relay between two ends"""
    w = 7 if small else 6
    d.stroke("M30 64h68", d.silver(), w)
    solid(d, cpath(30, 64, 9 if small else 8), d.silver())
    solid(d, cpath(98, 64, 9 if small else 8), d.silver())
    d.halo(64, 64, 34, "blue", .5)
    box = rr(46, 38, 36, 52, 9)
    solid(d, box, d.lit("blue"))
    for y in ((54, 72) if small else (52, 64, 76)):
        d.path(rr(54, y - 2.5, 20, 5, 2.5), d.deep("blue", .55))


@app("pref-sharing", ["preferences-system-network-sharing", "preferences-system-network-share"], G)
def sharing(d, small):
    """sharing: a folder and a lit share mark"""
    d.path("M28 30h18c2 0 3.6.8 4.6 2.2L55 38h33a4 4 0 0 1 4 4v8H24V34a4 4 0 0 1 4-4z", d.m["key_top"])
    front = "M24 52a4 4 0 0 1 4-4h60a4 4 0 0 1 4 4v28a8 8 0 0 1-8 8H32a8 8 0 0 1-8-8z"
    solid(d, front, d.metal())
    d.add('<circle cx="84" cy="82" r="25" fill="%s"/>' % d.m["frame_bottom"])
    d.halo(84, 82, 26, "blue", .5)
    solid(d, cpath(84, 82, 21), d.lit("blue"))
    ink = d.deep("blue", .62)
    w = 4.5 if small else 3.5
    d.stroke("M76 82l14-8M76 82l14 8", ink, w)
    for x, y in ((75, 82), (91, 73), (91, 91)):
        circle(d, x, y, 5 if small else 4.2, ink)


@app("pref-online-accounts", ["preferences-online-accounts"], G)
def online_accounts(d, small):
    """online accounts: a person in a lit cloud"""
    cloud = "M42 92a18 18 0 0 1-3.3-35.7A26 26 0 0 1 89 50.4 21 21 0 0 1 86 92z"
    d.halo(64, 66, 46, "blue", .4)
    solid(d, cloud, d.lit("blue"))
    ink = d.deep("blue", .62)
    circle(d, 64, 62, 8 if small else 7.5, ink)
    d.path("M48 92a16 13 0 0 1 32 0z", ink)


@app("pref-web-shortcuts", ["preferences-web-browser-shortcuts"], G)
def web_shortcuts(d, small):
    """web search keywords: a search field that starts with a globe"""
    field = rr(24, 44, 80, 40, 20)
    solid(d, field, d.key())
    d.halo(44, 64, 22, "blue", .6)
    solid(d, cpath(44, 64, 14 if small else 13), d.lit("blue"))
    ink = d.deep("blue", .55)
    if not small:
        d.add('<ellipse cx="44" cy="64" rx="5.5" ry="13" fill="none" stroke="%s" stroke-width="2"/>' % ink)
        d.stroke("M31 64h26", ink, 2)
    d.path(rr(64, 60, 30 if small else 32, 8 if small else 7, 3.5), d.m["muted_ink"])


@app("pref-accessibility", ["preferences-desktop-accessibility", "kaccess"], G)
def accessibility(d, small):
    """accessibility: the figure with open arms on a lit disc"""
    d.halo(64, 64, 52, "blue", .35)
    solid(d, cpath(64, 64, 40), d.lit("blue"))
    ink = d.m["paper_top"]
    w = 8 if small else 6.5
    circle(d, 64, 41, 7 if small else 6.5, ink)
    d.stroke("M42 55l22 4 22-4", ink, w)
    d.stroke("M64 58v16M64 74l-10 20M64 74l10 20", ink, w)

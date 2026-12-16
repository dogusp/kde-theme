"""Ion app icons for other makers' apps: browsers and mail.

Each mark is an Ion interpretation of the brand (its silhouette and colour, on the keylines, with
Ion's light), not a copy of its logo. Colours that are not ions come from apps_third_base.BRAND.
"""

from core import app, rr
from apps_third_base import BRAND as B, circle, disc, dot, grad, lune, pt, f


@app("firefox", ["firefox", "org.mozilla.firefox", "firefox-esr", "firefox-developer-edition"], group="third")
def firefox(d, small):
    """a fox-tailed flame wrapped round a violet globe"""
    d.halo(60, 70, 50, B["firefox_orange"], .4)
    globe = circle(70, 56, 25)
    d.path(globe, grad(d, [(0, d.light(B["firefox_globe"], .35)), (1, d.deep(B["firefox_globe"], .35))], 0, 0, 1, 1))
    if not small:
        d.stroke("M50 46c8 4 18 2 26-4M48 62c10 4 26 4 40-4", d.light(B["firefox_globe"], .5), 2.5, ' stroke-opacity=".35"')
    d.vol(globe)
    fox = lune((64, 66), 40, (74, 50), 30)
    d.path(fox, grad(d, [(0, B["firefox_yellow"]), (.45, B["firefox_orange"]), (1, B["firefox_red"])], 1, 0, 0, 1))
    # the ear at the head's end, over the globe's top
    ear = "M44 30c2-6 6-9 12-10-1 5 0 9 4 12-6 0-12 0-16-2z"
    d.path(ear, grad(d, [(0, B["firefox_yellow"]), (1, B["firefox_orange"])]))
    d.vol(fox)


def _wheel(d, small, colours, core):
    """Chrome's wheel: three bands, each bounded by a line tangent to the white ring, round a core"""
    cx, cy, R, ri = 64, 64, 40, 18
    d.halo(64, 64, 50, core, .3)
    pts = []
    for k in range(3):
        tx, ty = pt(cx, cy, ri, -90 + 120 * k)
        ux, uy = pt(0, 0, 1, 120 * k)
        rx, ry = tx - cx, ty - cy
        b = rx * ux + ry * uy
        t = -b + (b * b - (rx * rx + ry * ry - R * R)) ** .5
        pts.append(((tx, ty), (tx + t * ux, ty + t * uy)))
    # band k runs from boundary k-1 to boundary k: the top one from the upper left to the right
    for k, col in enumerate(colours):
        (t0, o0), (t1, o1) = pts[k - 1], pts[k]
        p = "M%s %sL%s %sA%d %d 0 0 1 %s %sL%s %sL%d %dz" % (f(t0[0]), f(t0[1]), f(o0[0]), f(o0[1]), R, R, f(o1[0]), f(o1[1]),
                                                           f(t1[0]), f(t1[1]), cx, cy)
        d.path(p, d.two(d.light(col, .12), d.deep(col, .12)))
    d.vol(circle(cx, cy, R))
    disc(d, cx, cy, ri, d.two(d.m["paper_top"], d.m["paper_bottom"]), volume=False)
    disc(d, cx, cy, 14 if not small else 13, d.lit(core))


@app("google-chrome", ["google-chrome", "com.google.Chrome", "google-chrome-stable", "google-chrome-beta"], group="third")
def chrome(d, small):
    _wheel(d, small, (B["chrome_red"], B["chrome_yellow"], B["chrome_green"]), B["chrome_blue"])


@app("chromium", ["chromium", "chromium-browser", "org.chromium.Chromium", "chromium-freeworld"], group="third")
def chromium(d, small):
    _wheel(d, small, (B["chromium_1"], B["chromium_2"], B["chromium_3"]), B["chromium_core"])


@app("brave", ["brave-browser", "brave", "com.brave.Browser", "brave-desktop"], group="third")
def brave(d, small):
    """the lion's head as a shield with stepped ears, a white muzzle"""
    c = B["brave"]
    d.halo(64, 64, 48, c, .4)
    head = ("M48 24h32l6 7h7a3 3 0 0 1 2.9 3.8l-2.4 8.6 3.3 9.4a4 4 0 0 1-.1 2.9L88.5 84a8 8 0 0 1-3 3.6L66.2 102.8"
            "a4 4 0 0 1-4.4 0L42.5 87.6a8 8 0 0 1-3-3.6L31.3 55.7a4 4 0 0 1-.1-2.9l3.3-9.4-2.4-8.6A3 3 0 0 1 35 31h7z")
    d.path(head, d.lit(c))
    d.vol(head)
    if not small:
        d.stroke("M44 52l10 4M84 52l-10 4", d.deep(c, .35), 5)
    d.path("M50 70h28a3 3 0 0 1 2.3 4.9L66.3 91.5a3 3 0 0 1-4.6 0L47.7 74.9A3 3 0 0 1 50 70z", d.paper())


@app("vivaldi", ["vivaldi", "com.vivaldi.Vivaldi", "vivaldi-stable", "vivaldi-snapshot"], group="third")
def vivaldi(d, small):
    """a red disc with the round-headed V"""
    c = B["vivaldi"]
    d.halo(64, 64, 50, c, .32)
    disc(d, 64, 64, 40, d.lit(c))
    w = 13 if small else 11
    d.stroke("M50 54l14 26 18-34", d.paper(), w)
    dot(d, 44, 44, 8 if small else 7, d.paper())


@app("thunderbird", ["thunderbird", "org.mozilla.Thunderbird", "net.thunderbird.Thunderbird", "thunderbird-esr"], group="third")
def thunderbird(d, small):
    """a blue wing wrapped round a letter"""
    c = B["thunderbird"]
    d.halo(64, 66, 48, c, .4)
    wing = lune((64, 64), 40, (74, 52), 32)
    d.path(wing, grad(d, [(0, d.light(c, .35)), (1, d.deep(c, .3))], 1, 0, 0, 1))
    env = rr(50, 36, 44, 32, 5)
    d.sheet(env)
    d.stroke("M53 40l19 13 19-13", d.light(c, .2), 5 if small else 4)
    d.vol(wing)


@app("microsoft-edge", ["microsoft-edge", "com.microsoft.Edge", "microsoft-edge-stable", "microsoft-edge-beta"], group="third")
def edge(d, small):
    """a wave curling in on itself: a disc with a bite, blue over green"""
    c = B["edge_blue"]
    d.halo(64, 64, 50, c, .34)
    wave = lune((64, 64), 40, (82, 80), 24)
    d.path(wave, grad(d, [(0, B["edge_green"]), (.55, c), (1, d.deep(c, .35))], 0, 0, 1, 1))
    d.vol(wave)
    # the curl: a green crest rolling into the bite
    crest = lune((77, 83), 23, (85, 77), 17)
    d.path(crest, grad(d, [(0, d.light(B["edge_green"], .25)), (1, B["edge_green"])], 0, 0, 1, 1))

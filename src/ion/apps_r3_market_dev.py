"""Ion app icons, round 3: popular apps of the market for a developer: browsers, editors, terminals, tools.

Each shows its maker's own mark (the user, 2026-12-16), redrawn as clean shapes and set in the frame
with Ion's light; a small cut thickens it for 32 px and below. Colours come from icons.brands; where
the makers' own colours.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, eo, poly, solid
from apps_third_base import BRAND as B, grad, lune, pt


def ellipse(cx, cy, rx, ry, ccw=False):
    s = 0 if ccw else 1
    return "M%g %ga%g %g 0 1 %d %g 0a%g %g 0 1 %d %g 0z" % (cx - rx, cy, rx, ry, s, 2 * rx, rx, ry, s, -2 * rx)


# --- browsers

@app("opera", ["opera", "com.opera.Opera"], group="third")
def opera(d, small):
    """Opera's O: a red ring, thick at the sides"""
    c = B["opera"]
    d.halo(64, 64, 48, c, .35)
    o = ellipse(64, 64, 34, 40) + ellipse(64, 64, 15 if not small else 13, 30 if not small else 29, ccw=True)
    eo(d, o, grad(d, [(0, d.light(c, .2)), (1, d.deep(c, .25))]))


@app("torbrowser", ["torbrowser", "org.torproject.torbrowser-launcher", "com.github.micahflee.torbrowser-launcher"], group="third")
def torbrowser(d, small):
    """Tor Browser's onion: the purple globe, its layers drawn in"""
    c = B["tor"]
    d.halo(64, 64, 50, c, .3)
    solid(d, cpath(64, 64, 40), d.lit(c))
    ink = d.m["paper_top"]
    d.add('<circle cx="64" cy="64" r="28" fill="none" stroke="%s" stroke-width="%g"/>' % (ink, 6 if small else 4.5))
    r = 17 if small else 16
    d.path("M64 %gA%g %g 0 0 0 64 %gz" % (64 - r, r, r, 64 + r), ink)
    if not small:
        d.stroke("M64 %gA%g %g 0 0 1 64 %g" % (64 - r, r, r, 64 + r), ink, 4)
        d.path("M64 56a8 8 0 0 1 0 16z", ink)


# --- editors

@app("gvim", ["gvim", "vim", "org.vim.Vim"], group="third")
def vim(d, small):
    """Vim's mark: the green diamond, the slab V on it"""
    c = B["vim"]
    d.halo(64, 64, 50, c, .3)
    dia = poly([(64, 20), (108, 64), (64, 108), (20, 64)], 7)
    solid(d, dia, d.lit(c))
    v = poly([(36, 40), (58, 40), (58, 48), (54, 48), (66, 76), (80, 48), (76, 48), (76, 40), (94, 40), (94, 48), (90, 48),
              (68, 92), (60, 92), (42, 48), (36, 48)], 1.5)
    d.path(v, d.m["screen_bottom"], ' transform="translate(2 2)" fill-opacity=".45"')
    d.path(v, d.two(d.m["paper_top"], d.m["silver_top"]))


@app("nvim", ["nvim", "io.neovim.nvim", "neovim"], group="third")
def neovim(d, small):
    """Neovim's N: a blue slab, a green one, the light diagonal joining them"""
    blue, green = B["vscode"], B["keepassxc"]
    d.halo(64, 64, 48, green, .3)
    left = poly([(26, 36), (46, 22), (46, 106), (26, 92)], 2.5)
    right = poly([(82, 22), (102, 36), (102, 92), (82, 106)], 2.5)
    diag = poly([(46, 22), (58, 22), (82, 92), (82, 106), (70, 106), (46, 36)], 2)
    solid(d, left, d.lit(blue))
    solid(d, right, d.lit(green))
    solid(d, diag, d.lit(d.light(green, .35)))


@app("zed", ["zed", "dev.zed.Zed"], group="third")
def zed(d, small):
    """Zed's mark: the square and the Z cut through it"""
    c = B["vscodium"]
    d.halo(64, 64, 48, c, .32)
    sq = rr(26, 26, 76, 76, 12)
    solid(d, sq, d.lit(c))
    w = 12 if small else 10
    z = poly([(40, 40), (88, 40), (88, 40 + w), (40 + w * 1.6, 88 - w), (88, 88 - w), (88, 88), (40, 88), (40, 88 - w),
              (88 - w * 1.6, 40 + w), (40, 40 + w)], 1.5)
    d.path(z, d.m["paper_top"])


@app("emacs", ["emacs", "org.gnu.emacs"], group="third")
def emacs(d, small):
    """Emacs's mark: the violet disc and its swept E"""
    c = B["emacs"]
    d.halo(64, 64, 50, c, .3)
    solid(d, cpath(64, 64, 40), grad(d, [(0, d.light(c, .35)), (1, d.deep(c, .2))], 0, 0, 1, 1))
    w = 8 if small else 6.5
    d.stroke("M84 38C68 34 48 36 46 42c-2 6 28 8 28 14S48 66 46 72s22 10 40 6", d.m["paper_top"], w)


@app("eclipse", ["eclipse", "org.eclipse.Java"], group="third")
def eclipse(d, small):
    """Eclipse's mark: the dark sphere eclipsing the orange one, lit bands across it"""
    orange = B["eclipse_orange"]
    navy = d.deep(B["eclipse"], .55)
    d.halo(40, 64, 36, orange, .45)
    d.path(lune((56, 64), 40, (70, 64), 36), d.lit(orange))
    sph = cpath(70, 64, 34)
    solid(d, sph, d.two(d.light(navy, .3), navy))
    for y, h in ((52, 6), (62, 7), (72, 6)) if not small else ((54, 8), (68, 8)):
        d.path(rr(38, y - h / 2 + 3, 66, h, h / 2), d.m["paper_top"])


@app("wireshark", ["org.wireshark.Wireshark", "wireshark"], group="third")
def wireshark(d, small):
    """Wireshark's mark: the shark's fin cutting the wave"""
    c = B["wireshark"]
    d.halo(66, 60, 44, c, .35)
    fin = "M36 90C56 78 66 54 60 24c22 14 38 40 36 66z"
    solid(d, fin, d.lit(c))
    w = 7 if small else 5.5
    d.stroke("M26 96c9-6 17-6 26 0s17 6 26 0 17-6 26 0", d.silver(), w)


# --- terminals

@app("Alacritty", ["Alacritty"], group="third")
def alacritty(d, small):
    """Alacritty's mark: the A of two legs, yellow running into orange"""
    a, b = B["firefox_yellow"], B["firefox_orange"]
    d.halo(64, 64, 48, b, .3)
    legs = poly([(56, 22), (72, 22), (104, 100), (86, 100), (64, 46), (42, 100), (24, 100)], 3)
    solid(d, legs, grad(d, [(0, d.light(a, .1)), (1, b)]))
    d.path(poly([(64, 64), (74, 90), (54, 90)], 2), d.lit(b))


@app("ghostty", ["com.mitchellh.ghostty", "ghostty"], group="third")
def ghostty(d, small):
    """Ghostty's mark: the ghost, a terminal's prompt in its face"""
    c = B["zoom"]
    d.halo(64, 60, 48, c, .32)
    ghost = "M30 62a34 34 0 0 1 68 0v38l-9-7-9 7-8-7-8 7-8-7-9 7-9-7z"
    solid(d, ghost, d.lit(c))
    face = "M38 62a26 26 0 0 1 52 0v26l-5-4-8 6-7-6-6 6-7-6-8 6-5-4z" if not small else "M38 62a26 26 0 0 1 52 0v24H38z"
    d.path(face, d.screen())
    w = 7 if small else 5.5
    d.stroke("M48 54l8 7-8 7", d.m["paper_top"], w)
    d.path(rr(60, 66, 18, w, w / 2), d.m["paper_top"])


# --- tools

@app("mongodb-compass", ["mongodb-compass", "com.mongodb.Compass"], group="third")
def mongodb_compass(d, small):
    """MongoDB's leaf"""
    c = B["mongodb"]
    d.halo(64, 60, 44, c, .35)
    leaf = "M64 20c16 18 24 32 24 46 0 16-10 26-22 30h-4C50 92 40 82 40 66c0-14 8-28 24-46z"
    solid(d, leaf, d.lit(c))
    d.stroke("M64 34v74", d.deep(c, .5), 4.5 if small else 3.5)


@app("figma", ["figma-linux", "io.github.Figma_Linux.figma_linux"], group="third")
def figma(d, small):
    """Figma's mark: five shapes, two columns, three rows"""
    s = 24
    x0, x1, y0, y1, y2 = 40, 64, 28, 52, 76
    r = s / 2
    shapes = [
        ("M%g %gH%gV%gH%gA%g %g 0 0 1 %g %gz" % (x0 + r, y0, x1, y0 + s, x0 + r, r, r, x0 + r, y0), B["figma_red"]),   # Figma's red
        ("M%g %gH%gA%g %g 0 0 1 %g %gH%gz" % (x1, y0, x1 + r, r, r, x1 + r, y0 + s, x1), B["figma_salmon"]),        # its salmon
        ("M%g %gH%gV%gH%gA%g %g 0 0 1 %g %gz" % (x0 + r, y1, x1, y1 + s, x0 + r, r, r, x0 + r, y1), d.light(B["figma_violet"], 0)),
        (cpath(x1 + r, y1 + r, r), B["figma_blue"]),
        ("M%g %gH%gV%gA%g %g 0 0 1 %g %gA%g %g 0 0 1 %g %gz" % (x0 + r, y2, x1, y2 + r, r, r, x0 + r, y2 + s, r, r, x0 + r, y2),
         B["figma_green"]),
    ]
    d.halo(64, 64, 46, B["figma_blue"], .25)
    for p, c in shapes:
        solid(d, p, d.lit(c))


@app("godot", ["godot", "org.godotengine.Godot"], group="third")
def godot(d, small):
    """Godot's mark: the robot's head, its two eyes and its jaw"""
    c = B["godot"]
    d.halo(64, 60, 48, c, .3)
    head = ("M40 34c4-4 10-6 14-6l2 8h16l2-8c4 0 10 2 14 6l-4 8c6 4 10 10 12 16l-4 2v28c-10 6-24 8-28 8h-12"
            "c-4 0-18-2-28-8V58l-4-2c2-6 6-12 12-16z")
    solid(d, head, d.lit(c))
    for x in (48, 80):
        circle(d, x, 62, 11 if not small else 12, d.m["paper_top"])
        circle(d, x + (2 if x < 64 else -2), 63, 5.5 if not small else 6.5, d.m["screen_bottom"])
    jaw = "M36 82h56v6c-8 5-20 8-28 8s-20-3-28-8z"
    d.path(jaw, d.m["paper_top"])
    for x in (52, 64, 76):
        d.path(rr(x - 2.5, 82, 5, 8, 2), d.lit(c))

"""Ion app icons for other makers' apps: LibreOffice, notes and password managers.

LibreOffice is one family: the same folded page, its lower part in the app's colour with the app's
mark cut in paper (text, a grid, a slide, shapes, a cylinder, a root). Only the colour and the mark
change, as in LibreOffice's own set.
"""

from core import app, rr
from apps_third_base import BRAND as B, disc, dot, poly, ring

PAGE = "M32 32a8 8 0 0 1 8-8h32l24 24v48a8 8 0 0 1-8 8H40a8 8 0 0 1-8-8z"
FOLD = "M72 24v16a8 8 0 0 0 8 8h16z"


def _office(d, small, colour, mark):
    top = 60 if small else 64
    d.halo(64, 84, 40, colour, .4)
    d.sheet(PAGE)
    d.path(FOLD, d.m["fold"])
    if not small:
        for y, w in ((36, 24), (46, 36)):
            d.path(rr(40, y, w, 4.5, 2.25), d.m["text_line"])
    band = "M32 %dh64v%da8 8 0 0 1-8 8H40a8 8 0 0 1-8-8z" % (top, 96 - top)
    d.path(band, d.lit(colour))
    d.vol(band, top=False)
    d.add('<path d="M32 %d h64" stroke="%s" stroke-opacity=".5" stroke-width="1"/>' % (top, d.light(colour, .5)))
    mark(d, small, top)


def _lines(d, small, top):
    rows = ((70, 36), (80, 28)) if small else ((72, 40), (80, 32), (88, 36))
    for y, w in rows:
        d.path(rr(40, y, w, 6 if small else 4.5, 2.25), d.paper())


def _grid(d, small, top):
    h = 8 if small else 6
    for y in ((68, 80) if small else (70, 78, 86)):
        for x in (40, 56, 72):
            d.path(rr(x, y, 14, h, 1.5), d.paper())


def _slide(d, small, top):
    d.path(rr(42, 68 if small else 70, 44, 22 if small else 20, 3), d.paper())
    for x, h in ((50, 8), (60, 12), (70, 6)):
        d.path(rr(x, 86 - h, 6, h, 1), d.deep(B["lo_impress"], .1))


def _shapes(d, small, top):
    dot(d, 52, 82, 10 if small else 9, d.paper())
    d.path("M70 72l12 20H58z" if small else "M70 72l11 19H59z", d.paper(), ' fill-opacity=".85"')


def _cylinder(d, small, top):
    d.path("M48 72v16c0 3.3 7.2 6 16 6s16-2.7 16-6V72", d.paper())
    d.add('<ellipse cx="64" cy="72" rx="16" ry="6" fill="%s"/>' % d.m["paper_bottom"])
    if not small:
        d.stroke("M48 80c0 3.3 7.2 6 16 6s16-2.7 16-6", d.deep("violet", .1), 2)



def _root(d, small, top):
    d.stroke("M40 82l6 6 10-18h32", d.paper(), 7 if small else 5)


def _suite(d, small, top):
    for x, y in ((48, 70), (66, 70), (48, 84), (66, 84)) if not small else ((46, 66), (66, 66), (46, 82), (66, 82)):
        d.path(rr(x, y, 14 if not small else 16, 10 if not small else 12, 2.5), d.paper())


@app("libreoffice-writer", ["libreoffice-writer", "org.libreoffice.LibreOffice.writer", "libreoffice6.0-writer"], group="third")
def writer(d, small):
    _office(d, small, "blue", _lines)


@app("libreoffice-calc", ["libreoffice-calc", "org.libreoffice.LibreOffice.calc", "libreoffice6.0-calc"], group="third")
def calc(d, small):
    _office(d, small, "green", _grid)


@app("libreoffice-impress", ["libreoffice-impress", "org.libreoffice.LibreOffice.impress", "libreoffice6.0-impress"], group="third")
def impress(d, small):
    _office(d, small, B["lo_impress"], _slide)


@app("libreoffice-draw", ["libreoffice-draw", "org.libreoffice.LibreOffice.draw", "libreoffice6.0-draw"], group="third")
def draw(d, small):
    _office(d, small, "amber", _shapes)


@app("libreoffice-base", ["libreoffice-base", "org.libreoffice.LibreOffice.base", "libreoffice6.0-base"], group="third")
def base(d, small):
    _office(d, small, "violet", _cylinder)


@app("libreoffice-math", ["libreoffice-math", "org.libreoffice.LibreOffice.math", "libreoffice6.0-math"], group="third")
def math_(d, small):
    _office(d, small, "cyan", _root)


@app("libreoffice-startcenter", ["libreoffice-startcenter", "libreoffice-main", "libreoffice", "org.libreoffice.LibreOffice",
                                 "libreoffice6.0-startcenter"], group="third")
def startcenter(d, small):
    _office(d, small, B["lo_green"], _suite)


@app("obsidian", ["obsidian", "md.obsidian.Obsidian"], group="third")
def obsidian(d, small):
    """a cut crystal, its facets lit from the top left"""
    c = B["obsidian"]
    d.halo(64, 64, 46, c, .42)
    out = [(58, 24), (84, 40), (94, 70), (72, 104), (40, 92), (34, 58)]
    mid = (64, 66)
    tones = (.42, .2, .02, -.2, -.36, .3)
    for k in range(6):
        a, b = out[k], out[(k + 1) % 6]
        t = tones[k]
        d.path(poly([a, b, mid]), d.light(c, t) if t >= 0 else d.deep(c, -t))
    d.vol(poly(out))
    if not small:
        d.stroke(" ".join("M%d %dL%d %d" % (x, y, mid[0], mid[1]) for x, y in out), d.light(c, .6), 1, ' stroke-opacity=".35"')


@app("bitwarden", ["bitwarden", "com.bitwarden.desktop", "bitwarden-desktop"], group="third")
def bitwarden(d, small):
    """a shield, its left half lit"""
    c = B["bitwarden"]
    d.halo(64, 64, 46, c, .42)
    shield = "M36 24h56a4 4 0 0 1 4 4v36c0 20-14 33-32 40-18-7-32-20-32-40V28a4 4 0 0 1 4-4z"
    d.path(shield, d.lit(c))
    d.path("M64 32h24v32c0 14-9 24-24 30z", d.light(c, .45))
    d.vol(shield)


@app("keepassxc", ["keepassxc", "org.keepassxc.KeePassXC"], group="third")
def keepassxc(d, small):
    """a padlock in KeePassXC's green"""
    c = B["keepassxc"]
    d.halo(64, 76, 42, c, .42)
    d.stroke("M44 52V44a20 20 0 0 1 40 0v8", d.silver(), 9 if small else 8)
    body = rr(28, 52, 72, 52, 10)
    d.path(body, d.lit(c))
    d.vol(body)
    hole = "M64 66a7 7 0 0 1 4 12.7V88a4 4 0 0 1-8 0v-9.3A7 7 0 0 1 64 66z"
    d.path(hole, d.deep(c, .6))


@app("1password", ["1password", "com.onepassword.OnePassword", "onepassword"], group="third")
def onepassword(d, small):
    """a blue disc, a ring and the keyhole bar"""
    c = B["onepassword"]
    d.halo(64, 64, 50, c, .32)
    disc(d, 64, 64, 40, d.lit(c))
    d.path(ring(64, 64, 26, 19 if not small else 18), d.paper())
    d.path(rr(59, 44, 10, 40, 5), d.paper())

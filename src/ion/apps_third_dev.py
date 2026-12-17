"""Ion app icons for other makers' apps: editors, IDEs, containers and API tools.

The JetBrains IDEs are one family: the product's gradient as a square badge round JetBrains' black
square, the white underscore in it and, instead of the product's letters, one small mark of what it
is for. The VS Code builds share the ribbon; only its colour changes.
"""

from core import app, rr
from apps_third_base import BRAND as B, circle, disc, dot, grad, poly, pt, ring, f


# --- VS Code and its builds

def _ribbon(d, small, c):
    d.halo(70, 64, 48, c, .38)
    w = 15 if small else 13
    back = d.deep(c, .18)
    for a, b in (((86, 30), (32, 72)), ((86, 98), (32, 56))):
        d.add('<path d="M%d %dL%d %d" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="butt"/>' % (a + b + (back, w)))
    panel = "M80 24.8a4 4 0 0 1 4.6-.4l13.3 7.6A4 4 0 0 1 100 35.5v57a4 4 0 0 1-2.1 3.5l-13.3 7.6a4 4 0 0 1-4.6-.4z"
    d.path(panel, d.lit(c))
    d.vol(panel)
    if not small:
        d.add('<path d="M80 25v78" stroke="%s" stroke-opacity=".35" stroke-width="2"/>' % d.deep(c, .5))


@app("vscode", ["code", "vscode", "com.visualstudio.code", "visual-studio-code", "code-oss", "com.visualstudio.code.oss"], group="third")
def vscode(d, small):
    _ribbon(d, small, B["vscode"])


@app("vscode-insiders", ["code-insiders", "vscode-insiders", "com.visualstudio.code.insiders", "visual-studio-code-insiders"], group="third")
def vscode_insiders(d, small):
    _ribbon(d, small, B["vscode_insiders"])


@app("vscodium", ["vscodium", "codium", "com.vscodium.codium", "com.vscodium.codium-insiders"], group="third")
def vscodium(d, small):
    _ribbon(d, small, B["vscodium"])


# --- JetBrains

def _jb(d, small, colours, mark):
    c = colours
    d.halo(64, 64, 50, c[1] if len(c) > 2 else c[0], .3)
    badge = rr(28, 28, 72, 72, 12)
    stops = [(0, c[0]), (1, c[-1])] if len(c) == 2 else [(0, c[0]), (.5, c[1]), (1, c[2])]
    d.path(badge, grad(d, stops, 0, 0, 1, 1))
    d.vol(badge)
    inner = (40, 40, 48) if not small else (42, 42, 44)
    x, y, s = inner
    sq = rr(x, y, s, s, 3)
    d.path(sq, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-opacity=".08" stroke-width="1"/>' % (sq, d.m["paper_top"]))
    if small:
        d.path(rr(x + 6, y + s - 14, 20, 7, 1), d.m["paper_top"])
    else:
        d.path(rr(46, 76, 20, 5, 1), d.m["paper_top"])
        if isinstance(mark, str):
            _letters(d, mark, 45.5, 45.5)
        else:
            mark(d)


# The product's two letters, as JetBrains sets them on the black square: a bold geometric sans,
# drawn as strokes on a 10 x 14 cell (W is 14 wide), cap height 14.
_GLYPH = {
    "P": (10, "M1.7 14V1.7H5.6a3.6 3.6 0 0 1 0 7.2H1.7"),
    "R": (10, "M1.7 14V1.7H5.6a3.6 3.6 0 0 1 0 7.2H1.7M5.6 8.9L9.4 14"),
    "C": (10, "M9.4 3.4C8.5 2.2 7.1 1.7 5.7 1.7 3.4 1.7 1.7 3.8 1.7 7s1.7 5.3 4 5.3c1.4 0 2.8-.5 3.7-1.7"),
    "G": (10, "M9.4 3.4C8.5 2.2 7.1 1.7 5.7 1.7 3.4 1.7 1.7 3.8 1.7 7s1.7 5.3 4 5.3c1.5 0 3.7-.7 3.7-.7V7.2H6"),
    "O": (11, "M5.5 1.7c2.3 0 3.8 2.2 3.8 5.3s-1.5 5.3-3.8 5.3S1.7 10.1 1.7 7 3.2 1.7 5.5 1.7z"),
    "I": (4, "M1.7 0V14"),
    "J": (10, "M8 0V9a3.3 3.3 0 0 1-6.5 .9"),
    "W": (15, "M.8 0L4 14 7.5 2.6 11 14 14.2 0"),
    "S": (10, "M9.2 3.2C8.4 2.2 7.1 1.7 5.6 1.7 3.5 1.7 2.1 2.8 2.1 4.4c0 3.9 7.4 2.1 7.4 6 0 1.4-1.6 1.9-3.8 1.9-1.7 0-3.2-.5-4.2-1.7"),
    "L": (10, "M1.7 0V12.3H9.6"),
    "D": (11, "M1.7 1.7H4.8c3 0 4.9 2.1 4.9 5.3s-1.9 5.3-4.9 5.3H1.7z"),
}


def _letters(d, text, x, y):
    for ch in text:
        w, path = _GLYPH[ch]
        d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3.2" stroke-linejoin="miter" stroke-linecap="butt" '
              'transform="translate(%s %s) scale(1.22)"/>' % (path, d.m["paper_top"], f(x), f(y)))
        x += (w + 1.4) * 1.22


def _m_tiles(d):
    for x, y in ((50, 46), (64, 46), (50, 60)):
        d.path(rr(x, y, 11, 11, 2.5), d.m["paper_top"])
    d.path(rr(64, 60, 11, 11, 2.5), d.m["paper_bottom"])


JB = [
    ("pycharm", "jb_pycharm", "PC",
     ["pycharm", "pycharm-community", "pycharm-professional", "jetbrains-pycharm", "jetbrains-pycharm-ce", "pycharm-ce",
      "com.jetbrains.PyCharm-Community", "com.jetbrains.PyCharm-Professional"]),
    ("rustrover", "jb_rustrover", "RR", ["rustrover", "jetbrains-rustrover", "com.jetbrains.RustRover"]),
    ("intellij-idea", "jb_idea", "IJ",
     ["intellij-idea", "idea", "intellij-idea-community", "intellij-idea-ultimate", "intellij-idea-ce", "jetbrains-idea",
      "jetbrains-idea-ce", "com.jetbrains.IntelliJ-IDEA-Community", "com.jetbrains.IntelliJ-IDEA-Ultimate"]),
    ("goland", "jb_goland", "GO", ["goland", "jetbrains-goland", "com.jetbrains.GoLand"]),
    ("webstorm", "jb_webstorm", "WS", ["webstorm", "jetbrains-webstorm", "com.jetbrains.WebStorm"]),
    ("clion", "jb_clion", "CL", ["clion", "jetbrains-clion", "com.jetbrains.CLion"]),
    ("datagrip", "jb_datagrip", "DG", ["datagrip", "jetbrains-datagrip", "com.jetbrains.DataGrip"]),
    ("rider", "jb_rider", "RD", ["rider", "jetbrains-rider", "com.jetbrains.Rider"]),
    ("jetbrains-toolbox", "jb_toolbox", _m_tiles, ["jetbrains-toolbox", "com.jetbrains.Toolbox"]),
]

for _key, _brand, _mark, _names in JB:
    def _draw(d, small, _brand=_brand, _mark=_mark):
        _jb(d, small, B[_brand], _mark)
    app(_key, _names, group="third")(_draw)


# --- Sublime Text

@app("sublime-text", ["sublime-text", "sublime_text", "com.sublimetext.three", "sublime-text-4", "sublime-text-3"], group="third")
def sublime(d, small):
    """the folded ribbon: two bands rising to the right, one falling behind them"""
    c = B["sublime"]
    d.halo(64, 64, 46, c, .4)
    t = 18 if small else 16
    d.path(poly([(32, 52), (96, 72), (96, 72 + t), (32, 52 + t)]), d.deep(c, .4))
    for y in (44, 88):
        band = poly([(32, y), (96, y - 20), (96, y - 20 + t), (32, y + t)])
        d.path(band, d.lit(c))
        d.vol(band)


# --- containers and Kubernetes

@app("docker-desktop", ["docker-desktop", "docker", "com.docker.docker-desktop"], group="third")
def docker(d, small):
    """the whale with containers stacked on its back"""
    c = B["docker"]
    d.halo(64, 72, 48, c, .4)
    whale = ("M24 64h68c3-5 8-7 12-5-1 3-2 5-4 6 1 15-14 31-42 31-17 0-28-9-32-22-1.5-3.3-2-6.6-2-10z")
    d.path(whale, d.lit(c))
    d.vol(whale)
    s, g = (11, 2) if not small else (13, 2)
    boxes = [(30, 51), (43, 51), (56, 51), (69, 51), (43, 38), (56, 38), (56, 25)] if not small else [(32, 49), (47, 49), (62, 49), (47, 34)]
    for x, y in boxes:
        d.path(rr(x, y, s, s, 2), d.silver())
    if not small:
        dot(d, 44, 76, 3, d.deep(c, .6))
        d.stroke("M36 88c6 2 12 2 18 0", d.light(c, .4), 2.5, ' stroke-opacity=".6"')


@app("podman-desktop", ["podman-desktop", "io.podman_desktop.PodmanDesktop"], group="third")
def podman(d, small):
    """the seal: a round purple head, a pale muzzle, two dark eyes"""
    c = B["podman"]
    d.halo(64, 64, 48, c, .42)
    head = circle(64, 62, 36)
    d.path(head, d.lit(c))
    d.vol(head)
    d.add('<ellipse cx="64" cy="78" rx="22" ry="15" fill="%s"/>' % d.light(c, .62))
    e = 5 if small else 4.5
    dot(d, 50, 56, e, d.screen())
    dot(d, 78, 56, e, d.screen())
    d.add('<ellipse cx="64" cy="72" rx="%s" ry="%s" fill="%s"/>' % (7 if small else 6, 4.5 if small else 4, d.deep(c, .55)))
    if not small:
        dot(d, 48.5, 54.5, 1.4, d.m["paper_top"])
        dot(d, 76.5, 54.5, 1.4, d.m["paper_top"])
        d.stroke("M64 76v6M54 84c4 3 7 3 10 0 3 3 6 3 10 0", d.deep(c, .55), 2.5)
        d.stroke("M40 76l-12-3M40 82l-12 2M88 76l12-3M88 82l12 2", d.light(c, .7), 1.8, ' stroke-opacity=".8"')


@app("freelens", ["freelens", "app.freelens.Freelens", "lens", "lens-desktop", "open-lens", "openlens", "dev.k8slens.OpenLens"], group="third")
def freelens(d, small):
    """Freelens' own mark, a lens: a teal disc, a white ring, the teal pupil and a white glint at its
    upper left (proportions measured from the app's own 512 px icon)"""
    c = B["freelens"]
    R = 45 if small else 44
    d.halo(64, 64, 50, c, .3)
    face = circle(64, 64, R)
    d.path(face, grad(d, [(0, d.light(c, .1)), (.5, c), (1, d.deep(c, .14))]))
    d.vol(face)
    white = d.m["paper_top"]
    d.path(ring(64, 64, R * .819, R * .586), white)
    if small:
        dot(d, 64 - R * .27, 64 - R * .27, R * .15, white)
    else:
        dot(d, 64 - R * .27, 64 - R * .272, R * .131, white)


# --- API and databases

@app("postman", ["postman", "com.getpostman.Postman"], group="third")
def postman(d, small):
    """an orange disc, a rocket rising to the right"""
    c = B["postman"]
    d.halo(64, 64, 50, c, .32)
    disc(d, 64, 64, 40, d.lit(c))
    rocket = ('<g transform="rotate(45 64 64)">'
              '<path d="M64 34c8 6 11 16 11 26v16H53V60c0-10 3-20 11-26z" fill="%s"/>'
              '<path d="M53 66l-8 10v6l8-4zM75 66l8 10v6l-8-4z" fill="%s"/>'
              '<path d="M58 80h12l-2 8h-8z" fill="%s"/>'
              '%s</g>') % (d.m["paper_top"], d.m["paper_bottom"], d.light(c, .55),
                           '<circle cx="64" cy="54" r="4.5" fill="%s"/>' % d.deep(c, .2) if not small else "")
    d.add(rocket)


@app("dbeaver", ["dbeaver", "io.dbeaver.DBeaverCommunity", "dbeaver-ce", "dbeaver-community"], group="third")
def dbeaver(d, small):
    """DBeaver's own mark: the beaver's head, front on, its two front teeth"""
    c = B["dbeaver"]
    d.halo(64, 66, 46, c, .38)
    for x in (36, 92):
        d.add('<circle cx="%g" cy="34" r="11" fill="%s"/>' % (x, d.deep(c, .3)))
        d.add('<circle cx="%g" cy="34" r="5.5" fill="%s"/>' % (x, d.deep(c, .55)))
    head = "M64 24c23 0 38 16 38 38 0 24-16 40-38 40S26 86 26 62c0-22 15-38 38-38z"
    d.path(head, d.lit(c))
    d.vol(head)
    d.add('<ellipse cx="64" cy="80" rx="22" ry="17" fill="%s"/>' % d.light(c, .55))
    er = 6.5 if small else 5.5
    for x in (49, 79):
        d.add('<circle cx="%g" cy="58" r="%g" fill="%s"/>' % (x, er, d.m["ink"]))
        if not small:
            d.add('<circle cx="%g" cy="56" r="1.8" fill="%s"/>' % (x + 1.6, d.m["paper_top"]))
    d.path("M55 69h18a3 3 0 0 1 2.1 5.1l-6.6 6.2a6.6 6.6 0 0 1-9 0l-6.6-6.2A3 3 0 0 1 55 69z", d.m["ink"])
    tw, th = (8, 15) if small else (7, 14)
    d.path(rr(64 - tw - .8, 83, tw, th, 2) + rr(64.8, 83, tw, th, 2), d.paper())


# GitHub's mark (the Invertocat), as GitHub draws it on a 16 grid: a disc with the cat cut out
_GH_MARK = ("M8 0c4.42 0 8 3.58 8 8a8.013 8.013 0 0 1-5.45 7.59c-.4.08-.55-.17-.55-.38 0-.27.01-1.13.01-2.2 "
            "0-.75-.25-1.23-.54-1.48 1.78-.2 3.65-.88 3.65-3.95 0-.88-.31-1.59-.82-2.15.08-.2.36-1.02-.08-2.12 "
            "0 0-.67-.22-2.2.82-.64-.18-1.32-.27-2-.27-.68 0-1.36.09-2 .27-1.53-1.03-2.2-.82-2.2-.82-.44 1.1-.16 "
            "1.92-.08 2.12-.51.56-.82 1.28-.82 2.15 0 3.06 1.86 3.75 3.64 3.95-.23.2-.44.55-.51 1.07-.46.21-1.61.55"
            "-2.33-.66-.15-.24-.6-.83-1.23-.82-.67.01-.27.38.01.53.34.19.73.9.82 1.13.16.45.68 1.31 2.69.94 0 .67"
            ".01 1.3.01 1.49 0 .21-.15.45-.55.38A7.995 7.995 0 0 1 0 8c0-4.42 3.58-8 8-8Z")


@app("github-desktop", ["github-desktop", "io.github.shiftey.Desktop"], group="third")
def github_desktop(d, small):
    """GitHub's own mark: the white cat in GitHub Desktop's purple disc"""
    c = B["github"]
    r = 42 if small else 40
    d.halo(64, 64, 50, c, .32)
    d.add('<circle cx="64" cy="64" r="%s" fill="%s"/>' % (f(r - .5), d.paper()))
    d.add('<path d="%s" fill="%s" transform="translate(%s %s) scale(%s)"/>' % (_GH_MARK, d.lit(c), f(64 - r), f(64 - r), f(r / 8)))
    d.vol(circle(64, 64, r))

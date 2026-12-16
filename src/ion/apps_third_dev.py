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
    back = d.deep(c, .35)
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
        mark(d)


def _m_python(d):
    # two interlocked rounded squares, each with an eye
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3.5"/>' % (rr(48, 46, 16, 16, 5), d.m["paper_top"]))
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="3.5"/>' % (rr(58, 54, 16, 16, 5), d.m["paper_bottom"]))


def _m_gear(d):
    teeth = "".join("M%s %sL%s %s" % (f(pt(62, 58, 9, a)[0]), f(pt(62, 58, 9, a)[1]), f(pt(62, 58, 14, a)[0]), f(pt(62, 58, 14, a)[1]))
                    for a in range(0, 360, 45))
    d.stroke(teeth, d.m["paper_top"], 3.5)
    d.path(ring(62, 58, 10, 5), d.m["paper_top"])


def _m_bulb(d):
    d.path("M62 44a11 11 0 0 1 6.5 19.9V66a2 2 0 0 1-2 2h-9a2 2 0 0 1-2-2v-2.1A11 11 0 0 1 62 44z", d.m["paper_top"])
    d.path(rr(57, 69, 10, 3, 1.5), d.m["paper_bottom"])


def _m_gopher(d):
    # a round face with two ears and two eyes
    dot(d, 52, 49, 4, d.m["paper_bottom"])
    dot(d, 72, 49, 4, d.m["paper_bottom"])
    dot(d, 62, 59, 12, d.m["paper_top"])
    dot(d, 57, 57, 2.6, d.screen())
    dot(d, 67, 57, 2.6, d.screen())


def _m_brackets(d):
    d.stroke("M56 48l-8 10 8 10M68 48l8 10-8 10", d.m["paper_top"], 4)


def _m_hexagon(d):
    d.path(poly([pt(62, 58, 13, a) for a in range(-90, 270, 60)]), d.m["paper_top"])
    dot(d, 62, 58, 5, d.screen())


def _m_cylinder(d):
    d.path("M50 48v16c0 3 5.4 5 12 5s12-2 12-5V48", d.m["paper_top"])
    d.add('<ellipse cx="62" cy="48" rx="12" ry="4.5" fill="%s"/>' % d.m["paper_bottom"])
    d.stroke("M50 56c0 3 5.4 5 12 5s12-2 12-5", d.screen(), 2)


def _m_diamond(d):
    d.path("M62 44l13 14-13 14-13-14z", d.m["paper_top"])


def _m_tiles(d):
    for x, y in ((50, 46), (64, 46), (50, 60)):
        d.path(rr(x, y, 11, 11, 2.5), d.m["paper_top"])
    d.path(rr(64, 60, 11, 11, 2.5), d.m["paper_bottom"])


JB = [
    ("pycharm", "jb_pycharm", _m_python,
     ["pycharm", "pycharm-community", "pycharm-professional", "jetbrains-pycharm", "jetbrains-pycharm-ce", "pycharm-ce",
      "com.jetbrains.PyCharm-Community", "com.jetbrains.PyCharm-Professional"]),
    ("rustrover", "jb_rustrover", _m_gear, ["rustrover", "jetbrains-rustrover", "com.jetbrains.RustRover"]),
    ("intellij-idea", "jb_idea", _m_bulb,
     ["intellij-idea", "idea", "intellij-idea-community", "intellij-idea-ultimate", "intellij-idea-ce", "jetbrains-idea",
      "jetbrains-idea-ce", "com.jetbrains.IntelliJ-IDEA-Community", "com.jetbrains.IntelliJ-IDEA-Ultimate"]),
    ("goland", "jb_goland", _m_gopher, ["goland", "jetbrains-goland", "com.jetbrains.GoLand"]),
    ("webstorm", "jb_webstorm", _m_brackets, ["webstorm", "jetbrains-webstorm", "com.jetbrains.WebStorm"]),
    ("clion", "jb_clion", _m_hexagon, ["clion", "jetbrains-clion", "com.jetbrains.CLion"]),
    ("datagrip", "jb_datagrip", _m_cylinder, ["datagrip", "jetbrains-datagrip", "com.jetbrains.DataGrip"]),
    ("rider", "jb_rider", _m_diamond, ["rider", "jetbrains-rider", "com.jetbrains.Rider"]),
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
    """a cluster's hexagon seen through a lens"""
    c = B["lens"]
    d.halo(64, 64, 48, c, .4)
    hexa = poly([pt(64, 64, 40, a) for a in range(-90, 270, 60)])
    d.path(hexa, d.lit(c))
    d.vol(hexa)
    d.path(ring(60, 60, 19, 12 if not small else 11), d.paper())
    d.stroke("M74 74l12 12", d.paper(), 10 if small else 8)
    if not small:
        dot(d, 60, 60, 12, d.deep(c, .5), ' fill-opacity=".35"')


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
    """a database cylinder with the beaver's two front teeth"""
    c = B["dbeaver"]
    d.halo(64, 70, 44, c, .42)
    body = "M28 36v52c0 8.8 16.1 16 36 16s36-7.2 36-16V36z"
    d.path(body, d.lit(c))
    d.vol(body, top=False)
    d.add('<ellipse cx="64" cy="36" rx="36" ry="12" fill="%s"/>' % d.light(c, .3))
    if not small:
        for y in (56, 74):
            d.stroke("M28 %dc0 8.8 16.1 16 36 16s36-7.2 36-16" % y, d.deep(c, .4), 2.5)
    d.path("M53 80h10v16a3 3 0 0 1-3 3h-4a3 3 0 0 1-3-3zM65 80h10v16a3 3 0 0 1-3 3h-4a3 3 0 0 1-3-3z", d.paper())


@app("github-desktop", ["github-desktop", "io.github.shiftey.Desktop"], group="third")
def github_desktop(d, small):
    """a branch leaving the main line and merging back"""
    c = B["github"]
    d.halo(64, 64, 46, c, .42)
    w = 9 if small else 7
    d.stroke("M44 32v64", d.silver(), w)
    d.stroke("M44 92c0-16 40-12 40-32", d.lit(c), w)
    r = 10 if small else 9
    for x, y, paint in ((44, 32, d.silver()), (44, 96, d.silver()), (84, 52, d.lit(c))):
        dot(d, x, y, r, paint)
    disc(d, 84, 52, r, d.lit(c))

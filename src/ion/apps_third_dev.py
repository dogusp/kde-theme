"""Ion app icons for other makers' apps: editors, IDEs, containers and API tools.

The JetBrains IDEs are one family: the product's gradient as a square badge round JetBrains' black
square, the white underscore in it and, instead of the product's letters, one small mark of what it
is for. The VS Code builds share the ribbon; only its colour changes.
"""

from core import app, rr, WHITE as ION_WHITE, BLACK as ION_BLACK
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


# --- the makers' own marks, path for path (2026-12-17, the user: "one to one with the product")

# Visual Studio Code's icon (viewBox 256): its outline with the notch, then the upper arm, the lower arm
# and the right band. Its two soft shadows and its light overlay are filters, a mask and a blend mode,
# which KDE's SVG renderer does not draw, so they come as gradients over the same shapes.
_VSC_OUTLINE = "mask0"
_VSC_PARTS = [
    ("vscode_dark",
     "M246.94 27.638 194.193 2.241a15.947 15.947 0 0 0-18.194 3.092L3.324 162.773c-4.645 4.235-4.64 11.547.011 15.775L17.44 191.37a10.667 10.667 0 0 0 13.622.606l207.941-157.75c6.976-5.291 16.996-.316 16.996 8.44v-.612a16 16 0 0 0-9.059-14.416Z"),
    ("vscode_mid",
     "m246.94 228.362-52.747 25.397a15.95 15.95 0 0 1-18.194-3.092L3.324 93.227c-4.645-4.234-4.64-11.547.011-15.775L17.44 64.63a10.667 10.667 0 0 1 13.622-.605l207.941 157.748c6.976 5.292 16.996.317 16.996-8.44v.613a16.001 16.001 0 0 1-9.059 14.416Z"),
    ("vscode_light",
     "M194.196 253.763A15.955 15.955 0 0 1 176 250.667c5.904 5.904 16 1.722 16-6.628V11.961c0-8.35-10.096-12.532-16-6.628a15.955 15.955 0 0 1 18.196-3.097L246.934 27.6A16 16 0 0 1 256 42.017v171.965a16 16 0 0 1-9.066 14.419l-52.738 25.361Z"),
]

# JetBrains' icons (viewBox 64): the coloured shapes, the black square, the letters, the underscore
_PYCHARM_PARTS = [
    ("jb_green",
     "M5.81836 48.0523L5.8201 59.9278C5.8201 62.1772 7.64353 64 9.89284 64L21.3995 64C22.5881 64 23.718 63.4804 24.4919 62.578L57.2017 26.4171C57.8342 25.6788 58.1821 24.7385 58.1821 23.7663L58.1821 9.8908C58.1821 7.64149 56.3587 5.81807 54.1094 5.81807L42.601 5.81807C41.4123 5.81807 40.2824 6.33763 39.5086 7.24004L6.79931 45.401C6.16629 46.1393 5.81894 47.0795 5.81894 48.0523L5.81836 48.0523Z"),
    ("jb_green",
     "M5.81836 49.4807L5.81836 59.9273C5.81836 62.1766 7.64178 64 9.89109 64L22.9838 64C23.1764 64 23.3689 63.986 23.5598 63.9593L60.5036 58.6822C62.5102 58.3953 64.0003 56.6772 64.0003 54.6502L64.0003 38.9771C64.0003 36.7272 62.1763 34.9038 59.9264 34.9044L41.3879 34.909C40.9504 34.909 40.5157 34.9794 40.1009 35.1179L8.60295 43.3861C6.94011 43.9406 5.81836 45.25 5.81836 49.4813L5.81836 49.4807Z"),
    ("pycharm_yellow",
     "M49.5089 15.9912L63.3145 36.3824C63.7613 37.052 64.0001 37.9454 64.0001 38.75V54.2501C64 56.4993 63.25 58.2501 60.7501 58.7501L50.0001 60.2501C46.0001 60.75 43.2499 59.25 39.9585 57.8526L17.3408 48.1592L49.5089 15.9912Z"),
    ("pycharm_cyan",
     "M0 4.07276C-9.83206e-08 1.82345 1.82345 9.83206e-08 4.07276 0L36.524 0.00146343C37.8848 0.00146337 39.156 0.681294 39.9112 1.81348L48.0782 13.877L14.3716 46.8863L2.46827 41.7843C0.971267 41.1425 2.77047e-05 39.6702 1.4848e-06 38.0411L0 4.07276Z"),
    ("@black",
     "M52 12H12V52H52V12Z"),
    ("@white",
     "M17.1001 16.9666H23.542C24.5922 16.9666 25.5178 17.1596 26.3183 17.5454C27.1187 17.9313 27.7331 18.4739 28.162 19.1744C28.5978 19.8749 28.816 20.6857 28.816 21.6073C28.816 22.5289 28.5944 23.3649 28.1517 24.0723C27.7159 24.7797 27.0906 25.3304 26.2758 25.7231C25.4685 26.109 24.5285 26.3019 23.457 26.3019H20.0274V31.9721H17.1012V16.9666H17.1001ZM23.3485 23.8696C23.8418 23.8696 24.2701 23.7801 24.6347 23.6015C25.0062 23.4154 25.2922 23.1553 25.492 22.8189C25.6918 22.4761 25.7923 22.0793 25.7923 21.6291C25.7923 21.1789 25.6924 20.7782 25.492 20.4503C25.2916 20.1138 25.0062 19.8566 24.6347 19.6786C24.2701 19.4925 23.8418 19.4001 23.3485 19.4001H20.0256V23.8696H23.3485ZM37.2895 32.23C35.8534 32.23 34.5528 31.8935 33.3878 31.2222C32.2228 30.543 31.3086 29.6145 30.6437 28.4357C29.9794 27.2499 29.6469 25.9276 29.6469 24.4697C29.6469 23.0118 29.9794 21.6934 30.6437 20.5146C31.3081 19.3289 32.2228 18.3993 33.3878 17.728C34.5523 17.0487 35.8528 16.71 37.2895 16.71C38.5039 16.71 39.619 16.935 40.6336 17.3852C41.6482 17.8354 42.4911 18.4676 43.1629 19.2824C43.8417 20.0903 44.2953 21.0187 44.5244 22.069H41.4587C41.2583 21.5263 40.9586 21.0509 40.5584 20.6432C40.1651 20.2292 39.6902 19.9105 39.1327 19.6895C38.5751 19.4684 37.9676 19.357 37.3107 19.357C36.4247 19.357 35.6243 19.5781 34.91 20.0214C34.1951 20.4646 33.6347 21.0756 33.227 21.8542C32.8268 22.6259 32.627 23.4981 32.627 24.4697C32.627 25.4412 32.8268 26.3174 33.227 27.0955C33.6341 27.8672 34.1951 28.4741 34.91 28.9174C35.6243 29.3607 36.4247 29.5818 37.3107 29.5818C37.9682 29.5818 38.5757 29.4704 39.1327 29.2493C39.6896 29.0282 40.1651 28.7136 40.5584 28.3059C40.9586 27.8919 41.2583 27.4124 41.4587 26.8698H44.5244C44.2958 27.92 43.8417 28.8525 43.1629 29.6673C42.4911 30.4752 41.6482 31.1034 40.6336 31.5536C39.619 32.0037 38.5039 32.2288 37.2895 32.2288V32.23Z"),
    ("@white",
     "M33 44H17V47H33V44Z"),
]
_RUSTROVER_PARTS = [
    ("jb_green",
     "M5.81836 48.0523L5.8201 59.9278C5.8201 62.1772 7.64353 64 9.89284 64L21.3995 64C22.5881 64 23.718 63.4804 24.4919 62.578L57.2017 26.4171C57.8342 25.6787 58.1821 24.7385 58.1821 23.7663L58.1821 9.89078C58.1821 7.64147 56.3587 5.81804 54.1094 5.81804L42.601 5.81804C41.4123 5.81805 40.2824 6.33761 39.5086 7.24002L6.79931 45.401C6.16629 46.1393 5.81894 47.0795 5.81894 48.0523L5.81836 48.0523Z"),
    ("rustrover_green",
     "M5.81836 49.4807L5.81836 59.9273C5.81836 62.1766 7.64178 64 9.8911 64L22.9838 64C23.1764 64 23.3689 63.986 23.5598 63.9593L60.5036 58.6822C62.5103 58.3953 64.0003 56.6772 64.0003 54.6502L64.0003 38.9771C64.0003 36.7272 62.1763 34.9038 59.9264 34.9044L41.3879 34.909C40.9504 34.909 40.5157 34.9794 40.1009 35.1179L8.60295 43.3861C6.94011 43.9406 5.81836 45.25 5.81836 49.4813L5.81836 49.4807Z"),
    ("rustrover_orange",
     "M52 51.9995L52 19.6694L63.3145 36.3823C63.7612 37.0519 64 37.9449 64 38.7495V54.2495C64 56.4988 63.25 58.2495 60.75 58.7495L50 60.2495C46 60.7494 43.2503 59.2494 39.959 57.8521L26.3027 51.9995H52Z"),
    ("rustrover_pink",
     "M0 4.07275C-9.83139e-08 1.82359 1.82317 -0.000233782 4.07227 -0.000488281L36.5244 0.00146343C37.885 0.00159663 39.156 0.681067 39.9111 1.81299L46.8066 11.9995L12 11.9995L12 45.8696L2.46778 41.7847C0.970821 41.1429 1.55599e-06 39.6696 1.48478e-06 38.0405L0 4.07275Z"),
    ("@black",
     "M52 12H12V52H52V12Z"),
    ("@white",
     "M43.5731 32L40.0018 25.9915C40.24 25.9157 40.4931 25.8606 40.7123 25.759C41.5268 25.3573 42.1519 24.8079 42.5876 24.0985C43.0301 23.3885 43.2517 22.5717 43.2517 21.6338C43.2517 20.6959 43.0336 19.9061 42.5979 19.2098C42.1691 18.5136 41.555 17.9643 40.7548 17.5757C39.9547 17.1871 39.03 17 37.9796 17H31.54V32H34.4651V26.3348H36.9895L40.2187 32H43.5725H43.5731ZM34.4662 19.4377H37.7879C38.2809 19.4377 38.7091 19.5313 39.0736 19.7058C39.445 19.8929 39.7308 20.1477 39.9306 20.483C40.1303 20.8176 40.2308 21.2062 40.2308 21.6613C40.2308 22.1165 40.1309 22.5051 39.9306 22.8535C39.7303 23.1882 39.445 23.443 39.0736 23.6301C38.7091 23.8178 38.2809 23.8982 37.7879 23.8982H34.4662V19.4383V19.4377Z"),
    ("@white",
     "M20.0252 26.3348H22.5496L25.7789 32H29.1327L25.5613 25.9915C25.7995 25.9157 26.0527 25.8606 26.2719 25.759C27.0864 25.3573 27.7109 24.8079 28.1471 24.0985C28.5897 23.3885 28.8112 22.5717 28.8112 21.6338C28.8112 20.6959 28.5931 19.9061 28.1575 19.2098C27.7287 18.5136 27.1145 17.9643 26.3144 17.5757C25.5143 17.1871 24.5896 17 23.5392 17H17.0996V32H20.0246V26.3348H20.0252ZM20.0252 19.4377H23.3469C23.8399 19.4377 24.2681 19.5313 24.6326 19.7058C25.004 19.8929 25.2898 20.1477 25.4901 20.483C25.6899 20.8176 25.7903 21.2062 25.7903 21.6613C25.7903 22.1165 25.6905 22.5051 25.4901 22.8535C25.2898 23.1882 25.0046 23.443 24.6326 23.6301C24.2681 23.8178 23.8399 23.8982 23.3469 23.8982H20.0252V19.4383V19.4377Z"),
    ("@white",
     "M33 44H17V47H33V44Z"),
]


def _place(d, size, box=92):
    """the transform that sets a mark drawn on a size x size canvas into the frame, box units wide"""
    k = box / size
    return ' transform="translate(%s %s) scale(%s)"' % (f(64 - box / 2), f(64 - box / 2), f(k))


def _paint(d, key):
    if key.startswith("@"):
        return d.m["paper_top"] if key == "@white" else ION_BLACK
    return B[key]


def _jb_own(d, small, parts, halo):
    d.halo(64, 64, 50, B[halo], .3)
    t = _place(d, 64, 94 if small else 92)
    for key, path in parts:
        d.add('<path d="%s" fill="%s"%s/>' % (path, _paint(d, key), t))


@app("vscode", ["code", "vscode", "com.visualstudio.code", "com.microsoft.VSCode", "visual-studio-code", "code-oss",
                "com.visualstudio.code.oss"], group="third")
def vscode(d, small):
    """Visual Studio Code's own icon"""
    d.halo(70, 64, 48, B["vscode"], .34)
    t = _place(d, 256, 94 if small else 90)
    upper, lower, band = _VSC_PARTS
    d.add('<path d="%s" fill="%s"%s/>' % (upper[1], B[upper[0]], t))
    # the lower arm's shadow on the upper one, where they cross
    d.add('<path d="%s" fill="%s"%s/>' % (upper[1], d.rad(96, 128, 64, [(0, ION_BLACK, .3), (1, ION_BLACK, 0)]), t))
    d.add('<path d="%s" fill="%s"%s/>' % (lower[1], B[lower[0]], t))
    # the band's shadow on both arms, just left of it
    for arm in (upper, lower):
        d.add('<path d="%s" fill="%s"%s/>' % (arm[1], grad(d, [(0, ION_BLACK, 0), (.64, ION_BLACK, 0), (.745, ION_BLACK, .3), (.75, ION_BLACK, 0)], 0, 0, 1, 0), t))
    d.add('<path d="%s" fill="%s"%s/>' % (band[1], B[band[0]], t))
    d.add('<path d="%s" fill="%s" fill-rule="evenodd"%s/>' % (_VSC_OUTLINE, grad(d, [(0, ION_WHITE, .16), (1, ION_WHITE, 0)]), t))


@app("pycharm", ["pycharm", "pycharm-community", "pycharm-professional", "jetbrains-pycharm", "jetbrains-pycharm-ce",
                 "pycharm-ce", "com.jetbrains.PyCharm-Community", "com.jetbrains.PyCharm-Professional"], group="third")
def pycharm(d, small):
    """PyCharm's own icon"""
    _jb_own(d, small, _PYCHARM_PARTS, "jb_green")


@app("rustrover", ["rustrover", "jetbrains-rustrover", "com.jetbrains.RustRover"], group="third")
def rustrover(d, small):
    """RustRover's own icon"""
    _jb_own(d, small, _RUSTROVER_PARTS, "rustrover_orange")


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


# Grafana's own mark, from its logo (viewBox 351 x 365; the drawing spans x 9..342, y 1..364)
_GRAFANA_MARK = (
    "M342,161.2c-0.6-6.1-1.6-13.1-3.6-20.9c-2-7.7-5-16.2-9.4-25c-4.4-8.8-10.1-17.9-17.5-26.8 c-2.9-3."
    "5-6.1-6.9-9.5-10.2c5.1-20.3-6.2-37.9-6.2-37.9c-19.5-1.2-31.9,6.1-36.5,9.4c-0.8-0.3-1.5-0.7-2.3-1"
    " c-3.3-1.3-6.7-2.6-10.3-3.7c-3.5-1.1-7.1-2.1-10.8-3c-3.7-0.9-7.4-1.6-11.2-2.2c-0.7-0.1-1.3-0.2-2"
    "-0.3 c-8.5-27.2-32.9-38.6-32.9-38.6c-27.3,17.3-32.4,41.5-32.4,41.5s-0.1,0.5-0.3,1.4c-1.5,0.4-3,0"
    ".9-4.5,1.3c-2.1,0.6-4.2,1.4-6.2,2.2 c-2.1,0.8-4.1,1.6-6.2,2.5c-4.1,1.8-8.2,3.8-12.2,6c-3.9,2.2-7"
    ".7,4.6-11.4,7.1c-0.5-0.2-1-0.4-1-0.4c-37.8-14.4-71.3,2.9-71.3,2.9 c-3.1,40.2,15.1,65.5,18.7,70.1"
    "c-0.9,2.5-1.7,5-2.5,7.5c-2.8,9.1-4.9,18.4-6.2,28.1c-0.2,1.4-0.4,2.8-0.5,4.2 C18.8,192.7,8.5,228,"
    "8.5,228c29.1,33.5,63.1,35.6,63.1,35.6c0,0,0.1-0.1,0.1-0.1c4.3,7.7,9.3,15,14.9,21.9c2.4,2.9,4.8,5"
    ".6,7.4,8.3 c-10.6,30.4,1.5,55.6,1.5,55.6c32.4,1.2,53.7-14.2,58.2-17.7c3.2,1.1,6.5,2.1,9.8,2.9c10"
    ",2.6,20.2,4.1,30.4,4.5 c2.5,0.1,5.1,0.2,7.6,0.1l1.2,0l0.8,0l1.6,0l1.6-0.1l0,0.1c15.3,21.8,42.1,2"
    "4.9,42.1,24.9c19.1-20.1,20.2-40.1,20.2-44.4l0,0 c0,0,0-0.1,0-0.3c0-0.4,0-0.6,0-0.6l0,0c0-0.3,0-0"
    ".6,0-0.9c4-2.8,7.8-5.8,11.4-9.1c7.6-6.9,14.3-14.8,19.9-23.3 c0.5-0.8,1-1.6,1.5-2.4c21.6,1.2,36.9"
    "-13.4,36.9-13.4c-3.6-22.5-16.4-33.5-19.1-35.6l0,0c0,0-0.1-0.1-0.3-0.2 c-0.2-0.1-0.2-0.2-0.2-0.2c"
    "0,0,0,0,0,0c-0.1-0.1-0.3-0.2-0.5-0.3c0.1-1.4,0.2-2.7,0.3-4.1c0.2-2.4,0.2-4.9,0.2-7.3l0-1.8l0-0.9"
    " l0-0.5c0-0.6,0-0.4,0-0.6l-0.1-1.5l-0.1-2c0-0.7-0.1-1.3-0.2-1.9c-0.1-0.6-0.1-1.3-0.2-1.9l-0.2-1."
    "9l-0.3-1.9 c-0.4-2.5-0.8-4.9-1.4-7.4c-2.3-9.7-6.1-18.9-11-27.2c-5-8.3-11.2-15.6-18.3-21.8c-7-6.2"
    "-14.9-11.2-23.1-14.9 c-8.3-3.7-16.9-6.1-25.5-7.2c-4.3-0.6-8.6-0.8-12.9-0.7l-1.6,0l-0.4,0c-0.1,0-"
    "0.6,0-0.5,0l-0.7,0l-1.6,0.1c-0.6,0-1.2,0.1-1.7,0.1 c-2.2,0.2-4.4,0.5-6.5,0.9c-8.6,1.6-16.7,4.7-2"
    "3.8,9c-7.1,4.3-13.3,9.6-18.3,15.6c-5,6-8.9,12.7-11.6,19.6c-2.7,6.9-4.2,14.1-4.6,21 c-0.1,1.7-0.1"
    ",3.5-0.1,5.2c0,0.4,0,0.9,0,1.3l0.1,1.4c0.1,0.8,0.1,1.7,0.2,2.5c0.3,3.5,1,6.9,1.9,10.1c1.9,6.5,4."
    "9,12.4,8.6,17.4 c3.7,5,8.2,9.1,12.9,12.4c4.7,3.2,9.8,5.5,14.8,7c5,1.5,10,2.1,14.7,2.1c0.6,0,1.2,"
    "0,1.7,0c0.3,0,0.6,0,0.9,0c0.3,0,0.6,0,0.9-0.1 c0.5,0,1-0.1,1.5-0.1c0.1,0,0.3,0,0.4-0.1l0.5-0.1c0"
    ".3,0,0.6-0.1,0.9-0.1c0.6-0.1,1.1-0.2,1.7-0.3c0.6-0.1,1.1-0.2,1.6-0.4 c1.1-0.2,2.1-0.6,3.1-0.9c2-"
    "0.7,4-1.5,5.7-2.4c1.8-0.9,3.4-2,5-3c0.4-0.3,0.9-0.6,1.3-1c1.6-1.3,1.9-3.7,0.6-5.3 c-1.1-1.4-3.1-"
    "1.8-4.7-0.9c-0.4,0.2-0.8,0.4-1.2,0.6c-1.4,0.7-2.8,1.3-4.3,1.8c-1.5,0.5-3.1,0.9-4.7,1.2c-0.8,0.1-"
    "1.6,0.2-2.5,0.3 c-0.4,0-0.8,0.1-1.3,0.1c-0.4,0-0.9,0-1.2,0c-0.4,0-0.8,0-1.2,0c-0.5,0-1,0-1.5-0.1"
    "c0,0-0.3,0-0.1,0l-0.2,0l-0.3,0 c-0.2,0-0.5,0-0.7-0.1c-0.5-0.1-0.9-0.1-1.4-0.2c-3.7-0.5-7.4-1.6-1"
    "0.9-3.2c-3.6-1.6-7-3.8-10.1-6.6c-3.1-2.8-5.8-6.1-7.9-9.9 c-2.1-3.8-3.6-8-4.3-12.4c-0.3-2.2-0.5-4"
    ".5-0.4-6.7c0-0.6,0.1-1.2,0.1-1.8c0,0.2,0-0.1,0-0.1l0-0.2l0-0.5c0-0.3,0.1-0.6,0.1-0.9 c0.1-1.2,0."
    "3-2.4,0.5-3.6c1.7-9.6,6.5-19,13.9-26.1c1.9-1.8,3.9-3.4,6-4.9c2.1-1.5,4.4-2.8,6.8-3.9c2.4-1.1,4.8"
    "-2,7.4-2.7 c2.5-0.7,5.1-1.1,7.8-1.4c1.3-0.1,2.6-0.2,4-0.2c0.4,0,0.6,0,0.9,0l1.1,0l0.7,0c0.3,0,0,"
    "0,0.1,0l0.3,0l1.1,0.1 c2.9,0.2,5.7,0.6,8.5,1.3c5.6,1.2,11.1,3.3,16.2,6.1c10.2,5.7,18.9,14.5,24.2"
    ",25.1c2.7,5.3,4.6,11,5.5,16.9c0.2,1.5,0.4,3,0.5,4.5 l0.1,1.1l0.1,1.1c0,0.4,0,0.8,0,1.1c0,0.4,0,0"
    ".8,0,1.1l0,1l0,1.1c0,0.7-0.1,1.9-0.1,2.6c-0.1,1.6-0.3,3.3-0.5,4.9 c-0.2,1.6-0.5,3.2-0.8,4.8c-0.3"
    ",1.6-0.7,3.2-1.1,4.7c-0.8,3.1-1.8,6.2-3,9.3c-2.4,6-5.6,11.8-9.4,17.1 c-7.7,10.6-18.2,19.2-30.2,2"
    "4.7c-6,2.7-12.3,4.7-18.8,5.7c-3.2,0.6-6.5,0.9-9.8,1l-0.6,0l-0.5,0l-1.1,0l-1.6,0l-0.8,0 c0.4,0-0."
    "1,0-0.1,0l-0.3,0c-1.8,0-3.5-0.1-5.3-0.3c-7-0.5-13.9-1.8-20.7-3.7c-6.7-1.9-13.2-4.6-19.4-7.8 c-12"
    ".3-6.6-23.4-15.6-32-26.5c-4.3-5.4-8.1-11.3-11.2-17.4c-3.1-6.1-5.6-12.6-7.4-19.1c-1.8-6.6-2.9-13."
    "3-3.4-20.1l-0.1-1.3l0-0.3 l0-0.3l0-0.6l0-1.1l0-0.3l0-0.4l0-0.8l0-1.6l0-0.3c0,0,0,0.1,0-0.1l0-0.6"
    "c0-0.8,0-1.7,0-2.5c0.1-3.3,0.4-6.8,0.8-10.2 c0.4-3.4,1-6.9,1.7-10.3c0.7-3.4,1.5-6.8,2.5-10.2c1.9"
    "-6.7,4.3-13.2,7.1-19.3c5.7-12.2,13.1-23.1,22-31.8c2.2-2.2,4.5-4.2,6.9-6.2 c2.4-1.9,4.9-3.7,7.5-5"
    ".4c2.5-1.7,5.2-3.2,7.9-4.6c1.3-0.7,2.7-1.4,4.1-2c0.7-0.3,1.4-0.6,2.1-0.9c0.7-0.3,1.4-0.6,2.1-0.9"
    " c2.8-1.2,5.7-2.2,8.7-3.1c0.7-0.2,1.5-0.4,2.2-0.7c0.7-0.2,1.5-0.4,2.2-0.6c1.5-0.4,3-0.8,4.5-1.1c"
    "0.7-0.2,1.5-0.3,2.3-0.5 c0.8-0.2,1.5-0.3,2.3-0.5c0.8-0.1,1.5-0.3,2.3-0.4l1.1-0.2l1.2-0.2c0.8-0.1"
    ",1.5-0.2,2.3-0.3c0.9-0.1,1.7-0.2,2.6-0.3 c0.7-0.1,1.9-0.2,2.6-0.3c0.5-0.1,1.1-0.1,1.6-0.2l1.1-0."
    "1l0.5-0.1l0.6,0c0.9-0.1,1.7-0.1,2.6-0.2l1.3-0.1c0,0,0.5,0,0.1,0l0.3,0 l0.6,0c0.7,0,1.5-0.1,2.2-0"
    ".1c2.9-0.1,5.9-0.1,8.8,0c5.8,0.2,11.5,0.9,17,1.9c11.1,2.1,21.5,5.6,31,10.3 c9.5,4.6,17.9,10.3,25"
    ".3,16.5c0.5,0.4,0.9,0.8,1.4,1.2c0.4,0.4,0.9,0.8,1.3,1.2c0.9,0.8,1.7,1.6,2.6,2.4c0.9,0.8,1.7,1.6,"
    "2.5,2.4 c0.8,0.8,1.6,1.6,2.4,2.5c3.1,3.3,6,6.6,8.6,10c5.2,6.7,9.4,13.5,12.7,19.9c0.2,0.4,0.4,0.8"
    ",0.6,1.2c0.2,0.4,0.4,0.8,0.6,1.2 c0.4,0.8,0.8,1.6,1.1,2.4c0.4,0.8,0.7,1.5,1.1,2.3c0.3,0.8,0.7,1."
    "5,1,2.3c1.2,3,2.4,5.9,3.3,8.6c1.5,4.4,2.6,8.3,3.5,11.7 c0.3,1.4,1.6,2.3,3,2.1c1.5-0.1,2.6-1.3,2."
    "6-2.8C342.6,170.4,342.5,166.1,342,161.2z"
)


@app("grafana", ["grafana", "com.grafana.Grafana", "grafana-desktop"], group="third")
def grafana(d, small):
    """Grafana's own mark: the cog with its spiral, in its orange running down into yellow"""
    h = 96 if small else 92                       # the mark is taller than wide; this is its height
    k = h / 363
    cx, cy = 9 + 333 / 2, 1 + 363 / 2             # the drawing's own middle
    d.halo(64, 66, 50, B["grafana_orange"], .3)
    paint = grad(d, [(0, B["grafana_orange"]), (1, B["grafana_yellow"])], 0, .3, 0, 1)
    d.add('<path d="%s" fill="%s" transform="translate(%s %s) scale(%s)"/>' % (_GRAFANA_MARK, paint, f(64 - cx * k), f(64 - cy * k), f(k)))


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

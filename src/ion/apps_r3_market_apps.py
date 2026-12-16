"""Ion app icons, round 3: popular apps of the market: chat, notes, media, office, cloud and remote desktop.

Each shows its maker's own mark (the user, 2026-12-16), redrawn as clean shapes and set in the frame
with Ion's light; a small cut thickens it for 32 px and below. Colours are the makers' own, from
the palette's icons.brands.
"""

from core import app, rr
from apps_kde_parts import circle, cpath, eo, poly, ring, solid
from apps_third_base import BRAND as B, grad, pt


def _f(x):
    return ("%.2f" % x).rstrip("0").rstrip(".")


@app("mattermost", ["mattermost-desktop", "com.mattermost.Desktop", "mattermost"], group="third")
def mattermost(d, small):
    """Mattermost's mark: the open ring and the drop inside it"""
    c = B["mattermost"]
    d.halo(64, 64, 48, c, .3)
    r, w = 34, 10 if small else 8.5
    a0, a1 = -20, 290
    x0, y0 = pt(64, 64, r, a0)
    x1, y1 = pt(64, 64, r, a1)
    d.stroke("M%s %sA%d %d 0 1 1 %s %s" % (_f(x0), _f(y0), r, r, _f(x1), _f(y1)), d.lit(c), w)
    drop = "M84 38l-4 30a16 16 0 1 1-26-14z"
    solid(d, drop, d.lit(c))


@app("joplin", ["net.cozic.joplin_desktop", "joplin"], group="third")
def joplin(d, small):
    """Joplin's mark: the blue tile, its white J"""
    c = B["joplin"]
    d.halo(64, 64, 48, c, .3)
    solid(d, rr(26, 26, 76, 76, 16), d.lit(c))
    w = 13 if small else 11
    d.stroke("M72 40v30a14 14 0 0 1-26 7", d.m["paper_top"], w)


@app("kodi", ["kodi", "tv.kodi.Kodi"], group="third")
def kodi(d, small):
    """Kodi's mark: the diamond of four pieces"""
    c = B["kodi"]
    d.halo(64, 64, 48, c, .32)
    h = 19 if small else 18.5
    for k, (cx, cy) in enumerate(((64, 43), (85, 64), (64, 85), (43, 64))):
        solid(d, poly([(cx, cy - h), (cx + h, cy), (cx, cy + h), (cx - h, cy)], 3.5), d.lit(c) if k != 1 else d.lit(d.light(c, .2)))


@app("jellyfin", ["com.github.iwalton3.jellyfin-media-player", "org.jellyfin.JellyfinDesktop", "jellyfin"], group="third")
def jellyfin(d, small):
    """Jellyfin's mark: the arch with a small arch inside, violet running into blue"""
    a, b = B["jellyfin_violet"], B["jellyfin_blue"]
    d.halo(64, 70, 46, b, .3)
    paint = grad(d, [(0, d.light(a, .2)), (1, b)], 0, 0, 1, 1)
    outer = poly([(64, 24), (104, 98), (24, 98)], 10)
    inner = poly([(64, 46), (88, 90), (40, 90)], 6)
    eo(d, outer + inner, paint)
    tri = poly([(64, 62), (77, 86), (51, 86)], 4) if not small else poly([(64, 64), (76, 88), (52, 88)], 4)
    d.path(tri, paint)


@app("plex", ["tv.plex.PlexDesktop", "plex-desktop", "plexmediaplayer"], group="third")
def plex(d, small):
    """Plex's chevron"""
    c = B["plex"]
    d.halo(64, 64, 44, c, .4)
    t = 22 if small else 20
    chev = poly([(36, 22), (36 + t, 22), (36 + t + 26, 64), (36 + t, 106), (36, 106), (62, 64)], 2.5)
    solid(d, chev, d.lit(c))


@app("stremio", ["com.stremio.Stremio", "stremio", "smartcode-stremio"], group="third")
def stremio(d, small):
    """Stremio's mark: the violet diamond, the play mark in it"""
    c = B["stremio"]
    d.halo(64, 64, 48, c, .32)
    solid(d, poly([(64, 20), (108, 64), (64, 108), (20, 64)], 12), d.lit(c))
    d.path(poly([(56, 48), (80, 64), (56, 80)], 3) if not small else poly([(54, 46), (82, 64), (54, 82)], 3), d.m["paper_top"])


@app("onlyoffice", ["onlyoffice-desktopeditors", "org.onlyoffice.desktopeditors"], group="third")
def onlyoffice(d, small):
    """ONLYOFFICE's mark: three layers stacked, red, green and blue"""
    for y, c in ((80, B["onlyoffice_red"]), (64, B["onlyoffice_green"]), (48, B["onlyoffice_blue"])):
        layer = poly([(64, y - 20), (102, y), (64, y + 20), (26, y)], 4)
        d.path(poly([(26, y + 4), (64, y + 24), (102, y + 4), (64, y + 22)], 2), d.deep(c, .4))
        solid(d, layer, d.lit(c))
    d.halo(64, 48, 30, B["onlyoffice_blue"], .3)


@app("nextcloud", ["Nextcloud", "com.nextcloud.desktopclient.nextcloud", "nextcloud"], group="third")
def nextcloud(d, small):
    """Nextcloud's mark: one big ring between two small ones"""
    c = B["nextcloud"]
    d.halo(64, 64, 46, c, .32)
    big = (12, 22) if small else (13, 22)
    sm = (5, 11) if small else (5.5, 10)
    eo(d, ring(64, 64, *big), d.lit(c))
    for x in (30, 98):
        eo(d, ring(x, 64, *sm), d.lit(c))


@app("dropbox", ["dropbox", "com.dropbox.Client"], group="third")
def dropbox(d, small):
    """Dropbox's open box: four diamonds and the one below"""
    c = B["dropbox"]
    d.halo(64, 60, 46, c, .32)

    def dia(cx, cy, w, h):
        return poly([(cx, cy - h), (cx + w, cy), (cx, cy + h), (cx - w, cy)], 2.5)
    for cx, cy in ((44, 38), (84, 38), (44, 64), (84, 64)):
        solid(d, dia(cx, cy, 20, 13), d.lit(c))
    solid(d, dia(64, 88, 20, 13), d.lit(c))


@app("syncthing", ["syncthing"], group="third")
def syncthing(d, small):
    """Syncthing's mark: the disc, its ring of devices joined to one point"""
    c = B["syncthing"]
    d.halo(64, 64, 48, c, .3)
    solid(d, cpath(64, 64, 40), d.lit(c))
    ink = d.m["paper_top"]
    w = 5.5 if small else 4.5
    d.add('<circle cx="64" cy="64" r="26" fill="none" stroke="%s" stroke-width="%g"/>' % (ink, w))
    hub = (70, 70)
    for a in (-110, 20, 140):
        x, y = pt(64, 64, 26, a)
        d.stroke("M%s %sL%d %d" % (_f(x), _f(y), hub[0], hub[1]), ink, w)
        circle(d, x, y, 7 if small else 6, ink)
    circle(d, hub[0], hub[1], 5 if small else 4, ink)


@app("anydesk", ["anydesk", "com.anydesk.Anydesk"], group="third")
def anydesk(d, small):
    """AnyDesk's mark: the red diamond, a small white one inside"""
    c = B["anydesk"]
    d.halo(64, 64, 48, c, .32)
    solid(d, poly([(64, 20), (108, 64), (64, 108), (20, 64)], 10), d.lit(c))
    d.path(poly([(64, 46), (82, 64), (64, 82), (46, 64)], 4) if not small else poly([(64, 42), (86, 64), (64, 86), (42, 64)], 4),
           d.m["paper_top"])


@app("teamviewer", ["TeamViewer", "teamviewer", "com.teamviewer.TeamViewer"], group="third")
def teamviewer(d, small):
    """TeamViewer's mark: the blue disc, a white one, the double arrow across it"""
    c = B["teamviewer"]
    d.halo(64, 64, 48, c, .3)
    solid(d, cpath(64, 64, 40), d.lit(c))
    circle(d, 64, 64, 30, d.m["paper_top"])
    s, hh = (4, 14) if not small else (7, 17)
    arr = poly([(36, 64), (54, 64 - hh), (54, 64 - s), (74, 64 - s), (74, 64 - hh), (92, 64), (74, 64 + hh), (74, 64 + s), (54, 64 + s),
                (54, 64 + hh)], 1.5)
    d.path(arr, d.lit(c))


@app("mega", ["mega", "megasync", "nz.mega.MEGAsync"], group="third")
def mega(d, small):
    """MEGA's mark: the red disc, the white M"""
    c = B["mega"]
    d.halo(64, 64, 48, c, .32)
    solid(d, cpath(64, 64, 40), d.lit(c))
    w = 10 if small else 8.5
    d.add('<path d="M46 84V46l18 20 18-20v38" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round" stroke-linecap="butt"/>'
          % (d.m["paper_top"], w))

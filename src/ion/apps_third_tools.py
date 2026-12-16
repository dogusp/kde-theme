"""Ion app icons for other makers' apps: graphics, remote desktop and downloads.

Each mark is an Ion interpretation of the brand (its silhouette and colour, on the keylines, with
Ion's light), not a copy of its logo. Colours that are not ions come from apps_third_base.BRAND.
"""

from core import app, rr
from apps_third_base import BRAND as B, disc, dot


@app("gimp", ["gimp", "org.gimp.GIMP", "gimp-3.0", "gimp-2.10"], group="third")
def gimp(d, small):
    """Wilber's head, two big eyes, a brush in its mouth"""
    fur, tip = B["gimp"], B["gimp_brush"]
    d.halo(40, 92, 26, tip, .6)
    for ear in ("M42 46l-6-22 20 14z", "M82 38l16-14-2 22z"):
        d.path(ear, d.deep(fur, .2))
    head = "M64 34c20 0 34 12 34 28 0 6-2 11-5 15 4 1 7 4 7 8 0 5-4 8-9 8-4 0-7-2-9-5-5 2-11 3-18 3-20 0-34-12-34-29s14-28 34-28z"
    d.path(head, d.lit(fur))
    d.vol(head)
    r = 10 if small else 9
    for x in (52, 74):
        dot(d, x, 58, r, d.paper())
        dot(d, x + 3, 58, r * .45, d.screen())
    d.stroke("M44 82L70 74", d.silver(), 7 if small else 6)
    d.path("M26 92c0-6 6-12 14-14l6 4c-2 8-8 14-14 14-4 0-6-1-6-4z", d.lit(tip))


@app("inkscape", ["inkscape", "org.inkscape.Inkscape"], group="third")
def inkscape(d, small):
    """a dark peak, its snow cap running down, one drop of ink"""
    d.halo(64, 98, 18, "blue", .7)
    peak = "M58.8 29a6 6 0 0 1 10.4 0l31 53.4A6 6 0 0 1 95 91.4H33a6 6 0 0 1-5.2-9z"
    d.path(peak, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (peak, d.m["screen_line"]))
    d.vol(peak)
    cap = ("M58.8 29a6 6 0 0 1 10.4 0L86 58c-2.4 2.4-5.6 2-7.6-.6-1.6 5.6-3.6 11.6-7.4 11.6s-5-5.6-5.4-9.6"
           "c-2.6 3.6-6.6 3.6-8.6.4-2.4 3-6.4 3.4-9 .4z")
    d.path(cap, d.paper())
    drop = "M64 92c3.6 5.2 6 8.4 6 11a6 6 0 0 1-12 0c0-2.6 2.4-5.8 6-11z" if not small else "M64 92c4 5 7 8.6 7 11.4a7 7 0 0 1-14 0c0-2.8 3-6.4 7-11.4z"
    d.path(drop, d.lit("blue"))


@app("remote-desktop-manager", ["com.devolutions.remotedesktopmanager", "remotedesktopmanager", "remote-desktop-manager",
                                "devolutions-remote-desktop-manager"], group="third")
def rdm(d, small):
    """a screen with a link running both ways"""
    screen = rr(24, 28, 80, 54, 8)
    d.well(screen)
    d.path(rr(58, 82, 12, 10, 1), d.metal())
    base = rr(42, 92, 44, 8, 4)
    d.path(base, d.silver())
    d.halo(64, 55, 28, "red", .5)
    w = 8 if small else 6
    d.stroke("M42 48h40l-8-8M86 62H46l8 8", d.lit("red"), w)


@app("qbittorrent", ["qbittorrent", "org.qbittorrent.qBittorrent", "qbittorrent-nox"], group="third")
def qbittorrent(d, small):
    """qBittorrent's own mark: the white "qb" in the blue disc"""
    c = B["qbittorrent"]
    d.halo(64, 64, 50, c, .32)
    disc(d, 64, 64, 40, d.lit(c))
    w = 8.5 if small else 7
    r = 10.5
    ink = d.paper()
    d.add('<circle cx="49.5" cy="66" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (r, ink, w))
    d.add('<circle cx="78.5" cy="66" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (r, ink, w))
    d.stroke("M%g 56V90M%g 38V76" % (49.5 + r, 78.5 - r), ink, w)

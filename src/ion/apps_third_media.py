"""Ion app icons for other makers' apps: video, music, 3D, games and Windows apps.

Each mark is an Ion interpretation of the brand (its silhouette and colour, on the keylines, with
Ion's light), not a copy of its logo. Colours that are not ions come from apps_third_base.BRAND.
"""

from core import app, rr
from apps_third_base import BRAND as B, circle, disc, dot, grad, poly, pt, ring, f


@app("vlc", ["vlc", "org.videolan.VLC", "vlc-qt"], group="third")
def vlc(d, small):
    """the traffic cone"""
    c = B["vlc"]
    d.halo(64, 70, 46, c, .42)
    base = rr(28, 88, 72, 14, 6)
    d.path(base, d.two(d.deep(c, .15), d.deep(c, .4)))
    d.vol(base)
    cone = "M58.4 26h11.2a4 4 0 0 1 3.9 3L88 92H40l14.5-63a4 4 0 0 1 3.9-3z"
    d.path(cone, d.lit(c))
    d.vol(cone)

    def band(y0, y1):
        x0, x1 = 54.5 - (y0 - 30) * 14.5 / 62, 54.5 - (y1 - 30) * 14.5 / 62
        return "M%s %sH%sL%s %sH%sz" % (f(x0), y0, f(128 - x0), f(128 - x1), y1, f(x1))
    for y0, y1 in (((48, 58), (72, 82)) if not small else ((46, 58), (70, 82))):
        d.path(band(y0, y1), d.paper())


@app("mpv", ["mpv", "io.mpv.Mpv"], group="third")
def mpv(d, small):
    """a violet disc, a ring in it, a play mark"""
    c = B["mpv"]
    d.halo(64, 64, 50, c, .34)
    disc(d, 64, 64, 40, d.lit(c))
    disc(d, 66, 62, 26, d.deep(c, .45), volume=False)
    if not small:
        d.path(ring(66, 62, 26, 24), d.light(c, .4))
    d.path("M58 49.5v25a2 2 0 0 0 3 1.7l20-12.5a2 2 0 0 0 0-3.4l-20-12.5a2 2 0 0 0-3 1.7z", d.paper())


@app("spotify", ["spotify", "spotify-client", "com.spotify.Client", "spotify-launcher"], group="third")
def spotify(d, small):
    """a green disc, three sound arcs"""
    c = B["spotify"]
    d.halo(64, 64, 50, c, .32)
    disc(d, 64, 64, 40, d.lit(c))
    ink = d.deep(c, .78)
    if small:
        d.stroke("M40 50c16-5 34-3 48 5M43 66c13-4 27-3 38 4M46 81c10-3 21-2 30 3", ink, 8)
    else:
        d.stroke("M38 50c17-5.5 36-3.5 51 5", ink, 8)
        d.stroke("M42 66c14-4.2 29-3 41 4.2", ink, 7)
        d.stroke("M45.5 81c11-3.2 22.5-2.3 32 3", ink, 6)


@app("youtube", ["youtube", "com.youtube.YouTube", "youtube-music", "freetube", "io.freetubeapp.FreeTube",
                 # YouTube installed as an app from Chrome or Edge (the id is the site's, the same everywhere)
                 "chrome-agimnkijcaahngcdmfeangaknmldooml-Default", "msedge-agimnkijcaahngcdmfeangaknmldooml-Default"],
     group="third")
def youtube(d, small):
    """YouTube's red and its white play triangle on a disc (2026-12-16, the user's pick over the
    mark's own rounded screen: the disc keeps the dock's rhythm beside Chrome and WhatsApp)"""
    c = B["youtube"]
    d.halo(64, 64, 50, c, .3)
    face = circle(64, 64, 45 if small else 44)
    d.path(face, grad(d, [(0, d.light(c, .1)), (.5, c), (1, d.deep(c, .14))]))
    d.vol(face)
    h = 34 if small else 32                      # the triangle's height
    w = h * .87
    x0 = 66 - w / 3                              # its centroid a hair right of the middle, so it reads centred
    white = d.m["paper_top"]                     # flat: the mark's triangle is plain white, no shading
    d.add('<path d="M%.2f %.2fL%.2f 64L%.2f %.2fz" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>'
          % (x0, 64 - h / 2, x0 + w, x0, 64 + h / 2, white, white))


@app("steam", ["steam", "com.valvesoftware.Steam", "steam-native", "steam-runtime"], group="third")
def steam(d, small):
    """the deep blue disc with the piston: a ring, an arm, a pin"""
    c, deep = B["steam"], B["steam_deep"]
    d.halo(64, 64, 50, c, .34)
    face = circle(64, 64, 40)
    d.path(face, grad(d, [(0, d.light(c, .05)), (.55, d.deep(c, .45)), (1, deep)], 0, 0, .6, 1))
    d.vol(face)
    w = 12 if small else 10
    d.stroke("M50 78L76 54", d.silver(), w)
    d.path(ring(78, 52, 15, 9 if not small else 7), d.silver())
    if not small:
        dot(d, 78, 52, 6, d.silver())
    d.path(circle(48, 80, 11 if not small else 12), d.silver())
    dot(d, 48, 80, 5, d.deep(c, .5))
    d.stroke("M28 72L44 79", d.silver(), 8 if small else 6)


@app("blender", ["blender", "org.blender.Blender", "blender-4.0", "blender-3.6"], group="third")
def blender(d, small):
    """the orange ring with its blue eye and the prongs that fling it"""
    o, b = B["blender_orange"], B["blender_blue"]
    d.halo(74, 62, 34, b, .5)
    w = 12 if small else 10
    d.stroke("M64 76L30 98M60 52H30", d.lit(o), w)
    ringp = ring(74, 62, 28, 16)
    d.path(ringp, d.lit(o))
    d.vol(ringp)
    disc(d, 74, 62, 16, d.paper(), volume=False)
    disc(d, 75, 61, 10 if not small else 11, d.lit(b))


@app("obs", ["com.obsproject.Studio", "obs", "obs-studio", "obsproject"], group="third")
def obs(d, small):
    """a dark disc, three blades turning round its middle"""
    d.halo(64, 64, 50, "violet", .26)
    face = circle(64, 64, 40)
    d.path(face, d.screen())
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"/>' % (face, d.m["screen_line"]))
    d.vol(face)
    R, r = (16, 11) if not small else (18, 10.5)
    for k in range(3):
        a = -90 + 120 * k
        # the blade: a round head and a tail that thins along the circle to the next head
        outer, inner = [], []
        for i in range(17):
            t = i / 16
            ang, w = a + 105 * t, r * (1 - t) ** 1.2
            outer.append(pt(64, 64, R + w, ang))
            inner.append(pt(64, 64, R - w, ang))
        d.path(poly(outer + inner[::-1]), d.paper())
        hx, hy = pt(64, 64, R, a)
        d.path(circle(hx, hy, r), d.paper())
        if not small:
            dot(d, hx, hy, 4.5, d.screen())


@app("audacity", ["audacity", "org.audacityteam.Audacity"], group="third")
def audacity(d, small):
    """headphones round an orange sound wave"""
    o, b = B["audacity"], B["audacity_blue"]
    d.halo(64, 68, 36, o, .5)
    d.stroke("M32 76V64a32 32 0 0 1 64 0v12", d.two(d.light(b, .2), d.deep(b, .2)), 8 if small else 7)
    for x in (24, 86):
        cup = rr(x, 64, 18, 34, 8)
        d.path(cup, d.lit(b))
        d.vol(cup)
    w = 6 if small else 5
    bars = ((52, 12), (64, 28), (76, 16)) if small else ((50, 10), (57, 22), (64, 32), (71, 18), (78, 8))
    for x, h in bars:
        d.path(rr(x - w / 2, 80 - h / 2, w, h, w / 2), d.lit(o))


@app("wine", ["wine", "wine-winecfg", "winecfg", "wine-notepad"], group="third")
def wine(d, small):
    """a glass of red wine"""
    c = B["wine"]
    d.halo(64, 52, 30, c, .55)
    glass = "M40 24h48c0 14 2 30-6 40-4 5-10 8-14 8h-8c-4 0-10-3-14-8-8-10-6-26-6-40z"
    d.path(glass, d.silver(), ' fill-opacity=".35"')
    wine = "M41 42h46c-.4 8-2 16-5 22-4 5-10 8-14 8h-8c-4 0-10-3-14-8-3-6-4.6-14-5-22z"
    d.path(wine, d.lit(c))
    d.vol(wine)
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="2"/>' % (glass, d.silver()))
    d.path("M61 72h6v22h-6z", d.silver())
    d.path(rr(44, 94, 40, 8, 4), d.silver())


@app("bottles", ["com.usebottles.bottles", "bottles"], group="third")
def bottles(d, small):
    """a bottle"""
    c = B["bottles"]
    d.halo(64, 72, 40, c, .45)
    d.path(rr(56, 24, 16, 10, 3), d.silver())
    bottle = "M58 34h12v10c0 4 4 6 9 10 4 3.2 7 8 7 14v28a8 8 0 0 1-8 8H50a8 8 0 0 1-8-8V68c0-6 3-10.8 7-14 5-4 9-6 9-10z"
    d.path(bottle, d.lit(c))
    d.vol(bottle)
    d.path(rr(48, 70, 32, 20, 4), d.paper())
    if not small:
        d.path(rr(54, 77, 20, 6, 3), d.light(c, 0))

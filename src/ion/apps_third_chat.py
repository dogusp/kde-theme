"""Ion app icons for other makers' apps: chat and calls.

Each mark is the maker's real logo in its own colours, set in the one frame with Ion's light (the
user's rule, 2026-12-16). Colours that are not ions come from apps_third_base.BRAND.
"""

from core import app, rr
from apps_third_base import BRAND as B, circle, disc, dot, pt, f


@app("discord", ["discord", "com.discordapp.Discord", "discord-ptb", "discord-canary", "vesktop", "dev.vencord.Vesktop"], group="third")
def discord(d, small):
    """the round game-pad face, two eyes"""
    c = B["discord"]
    d.halo(64, 66, 48, c, .42)
    face = ("M45.5 33.5c4.6-1.4 9.4-2.3 12.8-1.7l1.5 3.2a63 63 0 0 1 8.4 0l1.5-3.2c3.4-.6 8.2.3 12.8 1.7 1.8.6 3.3 1.8 4.2 3.5"
            "C93 48 97.5 61.5 96.8 78.6a4 4 0 0 1-1.6 3C90 85.6 84.6 88.6 79 90.4l-4.2-6.6c-3.3 1-7 1.6-10.8 1.6s-7.5-.6-10.8-1.6"
            "L49 90.4c-5.6-1.8-11-4.8-16.2-8.8a4 4 0 0 1-1.6-3C30.5 61.5 35 48 41.3 37c.9-1.7 2.4-2.9 4.2-3.5z")
    d.path(face, d.lit(c))
    d.vol(face)
    for x in (52, 76):
        d.add('<ellipse cx="%d" cy="64" rx="%s" ry="%s" fill="%s"/>' % (x, 7 if small else 6.5, 8 if small else 7.5, d.screen()))


@app("slack", ["slack", "com.slack.Slack"], group="third")
def slack(d, small):
    """four bars and their tabs, turning round the middle"""
    d.halo(64, 64, 48, B["slack_blue"], .3)
    w = 12
    parts = [
        (B["slack_blue"], rr(28, 50, 34, w, 6), rr(50, 28, w, 18, 6)),
        (B["slack_green"], rr(66, 28, w, 34, 6), rr(82, 50, 18, w, 6)),
        (B["slack_yellow"], rr(66, 66, 34, w, 6), rr(66, 82, w, 18, 6)),
        (B["slack_red"], rr(50, 66, w, 34, 6), rr(28, 66, 18, w, 6)),
    ]
    if small:
        # no tabs, wider bars: the four colours turning is what reads at 16 px
        parts = [(B["slack_blue"], rr(28, 46, 36, 16, 8)), (B["slack_green"], rr(68, 28, 16, 36, 8)),
                 (B["slack_yellow"], rr(64, 66, 36, 16, 8)), (B["slack_red"], rr(44, 64, 16, 36, 8))]
    for col, *shapes in parts:
        for p in shapes:
            d.path(p, d.lit(col))
            d.vol(p)


@app("telegram", ["telegram", "org.telegram.desktop", "telegram-desktop", "telegramdesktop"], group="third")
def telegram(d, small):
    """a blue disc, a paper plane"""
    c = B["telegram"]
    d.halo(64, 64, 50, c, .32)
    disc(d, 64, 64, 40, d.lit(c))
    plane = ("M33.6 62.4l49.8-19.6c2.6-1 5 .7 4.4 3.7l-8.4 39.4c-.6 2.8-2.4 3.5-4.8 2.1L62 79l-6.2 6c-.7.7-1.3 1.2-2.6 1.2"
             "l.9-13.2 24-21.7c1-.9-.2-1.4-1.6-.6L46.8 69.4 34 65.4c-2.8-.9-2.8-2.8-.4-3z")
    d.path(plane, d.paper())


@app("signal", ["signal-desktop", "org.signal.Signal", "signal"], group="third")
def signal(d, small):
    """a speech bubble in a dashed ring"""
    c = B["signal"]
    d.halo(64, 64, 46, c, .42)
    if small:
        d.add('<circle cx="64" cy="64" r="37" fill="none" stroke="%s" stroke-width="6"/>' % d.light(c, .2))
    else:
        d.add('<circle cx="64" cy="64" r="37" fill="none" stroke="%s" stroke-width="5" stroke-dasharray="11.6 4" '
              'transform="rotate(-80 64 64)"/>' % d.light(c, .2))
    bubble = "M64 36a28 28 0 1 1-13.6 52.5L38 92l3.5-12.4A28 28 0 0 1 64 36z"
    d.path(bubble, d.lit(c))
    d.vol(bubble)


@app("element", ["element-desktop", "im.riot.Riot", "element", "io.element.Element"], group="third")
def element(d, small):
    """a green disc, four arcs turning round the middle"""
    c = B["element"]
    d.halo(64, 64, 50, c, .32)
    disc(d, 64, 64, 40, d.lit(c))
    w = 9 if small else 7.5
    arcs = []
    for k in range(4):
        a0 = -150 + 90 * k
        ox, oy = pt(0, 0, 7, a0 + 45 - 90)
        p0 = pt(64 + ox, 64 + oy, 16, a0)
        p1 = pt(64 + ox, 64 + oy, 16, a0 + 90)
        arcs.append("M%s %sA16 16 0 0 1 %s %s" % (f(p0[0]), f(p0[1]), f(p1[0]), f(p1[1])))
    d.stroke("".join(arcs), d.paper(), w)


@app("zoom", ["zoom", "Zoom", "us.zoom.Zoom", "zoom-videocall"], group="third")
def zoom(d, small):
    """a blue disc, a camera"""
    c = B["zoom"]
    d.halo(64, 64, 50, c, .32)
    disc(d, 64, 64, 40, d.lit(c))
    d.path(rr(38, 50, 36, 28, 7), d.paper())
    d.path("M78 60.5l10.6-6.8a2 2 0 0 1 3.1 1.7v17.2a2 2 0 0 1-3.1 1.7L78 67.5z", d.paper())


@app("teams", ["teams-for-linux", "com.github.IsmaelMartinez.teams_for_linux", "teams", "com.microsoft.Teams", "msteams", "ms-teams",
               "teams-insiders"], group="third")
def teams(d, small):
    """two people, the nearer one in front"""
    c = B["teams"]
    d.halo(60, 70, 46, c, .42)
    back = d.light(c, .3)
    dot(d, 84, 42, 10, back)
    d.path("M70 58h24a6 6 0 0 1 6 6v18a12 12 0 0 1-12 12h-4c-8 0-14-6-14-14z", back)
    head = circle(54, 42, 13)
    body = "M30 66a6 6 0 0 1 6-6h36a6 6 0 0 1 6 6v18a20 20 0 0 1-20 20h-8a20 20 0 0 1-20-20z"
    for p in (head, body):
        d.path(p, d.lit(c))
        d.vol(p)


@app("whatsapp", ["whatsapp", "com.rtosta.zapzap", "zapzap", "whatsapp-for-linux", "com.github.eneshecan.WhatsAppForLinux",
                  "whatsapp-desktop", "whatsie",
                  # WhatsApp Web installed as an app from Chrome or Edge (the id is the site's, the same everywhere)
                  "chrome-hnpfjngllnobngcgfapefoaidbinmjnm-Default", "msedge-hnpfjngllnobngcgfapefoaidbinmjnm-Default"], group="third")
def whatsapp(d, small):
    """a round speech bubble with a handset"""
    c = B["whatsapp"]
    d.halo(64, 64, 48, c, .4)
    bubble = "M64 26a38 38 0 1 1-18.5 71.2L28 102l4.9-16.9A38 38 0 0 1 64 26z"
    d.path(bubble, d.lit(c))
    d.vol(bubble)
    d.path(circle(64, 64, 29), d.deep(c, .2) if small else d.light(c, .08))
    phone = ("M51 46c1.6-1.4 3.6-1.2 4.6.6l3.6 6.6c.8 1.5.5 3.2-.7 4.2l-2.4 2c2.2 4.8 6.2 9 11.2 11.4l2.2-2.4"
             "c1.1-1.2 2.8-1.4 4.2-.6l6.4 3.6c1.8 1 2 3.2.6 4.6l-2.6 2.6c-2.2 2.2-5.4 3-8.4 2C59 82.4 48.6 72 44.6 61"
             "c-1-3 0-6.2 2-8.4z")
    d.path(phone, d.paper())


@app("gather", ["gather", "gather-town", "town.gather.Gather",
                # Gather installed as an app from Chrome or Edge (the id is the site's, the same everywhere)
                "chrome-odfllpnblbooflbcapnoijdnnglhpmii-Default", "msedge-odfllpnblbooflbcapnoijdnnglhpmii-Default"],
     group="third")
def gather(d, small):
    """Gather's own mark: a bunch of grapes in white rings on its black square, the stem a Y"""
    sq = rr(20, 20, 88, 88, 18)
    d.path(sq, d.screen())
    d.vol(sq)
    w = 3.6 if small else 2.7
    d.add('<g transform="translate(64 64) scale(1.3) translate(-60.6 -64.5)">')
    rings = ((74.5, 51), (60, 59.2), (45.5, 67.2), (75.7, 68.1), (61, 76.2), (75.7, 85.3))
    for x, y in rings:
        d.add('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (f(x), f(y), f(6.9 - w / 2), d.m["paper_top"], f(w)))
    d.stroke("M52.3 44.8L46.2 37M52.3 44.8L61 38.8M52.3 44.8L53.6 52.5", d.m["paper_top"], w)
    d.add("</g>")

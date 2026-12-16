"""Ion app icons for other makers' apps: the brand colours and the geometry they share.

Registers no icon; apps_third_*.py import it. A brand's mark is redrawn in Ion's language (keylines,
one lit part with its halo, vol() light, a small cut), never traced: what is kept is its silhouette
and its colour, so it reads at a glance.

BRAND: the makers' colours, from the palette (icons.brands), the only colours in Ion that are not the
theme's. A brand colour stands in for the ion: it is the icon's lit part.
"""

import math

from core import TOK

BRAND = {k: tuple(v) if isinstance(v, list) else v for k, v in TOK["brands"].items() if k != "comment"}


def f(x):
    return ("%.2f" % x).rstrip("0").rstrip(".")


def pt(cx, cy, r, deg):
    """a point on a circle; degrees clockwise from the right, as the screen's y runs down"""
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def circle(cx, cy, r, ccw=False):
    s = 1 if ccw else 0
    return "M%s %sa%s %s 0 1 %d %s 0a%s %s 0 1 %d %s 0z" % (f(cx - r), f(cy), f(r), f(r), s, f(2 * r), f(r), f(r), s, f(-2 * r))


def ring(cx, cy, R, r):
    """a ring: the inner circle runs the other way, so the hole is a real hole"""
    return circle(cx, cy, R) + circle(cx, cy, r, ccw=True)


def poly(pts):
    return "M" + "L".join("%s %s" % (f(x), f(y)) for x, y in pts) + "z"


def lune(c1, R, c2, r):
    """the disc (c1, R) less the disc (c2, r): a crescent; the circles must cross"""
    (x1, y1), (x2, y2) = c1, c2
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy)
    a = (R * R - r * r + d * d) / (2 * d)
    h = math.sqrt(R * R - a * a)
    ux, uy = dx / d, dy / d
    px, py = x1 + a * ux, y1 + a * uy
    A = (px - h * uy, py + h * ux)
    B = (px + h * uy, py - h * ux)
    M1 = (x1 - R * ux, y1 - R * uy)    # the far side of the big disc
    M2 = (x2 - r * ux, y2 - r * uy)    # the near side of the cut

    def sweep(c, p, m):
        return 1 if (p[0] - c[0]) * (m[1] - c[1]) - (p[1] - c[1]) * (m[0] - c[0]) > 0 else 0
    return "M%s %sA%s %s 0 %d %d %s %sA%s %s 0 %d %d %s %sz" % (
        f(A[0]), f(A[1]), f(R), f(R), 1 if a > 0 else 0, sweep(c1, A, M1), f(B[0]), f(B[1]),
        f(r), f(r), 1 if d - a < 0 else 0, sweep(c2, B, M2), f(A[0]), f(A[1]))


def grad(d, stops, x1=0, y1=0, x2=0, y2=1):
    """a linear gradient over the object's box; stops are (offset, colour) or (offset, colour, opacity)"""
    i = d.gid()
    d.defs.append('<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>' % (
        i, x1, y1, x2, y2, "".join('<stop offset="%s" stop-color="%s" stop-opacity="%s"/>' % (s[0], s[1], s[2] if len(s) > 2 else 1)
                                   for s in stops)))
    return "url(#%s)" % i


def disc(d, cx, cy, r, paint, volume=True):
    p = circle(cx, cy, r)
    d.path(p, paint)
    if volume:
        d.vol(p)
    return p


def dot(d, cx, cy, r, paint, extra=""):
    d.add('<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (f(cx), f(cy), f(r), paint, extra))


def tile(d, x, y, w, h, r, paint, volume=True):
    from core import rr
    p = rr(x, y, w, h, r)
    d.path(p, paint)
    if volume:
        d.vol(p)
    return p


def ink(d):
    """the dark glass a mark sits in, the same in both variants (a terminal's screen)"""
    return d.screen()

"""Ion app icons: small drawing helpers shared by the apps_kde_* files (they register no icon).

Shapes that several KDE app icons share: a disc with volume, a monitor, a speech bubble, a sheet with
text lines. Everything still comes from AppDoc's materials; nothing here holds a colour.
"""

from core import rr


def cpath(cx, cy, r):
    """a circle as a path, so vol() and sheet() can take it"""
    return "M%g %ga%g %g 0 1 0 %g 0a%g %g 0 1 0 %g 0z" % (cx - r, cy, r, r, 2 * r, r, r, -2 * r)


def circle(d, cx, cy, r, fill, extra=""):
    d.add('<circle cx="%g" cy="%g" r="%g" fill="%s"%s/>' % (cx, cy, r, fill, extra))


def solid(d, path, fill, top=True):
    """an object: its fill and the one volume layer"""
    d.path(path, fill)
    d.vol(path, top)


def disc(d, cx, cy, r, fill, top=True):
    solid(d, cpath(cx, cy, r), fill, top)


def lines(d, x, ys, widths, h=5, paint=None):
    """text lines on a sheet"""
    for y, w in zip(ys, widths):
        d.path(rr(x, y, w, h, h / 2), paint or d.m["text_line"])


def monitor(d, x=24, y=28, w=80, h=56, stand=True, small=False):
    """a display: dark glass in a thin bezel on a silver foot; returns the glass box (x, y, w, h)"""
    if stand:
        d.path("M56 %gh16l3 10H53z" % (y + h - 2), d.metal())
        foot = rr(44, y + h + 7, 40, 5 if small else 4, 2)
        solid(d, foot, d.silver(), top=False)
    body = rr(x, y, w, h, 8)
    d.path(body, d.key())
    d.vol(body)
    gx, gy, gw, gh = x + 4, y + 4, w - 8, h - 8
    d.path(rr(gx, gy, gw, gh, 4.5), d.screen())
    return gx, gy, gw, gh


def bubble(x, y, w, h, r, tail="left"):
    """a speech bubble: a rounded box whose tail grows out of its bottom left or right corner"""
    if tail == "left":
        return ("M%g %gH%gA%g %g 0 0 1 %g %gV%gA%g %g 0 0 1 %g %gH%gL%g %gQ%g %g %g %gV%gA%g %g 0 0 1 %g %gz"
                % (x + r, y, x + w - r, r, r, x + w, y + r, y + h - r, r, r, x + w - r, y + h, x + 26, x + 6, y + h + 10,
                   x + 1, y + h + 1, x, y + h - r, y + r, r, r, x + r, y))
    return ("M%g %gH%gA%g %g 0 0 1 %g %gV%gQ%g %g %g %gL%g %gH%gA%g %g 0 0 1 %g %gV%gA%g %g 0 0 1 %g %gz"
            % (x + r, y, x + w - r, r, r, x + w, y + r, y + h - r, x + w - 1, y + h + 1, x + w - 6, y + h + 10,
               x + w - 26, y + h, x + r, r, r, x, y + h - r, y + r, r, r, x + r, y))


def poly(points, r=2):
    """a closed polygon with every corner rounded by about r (a quadratic through the corner)"""
    n = len(points)
    out = []
    for i, (px, py) in enumerate(points):
        ax, ay = points[i - 1]
        bx, by = points[(i + 1) % n]
        la = ((ax - px) ** 2 + (ay - py) ** 2) ** .5
        lb = ((bx - px) ** 2 + (by - py) ** 2) ** .5
        ta, tb = min(r / la, .5), min(r / lb, .5)
        p1 = (px + (ax - px) * ta, py + (ay - py) * ta)
        p2 = (px + (bx - px) * tb, py + (by - py) * tb)
        out.append("%s%.2f %.2fQ%g %g %.2f %.2f" % ("M" if i == 0 else "L", p1[0], p1[1], px, py, p2[0], p2[1]))
    return "".join(out) + "z"


def arrow(cx, tail, tip, stem, head, head_h, r=2):
    """an arrow from tail to tip along y (tip below tail points down)"""
    s = 1 if tip > tail else -1
    base = tip - s * head_h
    return poly([(cx - stem / 2, tail), (cx + stem / 2, tail), (cx + stem / 2, base), (cx + head / 2, base), (cx, tip),
                 (cx - head / 2, base), (cx - stem / 2, base)], r)


def sector(cx, cy, r0, r1, a0, a1):
    """a ring's piece from angle a0 to a1 (degrees, clockwise from twelve o'clock), between radii r0 and r1"""
    import math

    def pt(r, a):
        t = math.radians(a)
        return cx + r * math.sin(t), cy - r * math.cos(t)
    big = 1 if a1 - a0 > 180 else 0
    (x0, y0), (x1, y1) = pt(r1, a0), pt(r1, a1)
    (x2, y2), (x3, y3) = pt(r0, a1), pt(r0, a0)
    return ("M%.2f %.2fA%g %g 0 %d 1 %.2f %.2fL%.2f %.2fA%g %g 0 %d 0 %.2f %.2fz"
            % (x0, y0, r1, r1, big, x1, y1, x2, y2, r0, r0, big, x3, y3))


def ring(cx, cy, r0, r1):
    """an annulus as one path; draw it with eo() (even-odd), so the hole shows the frame"""
    return cpath(cx, cy, r1) + cpath(cx, cy, r0)


def eo(d, path, fill, top=True):
    """solid() for a path with holes: the fill and the volume layer both even-odd"""
    from core import BLACK, WHITE
    d.path(path, fill, ' fill-rule="evenodd"')
    d.path(path, d.lin([(0, WHITE, .22), (.38, WHITE, 0), (.62, BLACK, 0), (1, BLACK, .16)]), ' fill-rule="evenodd"')
    if top:
        d.add('<path d="%s" fill="none" stroke="%s" stroke-width="1"/>' % (path, d.lin([(0, WHITE, .55), (.12, WHITE, 0), (1, WHITE, 0)])))


def gear(cx, cy, ro, ri, n, hole=0, r=1.5):
    """a gear wheel of n teeth between radii ri and ro, with a round hole (draw with eo())"""
    import math
    step = 360.0 / n
    pts = []
    for i in range(n):
        a = i * step
        for rad, off in ((ri, -.3), (ro, -.17), (ro, .17), (ri, .3)):
            t = math.radians(a + off * step)
            pts.append((cx + rad * math.sin(t), cy - rad * math.cos(t)))
    p = poly(pts, r)
    return p + cpath(cx, cy, hole) if hole else p


def sparkle(cx, cy, r, k=.2):
    """a four-point sparkle with curved sides"""
    q = r * k
    return ("M%g %gQ%g %g %g %gQ%g %g %g %gQ%g %g %g %gQ%g %g %g %gz"
            % (cx, cy - r, cx + q, cy - q, cx + r, cy, cx + q, cy + q, cx, cy + r, cx - q, cy + q, cx - r, cy, cx - q, cy - q, cx, cy - r))


def window(d, x, y, w, h, bar, bar_h=12, r=8, body=None):
    """a window: a sheet (or a body paint) with a title bar in `bar`; returns the client box (x, y, w, h)"""
    box = rr(x, y, w, h, r)
    if body is None:
        d.sheet(box)
    else:
        d.path(box, body)
    d.path("M%g %gh%ga%g %g 0 0 1 %g %gv%gH%gv-%ga%g %g 0 0 1 %g-%gz"
           % (x + r, y, w - 2 * r, r, r, r, r, bar_h - r, x, bar_h - r, r, r, r, r), bar)
    d.vol(box, top=False)
    return x, y + bar_h, w, h - bar_h


def lens(d, cx, cy, r, small, glass=True, ion="green"):
    """a magnifier: a lit rim (the ion), dark glass, a silver handle down to the right"""
    k = .7071
    w = 15 if small else 13
    x0, y0 = cx + (r + 4) * k, cy + (r + 4) * k
    d.stroke("M%g %gL%g %g" % (x0, y0, x0 + 24, y0 + 24), d.silver(), w)
    d.stroke("M%g %gL%g %g" % (x0 - 2, y0 - 2, x0 + 6, y0 + 6), d.key(), w + 1)
    t = 11 if small else 9
    if glass:
        d.path(cpath(cx, cy, r - t + 1), d.screen(), ' fill-opacity=".8"')
        d.stroke("M%g %ga%g %g 0 0 1 %g-%g" % (cx - (r - t) * .7, cy - 2, r - t, r - t, (r - t) * .5, (r - t) * .55),
                 d.m["paper_top"], 3, ' stroke-opacity=".45"')
    d.halo(cx, cy, r + 10, ion, .45)
    eo(d, ring(cx, cy, r - t, r), d.lit(ion))

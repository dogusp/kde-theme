"""Ion app icons: the launcher's categories rounds 1 and 2 left out, in the app frame like
apps_kde_categories.py's: education and science cyan, the network blue, engineering amber (a tool,
like the utilities). Keylines and the one-ion rule as in core.py.
"""

from core import app, rr
from apps_kde_parts import bubble, circle, cpath, eo, poly, ring, solid

G = "categories"


@app("cat-language", ["applications-education-language"], G)
def language(d, small):
    """languages: two speech bubbles, one answering the other, the front one lit"""
    back = bubble(24, 24, 56, 40, 14, "left")
    solid(d, back, d.silver())
    if not small:
        d.path(rr(34, 36, 30, 5, 2.5), d.m["rib"])
        d.path(rr(34, 46, 20, 5, 2.5), d.m["rib"])
    front = bubble(48, 52, 56, 40, 14, "right")
    d.add('<path d="%s" fill="none" stroke="%s" stroke-width="4" stroke-linejoin="round"/>' % (front, d.m["frame_bottom"]))
    d.halo(76, 72, 34, "cyan", .5)
    solid(d, front, d.lit("cyan"))
    ink = d.deep("cyan", .6)
    if small:
        d.path(rr(60, 66, 32, 8, 4), ink)
    else:
        d.path(rr(58, 64, 36, 5, 2.5), ink)
        d.path(rr(58, 74, 24, 5, 2.5), ink)


@app("cat-mathematics", ["applications-education-mathematics"], G)
def mathematics(d, small):
    """mathematics: plus, minus, times and equals on a lit tile"""
    tile = rr(28, 28, 72, 72, 16)
    d.halo(64, 64, 48, "cyan", .38)
    solid(d, tile, d.lit("cyan"))
    ink = d.deep("cyan", .62)
    if small:
        d.stroke("M48 52v24M36 64h24", ink, 9)
        d.stroke("M72 58h20M72 70h20", ink, 9)
    else:
        w, a = 6, 7.5
        d.stroke("M46 %gv%gM%g 46h%g" % (46 - a, 2 * a, 46 - a, 2 * a), ink, w)
        d.stroke("M%g 46h%g" % (82 - a, 2 * a), ink, w)
        d.stroke("M%g %gl%g %gM%g %gl%g -%g" % (46 - a * .75, 82 - a * .75, a * 1.5, a * 1.5, 46 - a * .75, 82 + a * .75,
                                                a * 1.5, a * 1.5), ink, w)
        d.stroke("M%g 77h%gM%g 87h%g" % (82 - a, 2 * a, 82 - a, 2 * a), ink, w)


@app("cat-edu-science", ["applications-education-science"], G)
def edu_science(d, small):
    """science at school: a microscope, its tube lit"""
    w = 14 if small else 12
    d.stroke("M84 96V74a26 26 0 0 0-14-23", d.metal(), w)
    base = rr(32, 92, 64, 14, 6)
    solid(d, base, d.silver())
    stage = rr(36, 74, 36, 9 if small else 8, 3)
    d.path(stage, d.key())
    d.add('<g transform="rotate(-30 58 46)">')
    d.halo(58, 44, 30, "cyan", .5)
    tube = rr(48, 22, 20, 46, 6)
    solid(d, tube, d.lit("cyan"))
    d.path(rr(44, 16, 28, 10, 4), d.silver())
    d.path(rr(52, 66, 12, 10, 3), d.silver())
    d.add("</g>")


@app("cat-engineering", ["applications-engineering"], G)
def engineering(d, small):
    """engineering: a drafting set square, lit, over a silver rule"""
    rule = rr(24, 84, 80, 18, 4)
    solid(d, rule, d.silver())
    if not small:
        for x in range(32, 100, 8):
            d.path(rr(x - 1, 84, 2, 6 if (x - 32) % 16 else 9, 1), d.m["rib"])
    sq = poly([(30, 22), (30, 78), (86, 78)], 5)
    hole = poly([(42, 50), (42, 66), (58, 66)], 2)
    d.halo(48, 56, 38, "amber", .45)
    eo(d, sq + hole, d.lit("amber"))


@app("cat-network", ["applications-network"], G)
def network(d, small):
    """the network: three silver nodes tied to a lit one in the middle"""
    nodes = ((64, 28), (32, 92), (96, 92))
    w = 7 if small else 5.5
    for x, y in nodes:
        d.stroke("M64 66L%g %g" % (x, y), d.metal(), w)
    for x, y in nodes:
        solid(d, cpath(x, y, 12 if small else 11), d.silver())
    d.halo(64, 66, 30, "blue", .55)
    eo(d, ring(64, 66, 0.01, 18), d.lit("blue"))

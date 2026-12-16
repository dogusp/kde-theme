"""Ion symbolic kit for round 3 (registers no icon): composing with glyphs drawn elsewhere, and the small
badges the round-2 kit did not have.

The rules are sym_status_kit's and sym_actions_kit's: the 16 grid, drawn at the final size, box() for the
frame, strokes 2 on whole units, real holes, ONE SILHOUETTE PER FAMILY and THE BADGE in the 9..16 corner.

  - use(s, key) draws another module's glyph into this one at draw time, so a family stays one drawing
    (the Wi-Fi fan, the socket, the person, the envelope) instead of a copy that could drift. Its digest
    follows the base, so the check asks for a new measure whenever the base changes.
  - ext(key, name) reaches the shared geometry of the module that draws KEY, at draw time (a drawing module
    is not importable: importing it would register its icons twice).
  - The new badges keep to the 7 x 7 square (BX, BY, BR) and to the stroke weights of the round-2 ones.
"""

from core import SYMBOLIC
from sym_actions_kit import BR, BX, BY
from sym_status_kit import circle, ev, f, hull, line, polar, pt, rr


def ext(key, name):
    """NAME from the module that draws the glyph KEY (its shared geometry), looked up at draw time"""
    if key not in SYMBOLIC:
        raise RuntimeError("ion: %s is not loaded; add its module to ION_FILES" % key)
    return SYMBOLIC[key]["draw"].__globals__[name]


def use(s, key):
    """draw the glyph registered as KEY into s, unchanged"""
    SYMBOLIC[key]["draw"](s)


def group(s, transform, fn):
    s.add('<g transform="%s">' % transform)
    fn()
    s.add('</g>')


def mirror(s, fn):
    """draw fn() mirrored left to right about the 16 box's middle"""
    group(s, "matrix(-1 0 0 1 16 0)", fn)


# --- badges: 7 x 7 in the corner (9..16), as sym_actions_kit's -----------------------------------------

def b_gear(s, role="text"):
    """six teeth round a hole: the configure badge"""
    pts = []
    for i in range(6):
        a = i * 60
        for da, r in ((-22, 2.5), (-11, BR), (11, BR), (22, 2.5)):
            pts.append(polar(BX, BY, r, a + da))
    ev(s, "M" + "L".join(pt(p) for p in pts) + "z" + circle(BX, BY, 1.1), role)


def b_star(s, role="text"):
    pts = [polar(BX, BY + .3, BR + .2 if i % 2 == 0 else 1.5, i * 36) for i in range(10)]
    ev(s, "M" + "L".join(pt(p) for p in pts) + "z", role)


def b_bell(s, role="text"):
    ev(s, "M10.4 14V12.2a2.1 2.1 0 0 1 4.2 0V14l.6.5c.2.2.1.5-.2.5H10c-.3 0-.4-.3-.2-.5z" + rr(11.6, 15.3, 1.8, .7, .35), role)


def b_question(s, role="text"):
    line(s, "M10.9 11a1.6 1.6 0 1 1 2.4 1.4c-.5.3-.8.6-.8 1.2", role, 1.6)
    ev(s, circle(12.5, 15.3, .7), role)


def b_battery(s, role="text"):
    """a battery lying in the badge's square: case 6 x 4, the terminal 1 to its right"""
    ev(s, rr(9, 10.5, 6, 4, 1) + rr(10, 11.5, 4, 2, .3) + "M15.4 11.6h.2a.4.4 0 0 1 .4.4v1a.4.4 0 0 1-.4.4h-.2z", role)


def b_sync(s, role="text"):
    """two arrows chasing round the badge"""
    line(s, "M10 12a2.6 2.6 0 0 1 4.6-1.5M15 13a2.6 2.6 0 0 1-4.6 1.5", role, 1.4)
    ev(s, "M15.4 9.2v2.4H13zM9.6 15.8v-2.4H12z", role)


def b_play(s, role="text"):
    ev(s, hull([(10.4, 10), (15, 12.5), (10.4, 15)], 1), role)


def b_pause(s, role="text"):
    ev(s, rr(10, 9.5, 2, 6, 1) + rr(13, 9.5, 2, 6, 1), role)


def b_heart(s, role="text"):
    ev(s, "M12.5 15.6c-.2 0-.3 0-.4-.1C10.4 14 9 12.8 9 11.4 9 10.3 9.9 9.4 11 9.4c.6 0 1.2.3 1.5.8.3-.5.9-.8 1.5-.8"
          "1.1 0 2 .9 2 2 0 1.4-1.4 2.6-3.1 4.1-.1.1-.2.1-.4.1z", role)


def b_eye(s, role="text"):
    ev(s, "M9 12.5c.9-1.7 2-2.6 3.5-2.6s2.6.9 3.5 2.6c-.9 1.7-2 2.6-3.5 2.6S9.9 14.2 9 12.5z" + circle(BX, BY, 1.2), role)


def b_nope(s, role="text"):
    """a ring with a bar: refused, ignored"""
    line(s, circle(BX, BY, 2.7) + "M10.6 14.4 14.4 10.6", role, 1.4)


def b_phone(s, role="text"):
    ev(s, rr(10, 9, 5, 7, 1) + rr(11, 10, 3, 4, .3), role)


def b_level(s, level, role="text"):
    """a small gauge: a disc, the part used a sector in the role, the rest a ghost"""
    ev(s, circle(BX, BY, BR), "text", .3)
    if level:
        from sym_status_kit import sector
        ev(s, sector(BX, BY, BR, 0, level * 360) if level < 1 else circle(BX, BY, BR), role)


def b_flag(s, role="text"):
    """a pennant on its pole"""
    line(s, "M10 10v5.4", role, 1.4)
    ev(s, "M10.7 9.3h4.1c.4 0 .6.4.4.7l-1 1.5 1 1.5c.2.3 0 .7-.4.7h-4.1z", role)


def b_gift(s, role="text"):
    """a parcel: the lid over the box, the bow's two loops on top, the ribbon a gap down the middle"""
    ev(s, rr(9, 11, 3, 1.8, .5) + rr(13, 11, 3, 1.8, .5) + rr(9.6, 13.4, 2.4, 2.6, .5) + rr(13, 13.4, 2.4, 2.6, .5), role)
    line(s, "M12.5 10.6c-.6-1.2-2.2-1.6-2.2-.6 0 .6 1.2.6 2.2.6zM12.5 10.6c.6-1.2 2.2-1.6 2.2-.6 0 .6-1.2.6-2.2.6z", role, 1)


def dot_row(xs, y, w=2, h=2, r=.5):
    return "".join(rr(x, y, w, h, r) for x in xs)


__all__ = ["ext", "use", "group", "mirror", "b_gear", "b_star", "b_bell", "b_question", "b_battery", "b_sync", "b_play",
           "b_pause", "b_flag", "b_gift", "b_heart", "b_eye", "b_nope", "b_phone", "b_level", "dot_row", "f"]

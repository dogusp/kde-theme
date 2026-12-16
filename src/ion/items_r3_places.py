"""Ion places, round 3: the special folders rounds 1 and 2 left out (mail, saved searches, repositories).

Each is items_parts.folder with a glyph pressed into its flap, like items_places.py's. The glyphs they
need are drawn here on the same 48 grid, with the same pen.
"""

from core import item, rr
from items_parts import folder, glyph


@glyph("search")
def g_search(p):
    p.ring(20, 20, 13 if not p.small else 12.5)
    p.s("M30 30l12 12", 6 if not p.small else 8.5)


@glyph("plane")
def g_plane(p):
    """a paper plane flying to the top right"""
    p.f("M5 22.5L41.5 6.2a1.6 1.6 0 0 1 2.2 1.9L33 41.5a1.6 1.6 0 0 1-2.8.4L21.5 30z", "nonzero")
    if not p.small:
        p.s("M21.5 30L43 7", 3)
        p.f("M21.5 30l2 11 5-6.5z", "nonzero")


@glyph("outbox")
def g_outbox(p):
    """a letter waiting to go: the envelope, the arrow under it pointing on"""
    p.s(rr(6, 4, 36, 25, 5))
    if not p.small:
        p.s("M8 7l16 12L40 7", 3.6)
    p.s("M8 41h28M30 34l7 7-7 7" if not p.small else "M8 41h27M29 35l6 6-6 6")


@glyph("boxes")
def g_boxes(p):
    """a repository: three boxes, stacked"""
    if p.small:
        for x, y in ((3, 26), (26, 26), (14.5, 3)):
            p.f(rr(x, y, 19, 19, 4))
    else:
        for x, y in ((5, 26), (26, 26), (15.5, 5)):
            p.s(rr(x, y, 17, 17, 4))
            p.s("M%g %gh7" % (x + 5, y + 6), 3.4)


def _folder(key, names, sym):
    @item(key, names, "places")
    def draw(d, small):
        folder(d, small, sym)
    return draw


_folder("folder-saved-search", ["folder-saved-search"], "search")
_folder("mail-folder-sent", ["mail-folder-sent"], "plane")
_folder("mail-folder-outbox", ["mail-folder-outbox", "mail-outbox"], "outbox")
_folder("repository", ["repository"], "boxes")
_folder("folder-blender", ["folder-blender"], "cube")
_folder("folder-godot", ["folder-godot"], "gamepad")
_folder("user-bookmarks", ["user-bookmarks"], "bookmark")

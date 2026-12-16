"""Ion symbolic icons, round 3: office and drawing actions (table rows and columns, cell borders, stacking
order, grouping, shear) and Okular's colour modes.

Tables are insert-table's language: a body with its cells knocked out; the row or column an action adds is
lit in the accent, the one it removes in the negative colour. Borders are a 2 x 2 cell, every edge a bar
2 wide on whole units: the edges an action sets solid, the others a ghost.
"""

from core import symbolic
from sym_actions_kit import b_arrow, badge_room, dashed_square
from sym_status_kit import body, box, circle, ev, f, ghost, line, polar, pt, rr


# --- table rows and columns: a 2 x 2 table and the row (or column) the action is about, apart from it
def _table(x, y, w, h):
    """a table w x h with its four cells knocked out (ring 2, cells parted by 2)"""
    cw, ch = (w - 6) / 2, (h - 6) / 2
    return rr(x, y, w, h, 2) + "".join(rr(x + 2 + i * (cw + 2), y + 2 + j * (ch + 2), cw, ch, .4) for i in (0, 1) for j in (0, 1))


def _row_action(s, where, role):
    box(s, 0, 0, 16, 16)
    bar = {"above": rr(0, 0, 16, 4, 1.6), "below": rr(0, 12, 16, 4, 1.6),
           "left": rr(0, 0, 4, 16, 1.6), "right": rr(12, 0, 4, 16, 1.6)}[where]
    tab = {"above": _table(0, 6, 16, 10), "below": _table(0, 0, 16, 10),
           "left": _table(6, 0, 10, 16), "right": _table(0, 0, 10, 16)}[where]
    body(s, tab)
    body(s, bar, role)


for _key, _names, _where, _role in (
        ("edit-table-insert-row-above", ["edit-table-insert-row-above"], "above", "highlight"),
        ("edit-table-insert-row-below", ["edit-table-insert-row-below", "edit-table-insert-row-under", "insert-table-row"], "below", "highlight"),
        ("edit-table-insert-column-left", ["edit-table-insert-column-left"], "left", "highlight"),
        ("edit-table-insert-column-right", ["edit-table-insert-column-right"], "right", "highlight"),
        ("edit-table-delete-row", ["edit-table-delete-row"], "below", "negative"),
        ("edit-table-delete-column", ["edit-table-delete-column"], "right", "negative")):
    symbolic(_key, _names, group="r3-office")(lambda s, w=_where, r=_role: _row_action(s, w, r))


# --- cells merged or split: insert-table's frame, the top row one cell or two, lit
def _cells(s, merged):
    box(s, 0, 1, 16, 15)
    lit = rr(2, 3, 12, 5, .6) if merged else rr(2, 3, 5, 5, .6) + rr(9, 3, 5, 5, .6)
    rest = rr(2, 10, 5, 3, .6) + rr(9, 10, 5, 3, .6) if merged else rr(2, 10, 12, 3, .6)
    body(s, rr(0, 1, 16, 14, 2.4) + lit + rest)
    ev(s, lit, "highlight")


@symbolic("edit-table-cell-merge", ["edit-table-cell-merge"], group="r3-office")
def cell_merge(s):
    _cells(s, True)


@symbolic("edit-table-cell-split", ["edit-table-cell-split"], group="r3-office")
def cell_split(s):
    _cells(s, False)


# --- cell borders: the four outer edges and the two inner ones, each a bar 2 wide
EDGES = {"top": (3, 0, 10, 2), "bottom": (3, 14, 10, 2), "left": (0, 3, 2, 10), "right": (14, 3, 2, 10),
         "h": (2, 7, 12, 2), "v": (7, 2, 2, 12)}
# the outer corners: a quarter ring each (outer radius 3, inner 1), solid when an edge it joins is
CORNERS = {("top", "left"): "M0 3A3 3 0 0 1 3 0V2A1 1 0 0 0 2 3z",
           ("top", "right"): "M13 0a3 3 0 0 1 3 3H14a1 1 0 0 0-1-1z",
           ("bottom", "right"): "M16 13a3 3 0 0 1-3 3V14a1 1 0 0 0 1-1z",
           ("bottom", "left"): "M3 16a3 3 0 0 1-3-3H2a1 1 0 0 0 1 1z"}


def _bars(names):
    d = "".join("M%s %sh%sv%sh%sz" % (f(x), f(y), f(w), f(h), f(-w)) for x, y, w, h in (EDGES[n] for n in names))
    return d


def _border(s, solid, diagonal=None):
    box(s, 0, 0, 16, 16)
    on = [c for k, c in CORNERS.items() if set(k) & set(solid)]
    off = [c for k, c in CORNERS.items() if not set(k) & set(solid)]
    ghost_d = _bars([n for n in EDGES if n not in solid]) + "".join(off)
    if ghost_d:
        s.add('<path class="ColorScheme-Text" fill="currentColor" fill-opacity=".3" d="%s"/>' % ghost_d)
    if solid:
        s.add('<path class="ColorScheme-Text" fill="currentColor" d="%s"/>' % (_bars(solid) + "".join(on)))
    if diagonal:
        line(s, diagonal)


for _key, _solid, _diag in (
        ("format-border-set-all", ["top", "bottom", "left", "right", "h", "v"], None),
        ("format-border-set-external", ["top", "bottom", "left", "right"], None),
        ("format-border-set-internal", ["h", "v"], None),
        ("format-border-set-internal-horizontal", ["h"], None),
        ("format-border-set-internal-vertical", ["v"], None),
        ("format-border-set-top", ["top"], None),
        ("format-border-set-bottom", ["bottom"], None),
        ("format-border-set-left", ["left"], None),
        ("format-border-set-right", ["right"], None),
        ("format-border-set-none", [], None),
        ("format-border-set-diagonal-tl-br", [], "M2.5 2.5l11 11"),
        ("format-border-set-diagonal-bl-tr", [], "M2.5 13.5l11-11")):
    symbolic(_key, [_key], group="r3-office")(lambda s, so=_solid, d=_diag: _border(s, so, d))


# --- stacking order: two sheets overlapping, the one moved lit in the accent
BACK, FRONT = rr(0, 0, 10, 10, 2), rr(6, 6, 10, 10, 2)


@symbolic("object-order-front", ["object-order-front", "object-order-front-calligra"], group="r3-office")
def order_front(s):
    box(s, 0, 0, 16, 16)
    ghost(s, BACK, .35)
    s.add('<path d="%s" class="ColorScheme-Background" fill="currentColor" stroke="currentColor" stroke-width="2.4"/>' % FRONT)
    body(s, FRONT, "highlight")


@symbolic("object-order-back", ["object-order-back", "object-order-back-calligra"], group="r3-office")
def order_back(s):
    box(s, 0, 0, 16, 16)
    body(s, BACK, "highlight")
    s.add('<path d="%s" class="ColorScheme-Background" fill="currentColor" stroke="currentColor" stroke-width="2.4"/>' % FRONT)
    ghost(s, FRONT, .35)


# --- grouping: two shapes inside the selection's dashed frame, or apart with the frame a ghost
SHAPES = rr(3.5, 3.5, 5, 5, 1) + circle(10, 10, 2.6)


@symbolic("object-group", ["object-group", "object-group-calligra"], group="r3-office")
def group(s):
    box(s, 0, 0, 16, 16)
    ev(s, dashed_square(0, 0))
    ev(s, SHAPES)


@symbolic("object-ungroup", ["object-ungroup", "object-ungroup-calligra"], group="r3-office")
def ungroup(s):
    box(s, 0, 0, 16, 16)
    ghost(s, dashed_square(0, 0), .3)
    ev(s, SHAPES)


# --- shear: the square a ghost, the sheared shape over it
def _shear(s, d):
    box(s, 0, 0, 16, 16)
    ghost(s, rr(2, 2, 12, 12, 1.6), .3)
    body(s, d)


@symbolic("transform-shear-right", ["transform-shear-right", "transform-skew-horizontal"], group="r3-office")
def shear_right(s):
    _shear(s, "M5.4 2H16l-5.4 12H0z")


@symbolic("transform-shear-left", ["transform-shear-left"], group="r3-office")
def shear_left(s):
    _shear(s, "M0 2h10.6L16 14H5.4z")


@symbolic("transform-shear-up", ["transform-shear-up", "transform-skew-vertical"], group="r3-office")
def shear_up(s):
    _shear(s, "M2 5.4 14 0v10.6L2 16z")


@symbolic("transform-shear-down", ["transform-shear-down"], group="r3-office")
def shear_down(s):
    _shear(s, "M2 0l12 5.4V16L2 10.6z")


# --- Okular's colour modes
def drop(x, y):
    """a drop 7 x 10, its point at the top"""
    return "M%s %sc1.5 2 3.5 4.4 3.5 6.5a3.5 3.5 0 0 1-7 0c0-2.1 2-4.5 3.5-6.5z" % (f(x + 3.5), f(y))


def drop_hole(x, y):
    return "M%s %sc1 1.3 1.9 2.7 1.9 3.9a1.9 1.9 0 0 1-3.8 0c0-1.2.9-2.6 1.9-3.9z" % (f(x + 3.5), f(y + 2.6))


@symbolic("color-mode-black-white", ["color-mode-black-white"], group="r3-office")
def black_white(s):
    """two drops: one full, one empty"""
    box(s, 0, 3, 16, 13)
    body(s, drop(0, 3) + drop(9, 3) + drop_hole(9, 3))


@symbolic("color-mode-invert-image", ["color-mode-invert-image"], group="r3-office")
def invert_image(s):
    """the picture with what is light and what is dark swapped: a solid frame, the hill and the sun knocked out"""
    box(s, 0, 1, 16, 15)
    body(s, rr(0, 1, 16, 14, 2.4) + "M2 13 6.2 7.8c.4-.5 1.1-.5 1.5 0L10.4 11l1.2-1.4c.4-.5 1.1-.5 1.5 0L14 10.8V13z" + circle(10.5, 6, 1.5))


@symbolic("color-mode-invert-text", ["color-mode-invert-text"], group="r3-office")
def invert_text(s):
    """a page of text inverted: a solid sheet, its lines knocked out"""
    box(s, 0, 1, 16, 15)
    body(s, rr(0, 1, 16, 14, 2.4) + rr(3, 4, 10, 2, 1) + rr(3, 7, 10, 2, 1) + rr(3, 10, 6, 2, 1))


# --- hue shift: a wheel of six steps, light to dark round the circle; which way, the badge
def _hue(s, rot):
    box(s, 0, 0, 16, 16)
    for i in range(6):
        a0, a1 = i * 60, i * 60 + 60
        d = "M%sA8 8 0 0 1 %sL%sA3.6 3.6 0 0 0 %sz" % (pt(polar(8, 8, 8, a0)), pt(polar(8, 8, 8, a1)), pt(polar(8, 8, 3.6, a1)), pt(polar(8, 8, 3.6, a0)))
        ev(s, d, "text", f((1, .8, .62, .46, .33, .22)[i]) if i else None)
    badge_room(s)
    b_arrow(s, rot)


@symbolic("color-mode-hue-shift-positive", ["color-mode-hue-shift-positive"], group="r3-office")
def hue_plus(s):
    _hue(s, 90)


@symbolic("color-mode-hue-shift-negative", ["color-mode-hue-shift-negative"], group="r3-office")
def hue_minus(s):
    _hue(s, 270)


# --- KDE games: two tiles, the front one with its pip
@symbolic("games-config-tiles", ["games-config-tiles"], group="r3-office")
def tiles(s):
    box(s, 0, 0, 16, 16)
    body(s, rr(0, 0, 9, 12, 1.8))
    s.add('<path d="%s" class="ColorScheme-Background" fill="currentColor" stroke="currentColor" stroke-width="2.4"/>' % rr(6, 4, 10, 12, 1.8))
    body(s, rr(6, 4, 10, 12, 1.8) + circle(11, 10, 2))

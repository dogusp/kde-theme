"""Ion symbolic icons: text formatting and inserting (letters, justification, indents, lists, wrap, table).

One set of bars for every paragraph glyph: four rows 2 tall on y 1, 5, 9, 13, full rows 16 long, short
ones 10. The letters are drawn, not set in a font: strokes 2 like every line glyph, the bold B a body.
"""

from core import symbolic
from sym_actions_kit import b_plus, badge_room
from sym_status_kit import body, box, circle, ev, hull, line, polar, pt, rr

ROWS = (1, 5, 9, 13)


def _bars(s, spans):
    """spans: (x, length) for each row"""
    box(s, 0, 1, 16, 15)
    ev(s, "".join(rr(x, y, w, 2, 1) for (x, w), y in zip(spans, ROWS)))


@symbolic("format-justify-left", ["format-justify-left", "align-horizontal-left"], group="format")
def justify_left(s):
    _bars(s, [(0, 16), (0, 10), (0, 16), (0, 10)])


@symbolic("format-justify-center", ["format-justify-center", "align-horizontal-center"], group="format")
def justify_center(s):
    _bars(s, [(0, 16), (3, 10), (0, 16), (3, 10)])


@symbolic("format-justify-right", ["format-justify-right", "align-horizontal-right"], group="format")
def justify_right(s):
    _bars(s, [(0, 16), (6, 10), (0, 16), (6, 10)])


@symbolic("format-justify-fill", ["format-justify-fill"], group="format")
def justify_fill(s):
    _bars(s, [(0, 16), (0, 16), (0, 16), (0, 10)])


def _indent(s, more):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 2, 1) + rr(7, 5, 9, 2, 1) + rr(7, 9, 9, 2, 1) + rr(0, 13, 16, 2, 1))
    pts = [(.8, 5.4), (4.6, 8), (.8, 10.6)] if more else [(4.6, 5.4), (.8, 8), (4.6, 10.6)]
    ev(s, hull(pts, .8))


@symbolic("format-indent-more", ["format-indent-more"], group="format")
def indent_more(s):
    _indent(s, True)


@symbolic("format-indent-less", ["format-indent-less"], group="format")
def indent_less(s):
    _indent(s, False)


@symbolic("format-list-unordered", ["format-list-unordered"], group="format")
def list_unordered(s):
    box(s, 0, 0, 16, 16)
    ev(s, "".join(circle(2, y + 2, 2) + rr(6, y + 1, 10, 2, 1) for y in (0, 6, 12)))


@symbolic("format-list-ordered", ["format-list-ordered"], group="format")
def list_ordered(s):
    """two numbered rows: a 1 and a 2 in strokes 1.6, each 6 tall, the bars beside"""
    box(s, 0, 0, 16, 16)
    line(s, "M1.4 1.6 2.8.8V6.2", width=1.6)
    line(s, "M.8 10.6a1.8 1.8 0 0 1 3.4.6c0 1.2-1.8 2.4-3.4 4h3.6", width=1.6)
    ev(s, rr(7, 2, 9, 2, 1) + rr(7, 12, 9, 2, 1))


# --- the letters
def _b():
    """the bold B: a stem 3 wide, two bowls (r 3.8 and 4.2) meeting at a waist, the counters holes"""
    u = polar(9, 3.8, 3.8, 150)
    l = polar(9.8, 11.8, 4.2, 25)
    return ("M3.4 0H9A3.8 3.8 0 0 1 %sL%sA4.2 4.2 0 0 1 9.8 16H3.4A1.4 1.4 0 0 1 2 14.6V1.4A1.4 1.4 0 0 1 3.4 0z" % (pt(u), pt(l))
            + "M5 3h4a1.5 1.5 0 0 1 0 3H5zM5 9.2h4.6a1.9 1.9 0 0 1 0 3.8H5z")


B = _b()


@symbolic("format-text-bold", ["format-text-bold"], group="format")
def bold(s):
    box(s, 2, 0, 14, 16)
    body(s, B)


@symbolic("format-text-italic", ["format-text-italic"], group="format")
def italic(s):
    box(s, 2, 0, 14, 16)
    line(s, "M7 1h6M3 15h6M10 1 6 15")


@symbolic("format-text-underline", ["format-text-underline", "format-text-underline-squiggle"], group="format")
def underline(s):
    box(s, 1, 0, 15, 16)
    line(s, "M4 1v5a4 4 0 0 0 8 0V1M2 15h12")


S_PATH = "M12.2 3.4C11.4 1.9 9.9 1 8 1 5.6 1 3.8 2.4 3.8 4.4c0 4.2 8.6 2.6 8.6 7.2 0 2-1.9 3.4-4.4 3.4-2.1 0-3.7-1-4.5-2.6"


@symbolic("format-text-strikethrough", ["format-text-strikethrough"], group="format")
def strikethrough(s):
    box(s, 0, 0, 16, 16)
    line(s, S_PATH)
    line(s, "M1 8h14")


@symbolic("format-text-color", ["format-text-color"], group="format")
def text_color(s):
    box(s, 0, 0, 16, 16)
    line(s, "M3.6 10.4 7.1 1.7c.3-.9 1.5-.9 1.8 0l3.5 8.7M5 7h6")
    ev(s, rr(0, 13, 16, 3, 1.2))


@symbolic("dialog-text-and-font", ["dialog-text-and-font", "font", "font-select", "font-face",
                                   "format-text-symbol", "character-set"], group="format")
def font(s):
    box(s, 0, 0, 16, 16)
    line(s, "M1 15 4.2 2.4c.3-.8 1.3-.8 1.6 0L9 15M2.2 10.6h5.6")
    line(s, circle(12.5, 12.4, 2.6) + "M15.1 9.4V15.1", width=1.8)


def _size(s, up):
    box(s, 0, 0, 16, 16)
    line(s, "M1 15 5.5 3.6c.3-.8 1.4-.8 1.7 0L11.7 15M2.9 10.6h7")
    line(s, "M11.6 4.4 13.6 2.4l2 2" if up else "M11.6 2.4l2 2 2-2", width=1.6)


@symbolic("format-font-size-more", ["format-font-size-more"], group="format")
def size_more(s):
    _size(s, True)


@symbolic("format-font-size-less", ["format-font-size-less"], group="format")
def size_less(s):
    _size(s, False)


@symbolic("draw-text", ["draw-text", "tool-text", "insert-text"], group="format")
def text_t(s):
    box(s, 1, 0, 15, 16)
    line(s, "M2 1h12M8 1v14")


@symbolic("format-text-code", ["format-text-code", "code-block", "code-context"], group="format")
def code(s):
    box(s, 0, 1, 16, 15)
    line(s, "M4.6 3.4 1 8l3.6 4.6M11.4 3.4 15 8l-3.6 4.6M9.4 2 6.6 14")


@symbolic("text-wrap", ["text-wrap"], group="format")
def wrap(s):
    box(s, 0, 0, 16, 16)
    ev(s, rr(0, 0, 16, 2, 1) + rr(0, 14, 6, 2, 1))
    line(s, "M1 7h10.4a2.8 2.8 0 0 1 0 5.6H9M10.8 10.8 9 12.6l1.8 1.8")


@symbolic("insert-horizontal-rule", ["insert-horizontal-rule", "insert-page-break"], group="format")
def rule(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 10, 2, 1) + rr(0, 7, 16, 2, 1) + rr(0, 13, 10, 2, 1))


@symbolic("insert-table", ["insert-table", "table"], group="format")
def table(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 14, 2.4) + rr(2, 6, 5, 3, .4) + rr(9, 6, 5, 3, .4) + rr(2, 11, 5, 2, .4) + rr(9, 11, 5, 2, .4))


@symbolic("format-text-superscript", ["format-text-superscript"], group="format")
def superscript(s):
    box(s, 0, 0, 16, 16)
    line(s, "M1 6l7 9M8 6l-7 9")
    line(s, "M11.4 2.4a1.8 1.8 0 0 1 3.4.6c0 1.2-1.8 2.2-3.4 3.8h3.6", width=1.6)


@symbolic("format-text-subscript", ["format-text-subscript"], group="format")
def subscript(s):
    box(s, 0, 0, 16, 16)
    line(s, "M1 1l7 9M8 1 1 10")
    line(s, "M11.4 10.6a1.8 1.8 0 0 1 3.4.6c0 1.2-1.8 2.2-3.4 3.8h3.6", width=1.6)


@symbolic("format-text-uppercase", ["format-text-uppercase", "format-text-capitalize"], group="format")
def uppercase(s):
    box(s, 0, 1, 16, 15)
    line(s, "M1 14 4.2 3.2c.2-.7 1.1-.7 1.3 0L8.6 14M2.2 10.4h5.2")
    line(s, "M9 14 12.2 3.2c.2-.7 1.1-.7 1.3 0L16.6 14M10.2 10.4h5.2".replace("16.6", "15.4"))


@symbolic("format-text-lowercase", ["format-text-lowercase"], group="format")
def lowercase(s):
    box(s, 0, 6, 16, 14)
    line(s, circle(4, 10, 3) + "M7 7v6" + circle(12, 10, 3) + "M15 7v6")


@symbolic("format-text-blockquote", ["format-text-blockquote"], group="format")
def quote(s):
    box(s, 0, 2, 16, 14)
    body(s, "M0 8.4A3.4 3.4 0 1 1 6.8 8.4c0 2.8-1.6 4.8-4.4 5.6l-.4-1.4c1-.4 1.6-1 2-1.8A3.4 3.4 0 0 1 0 8.4z"
            "M9.2 8.4A3.4 3.4 0 1 1 16 8.4c0 2.8-1.6 4.8-4.4 5.6l-.4-1.4c1-.4 1.6-1 2-1.8A3.4 3.4 0 0 1 9.2 8.4z")

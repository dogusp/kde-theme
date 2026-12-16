"""Ion symbolic icons: editing actions (rename, move, select, clear, reset, link, comment, image, pencil).

The selection frame is one dashed square for every edit-select-*: corners and middles 4 long, gaps 2,
so every dash ends on a whole pixel. The pencil (sym_actions_kit.pencil) is the one tool that writes.
"""

import math

from core import symbolic
from sym_actions_kit import (EYE, PICTURE, _uv, picture, b_pencil, b_plus, b_x, badge_room, chain, dashed_square, pencil,
                             strike)
from sym_status_kit import arc, body, box, circle, cross, ev, ghost, hull, line, outline, polar, pt, rr


@symbolic("edit-rename", ["edit-rename"], group="edit")
def rename(s):
    box(s, 0, 0, 16, 16)
    ev(s, rr(0, 3, 16, 10, 2.4) + rr(2, 5, 12, 6, .6))
    ev(s, rr(4, 7, 4, 2, .6))
    line(s, "M11 2.6v10.8", "background", 4)
    line(s, "M11 1v14M9 1h4M9 15h4")


@symbolic("edit-move", ["edit-move"], group="edit")
def move(s):
    """copy's two sheets with the front one carrying an arrow: the same frame as edit-copy"""
    box(s, 0, 0, 16, 16)
    line(s, "M1 11V3a2 2 0 0 1 2-2h8")
    body(s, rr(4, 4, 12, 12, 2.2) + outline([(7, 10), (12.4, 10)]) + outline([(10.2, 7.6), (12.6, 10), (10.2, 12.4)]))


@symbolic("edit-select-all", ["edit-select-all", "edit-select-all-layers"], group="edit")
def select_all(s):
    box(s, 0, 0, 16, 16)
    ev(s, dashed_square(0, 0))
    body(s, rr(4, 4, 8, 8, 1.2))


@symbolic("edit-select-none", ["edit-select-none", "edit-select", "select-rectangular", "edit-none", "selection",
                               "edit-select-original", "zoom-select"], group="edit")
def select_none(s):
    box(s, 0, 0, 16, 16)
    ev(s, dashed_square(0, 0))


@symbolic("edit-select-invert", ["edit-select-invert"], group="edit")
def select_invert(s):
    box(s, 0, 0, 16, 16)
    ev(s, dashed_square(0, 0))
    ev(s, rr(4, 4, 8, 8, 1.2) + "M5.6 10.4H10.4V5.6z")


@symbolic("edit-select-text", ["edit-select-text"], group="edit")
def select_text(s):
    box(s, 0, 0, 16, 16)
    ev(s, dashed_square(0, 0))
    line(s, "M8 5v6M6.6 5h2.8M6.6 11h2.8", width=1.6)


@symbolic("edit-clear-all", ["edit-clear-all", "edit-clear-list", "list-remove-all"], group="edit")
def clear_all(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 2, 1) + rr(0, 7, 7, 2, 1) + rr(0, 13, 7, 2, 1))
    line(s, "M10.4 7.4l4.2 4.2M14.6 7.4l-4.2 4.2")


@symbolic("edit-clear-history", ["edit-clear-history"], group="edit")
def clear_history(s):
    box(s, 0, 0, 16, 16)
    line(s, circle(7, 7, 6) + "M7 3.8V7l2 1.4")
    badge_room(s)
    ev(s, circle(12.5, 12.5, 3.5) + cross(12.5, 12.5, 1.5, 1.4))


@symbolic("edit-reset", ["edit-reset", "edit-undo-history"], group="edit")
def reset(s):
    box(s, .8, 0, 15.2, 16)
    s.add('<g transform="matrix(-1 0 0 1 16 0)">')
    line(s, arc(8, 8.8, 6.2, 60, 360) + "M6.4 1 8 2.6 6.4 4.2")
    s.add('</g>')


@symbolic("view-history", ["view-history", "appointment-recurring"], group="edit")
def history(s):
    box(s, 0, 0, 16, 16)
    line(s, "M2.4 4.4A7 7 0 1 1 1 8.6M1 1.6v3.4h3.4M8 4.4V8l2.4 1.6")


@symbolic("trash-empty", ["trash-empty", "edit-delete-shred"], group="edit")
def trash_empty(s):
    box(s, 0, 0, 16, 16)
    body(s, "M6 0h4a1 1 0 0 1 1 1v1H5V1a1 1 0 0 1 1-1z" + rr(0, 2, 16, 2, 1) +
         "M1.6 5h12.8l-.9 9.2A2 2 0 0 1 11.5 16h-7a2 2 0 0 1-2-1.8z" + rr(4.5, 7, 7, 2, 1) + rr(5.5, 11, 5, 2, 1))


@symbolic("insert-link", ["insert-link", "link", "edit-link"], group="edit")
def link(s):
    box(s, 0, 0, 16, 16)
    chain(s)


@symbolic("remove-link", ["remove-link", "edit-clone-unlink"], group="edit")
def unlink(s):
    box(s, 0, 0, 16, 16)
    s.add('<g transform="rotate(-45 8 8)">')
    line(s, "M6 5H4.1a3 3 0 0 0 0 6H6M10 5h1.9a3 3 0 0 1 0 6H10")
    s.add('</g>')
    line(s, "M3.4 1.4l.8 1.8M1.4 3.4l1.8.8M12.6 14.6l-.8-1.8M14.6 12.6l-1.8-.8", width=1.4)


BUBBLE = ("M2.4 0H13.6A2.4 2.4 0 0 1 16 2.4V9.6A2.4 2.4 0 0 1 13.6 12H8.6L4.8 15.6C4.2 16.1 3.4 15.7 3.4 15V12H2.4"
          "A2.4 2.4 0 0 1 0 9.6V2.4A2.4 2.4 0 0 1 2.4 0z")


@symbolic("edit-comment", ["edit-comment", "comment"], group="edit")
def comment(s):
    box(s, 0, 0, 16, 16)
    body(s, BUBBLE + rr(3, 3, 10, 2, 1) + rr(3, 7, 6, 2, 1))


@symbolic("view-preview", ["view-preview"], group="edit")
def preview(s):
    box(s, 0, 1, 16, 15)
    ev(s, PICTURE)


@symbolic("insert-image", ["insert-image"], group="edit")
def insert_image(s):
    box(s, 0, 2, 16, 16)
    ev(s, picture(1))
    badge_room(s)
    b_plus(s)


@symbolic("edit-image", ["edit-image", "editimage"], group="edit")
def edit_image(s):
    box(s, 0, 2, 16, 16)
    ev(s, picture(1))
    badge_room(s)
    b_pencil(s)


@symbolic("draw-freehand", ["draw-freehand", "draw-brush", "tool_pen", "draw-calligraphic", "draw-watercolor",
                            "format-stroke-color"], group="edit")
def pen(s):
    box(s, 0, 0, 16, 16)
    body(s, pencil(0, 0, 16))


@symbolic("edit-line-width", ["edit-line-width", "format-border-style", "object-stroke-style"], group="edit")
def line_width(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 1.4, .7) + rr(0, 5, 16, 2, 1) + rr(0, 10, 16, 5, 1.4))


@symbolic("view-visible", ["view-visible", "visibility", "password-show-on", "object-visible", "layer-visible-on"], group="edit")
def visible(s):
    box(s, 0, 2, 16, 14)
    body(s, EYE)


@symbolic("view-hidden", ["view-hidden", "password-show-off", "object-hidden", "layer-visible-off", "view-private"], group="edit")
def hidden(s):
    box(s, 0, 0, 16, 16)
    ghost(s, EYE, .35)
    strike(s, 2, 1, 14, 15)


@symbolic("color-picker", ["color-picker", "color-picker-grey", "color-picker-white", "color-picker-black"], group="edit")
def picker(s):
    """a pipette on the diagonal: the bulb at the top right, the collar, the glass tube to the tip"""
    box(s, 0, 0, 16, 16)
    P = _uv(0, 0, 16)
    L = 16 * math.sqrt(2)
    line(s, "M%sL%s" % (pt(P(1.2, 0)), pt(P(L - 9.6, 0))))
    body(s, hull([P(L - 8.2, 3.4), P(L - 6.8, 3.4), P(L - 6.8, -3.4), P(L - 8.2, -3.4)], .7))
    body(s, hull([P(L - 5.2, 0), P(L - 2.4, 0)], 2.4))


@symbolic("edit-paste-style", ["edit-paste-style", "format-fill-color", "fill-color", "color-fill"], group="edit")
def bucket(s):
    box(s, 0, 0, 16, 16)
    s.add('<g transform="rotate(-45 7 9)">')
    body(s, rr(2, 5, 10, 9, 1.6))
    s.add('</g>')
    line(s, "M3 3 7.6 7.6")
    ev(s, "M14.4 10.6c.9 1.3 1.6 2.4 1.6 3.3a1.6 1.6 0 0 1-3.2 0c0-.9.7-2 1.6-3.3z")

"""Ion symbolic icons: mail, bookmarks and tags, development, objects and transforms, drawing tools,
tools and games, archives.

One envelope for every mail-* (16 x 12 on y 2..14, the flap a hole), one ribbon for every bookmark-*,
one box for every archive-*. Shapes that draw (rectangle, ellipse, polygon) are outlines in the stroke,
since they are what the tool leaves on the canvas.
"""

import math

from core import symbolic
from sym_actions_kit import _uv, b_arrow, b_minus, b_plus, b_x, badge_room, notch_edge, pencil, strike
from sym_status_kit import arc, body, box, circle, cross, ev, f, hull, line, outline, polar, pt, rr

# --- mail
FLAP = outline([(2.8, 5), (8, 9), (13.2, 5)], 1.8)
ENVELOPE = rr(0, 2, 16, 12, 2.2)


def envelope(badge=False):
    if not badge:
        return ENVELOPE + FLAP
    return "M2.2 2H13.8A2.2 2.2 0 0 1 16 4.2" + notch_edge(16, 14) + "H2.2A2.2 2.2 0 0 1 0 11.8V4.2A2.2 2.2 0 0 1 2.2 2z" + FLAP


def _mail(s, badge=None):
    """alone the envelope stands in the middle (y 2..14); with a badge it rises to the top (0..12) so the
    badge sits under its corner, clear of the flap"""
    if badge is None:
        box(s, 0, 2, 16, 14)
        body(s, envelope())
        return
    box(s, 0, 0, 16, 16)
    body(s, "M2.2 0H13.8A2.2 2.2 0 0 1 16 2.2" + notch_edge(16, 12) + "H2.2A2.2 2.2 0 0 1 0 9.8V2.2A2.2 2.2 0 0 1 2.2 0z"
         + outline([(2.8, 3), (8, 7), (13.2, 3)], 1.8))
    badge(s)


@symbolic("mail-message", ["mail-message", "mail-read", "mail-mark-read", "mail-unread", "mail-folder-inbox-symbolic", "mail-inbox",
                           "mail-message-new-list"], group="misc")
def mail(s):
    _mail(s)


@symbolic("mail-mark-unread", ["mail-mark-unread", "mail-mark-unread-new", "mail-unread-new", "mail-queued"], group="misc")
def mail_unread(s):
    box(s, 0, 0, 16, 14)
    body(s, envelope())
    s.add('<circle cx="12.6" cy="3.4" r="3.4" class="ColorScheme-Background" fill="currentColor"/>')
    s.add('<circle cx="12.6" cy="3.4" r="2.4" class="ColorScheme-ActiveText" fill="currentColor"/>')


@symbolic("mail-message-new", ["mail-message-new", "message-new"], group="misc")
def mail_new(s):
    _mail(s, b_plus)


@symbolic("mail-send", ["mail-send", "mail-sent"], group="misc")
def mail_send(s):
    """a paper plane: the wing a body, the fold a hole"""
    box(s, 0, 0, 16, 16)
    body(s, "M15.2.2c.5-.2 1 .3.8.8l-5 14.2c-.2.6-1 .7-1.3.1L7.2 9.6 13 3 6.4 8.8 1.1 6.3C.5 6 .6 5.2 1.2 5z")


@symbolic("mail-reply-sender", ["mail-reply-sender", "mail-replied", "mail-reply-author", "mail-reply-list"], group="misc")
def reply(s):
    box(s, 0, 2, 16, 14)
    line(s, "M6 3 1 8l5 5M1 8h9a5 5 0 0 1 5 5")


@symbolic("mail-reply-all", ["mail-reply-all", "mail-reply-custom-all"], group="misc")
def reply_all(s):
    box(s, 0, 2, 16, 14)
    line(s, "M5 3 1 8l4 4.6M9 3 4.4 8 9 12.6M4.4 8H11a4 4 0 0 1 4 4v1")


@symbolic("mail-forward", ["mail-forward", "mail-forwarded", "mail-forward-attachment", "mail-forwarded-replied"], group="misc")
def forward(s):
    box(s, 0, 2, 16, 14)
    s.add('<g transform="matrix(-1 0 0 1 16 0)">')
    line(s, "M6 3 1 8l5 5M1 8h9a5 5 0 0 1 5 5")
    s.add('</g>')


@symbolic("mail-attachment", ["mail-attachment"], group="misc")
def attachment(s):
    box(s, 0, 0, 16, 16)
    line(s, "M13.6 7.4 8 13a3.8 3.8 0 0 1-5.4-5.4l6-6a2.6 2.6 0 0 1 3.7 3.7L6.4 11.2a1.2 1.2 0 0 1-1.7-1.7L9.9 4.3")


@symbolic("mail-mark-junk", ["mail-mark-junk", "mail-deleted"], group="misc")
def mail_junk(s):
    _mail(s, b_x)


@symbolic("mail-mark-notjunk", ["mail-mark-notjunk", "mail-signed-verified"], group="misc")
def mail_notjunk(s):
    _mail(s, lambda s: line(s, "M9.8 12.8l1.9 1.9 3.6-4"))


# --- flags, bookmarks, tags, hearts
FLAG = "M3 1.4h10.6c.8 0 1.2.9.7 1.5L12 5.6l2.3 2.7c.5.6.1 1.5-.7 1.5H3z"


@symbolic("flag", ["flag", "mail-flag", "mail-mark-important", "flag-red", "flag-green", "flag-blue", "flag-black", "flag-yellow"], group="misc")
def flag(s):
    box(s, 1, 0, 15, 16)
    body(s, FLAG)
    line(s, "M2 1v14")


RIBBON = "M3.4 0h9.2A1.4 1.4 0 0 1 14 1.4v13.4c0 .9-1 1.4-1.7.8L8 12l-4.3 3.6c-.7.6-1.7.1-1.7-.8V1.4A1.4 1.4 0 0 1 3.4 0z"


@symbolic("bookmark", ["bookmarks-bookmarked", "bookmark-toolbar", "bookmarks-organize", "bookmark-edit"], group="misc")
def bookmark(s):
    box(s, 2, 0, 14, 16)
    body(s, RIBBON)


def _bookmark_badged(s, badge):
    box(s, 0, 0, 16, 16)
    s.add('<g transform="translate(-2 0)">')
    body(s, RIBBON)
    s.add('</g>')
    badge_room(s)
    badge(s)


@symbolic("bookmark-new", ["bookmark-new", "bookmark-add", "bookmark-new-list"], group="misc")
def bookmark_new(s):
    _bookmark_badged(s, b_plus)


@symbolic("bookmark-remove", ["bookmark-remove"], group="misc")
def bookmark_remove(s):
    _bookmark_badged(s, b_minus)


TAG = "M0 1.6A1.6 1.6 0 0 1 1.6 0h5.8c.4 0 .8.2 1.1.5l7 7c.6.6.6 1.6 0 2.3l-5.7 5.7c-.6.6-1.6.6-2.3 0l-7-7C.2 8.2 0 7.8 0 7.4z" + circle(4.2, 4.2, 1.6)


@symbolic("tag", ["tag", "tag-new", "mail-tagged", "label"], group="misc")
def tag(s):
    box(s, 0, 0, 16, 16)
    body(s, TAG)


HEART = ("M8 15.2c-.3 0-.6-.1-.8-.3C3 11.3 0 8.4 0 5.2 0 2.6 2 .6 4.5.6c1.4 0 2.7.7 3.5 1.8C8.8 1.3 10.1.6 11.5.6 14 .6 16 2.6 16 5.2"
         "c0 3.2-3 6.1-7.2 9.7-.2.2-.5.3-.8.3z")


@symbolic("help-donate", ["help-donate", "help-donate-eur", "help-donate-usd", "help-donate-gbp", "help-donate-try", "donate", "love", "like"], group="misc")
def donate(s):
    box(s, 0, .7, 16, 15.3)
    s.add('<g transform="translate(0 .1)">')
    body(s, HEART)
    s.add('</g>')


# --- development
@symbolic("tools-report-bug", ["tools-report-bug", "help-feedback"],
          group="misc")
def bug(s):
    box(s, 0, 0, 16, 16)
    line(s, "M1.4 6.8h2.4M1 10.6h2.8M2 14.6l2-1.6M14.6 6.8h-2.4M15 10.6h-2.8M14 14.6l-2-1.6M5.4 1.4l1.2 1.8M10.6 1.4 9.4 3.2", width=1.6)
    body(s, rr(5, 2.8, 6, 3.6, 1.8) + "M4 9a4 4 0 0 1 8 0v2.6a4 4 0 0 1-8 0zM7.3 7.6h1.4v7.4H7.3z")


@symbolic("debug-run", ["debug-run", "debug-execute-from-cursor", "debug-execute-to-cursor", "debug-run-cursor"], group="misc")
def debug_run(s):
    """the bug with the play badge"""
    box(s, 0, 0, 16, 16)
    bug(s)
    badge_room(s)
    body(s, hull([(10.4, 10), (15, 12.5), (10.4, 15)], 1))


def _step(s, kind):
    """the debugger's steps: an arrow over a dot (the line); over arcs across, into goes down to it, out comes up"""
    box(s, 0, 0, 16, 16)
    ev(s, circle(8, 13.4, 2.6))
    if kind == "over":
        line(s, "M2 8.6V7.4a6 6 0 0 1 12 0v1.2M10.8 6.4 14 9.4l3-3".replace("l3-3", "l2.8-3").replace("M10.8 6.4", "M11.2 6.6"))
    elif kind == "into":
        line(s, "M8 1v7M4.8 5 8 8.2 11.2 5")
    else:
        line(s, "M8 9V1.4M4.8 4.6 8 1.4l3.2 3.2")


@symbolic("debug-step-over", ["debug-step-over", "debug-step-instruction"], group="misc")
def step_over(s):
    _step(s, "over")


@symbolic("debug-step-into", ["debug-step-into", "debug-step-into-instruction"], group="misc")
def step_into(s):
    _step(s, "into")


@symbolic("debug-step-out", ["debug-step-out"], group="misc")
def step_out(s):
    _step(s, "out")


@symbolic("run-build", ["run-build", "run-build-file", "run-build-install", "run-build-install-root", "run-build-configure"], group="misc")
def hammer(s):
    """a hammer on the diagonal: a long head (10 x 3.6) square across the handle's end, at the top right"""
    box(s, 0, 0, 16, 16)
    P = _uv(0, 0, 16)
    r, hv, hu = 1, 5, 1.8
    uh = 15 * math.sqrt(2) - (hu - r) - (hv - r)
    line(s, "M%sL%s" % (pt(P(1.2, 0)), pt(P(uh, 0))))
    body(s, hull([P(uh - hu + r, hv - r), P(uh + hu - r, hv - r), P(uh + hu - r, -(hv - r)), P(uh - hu + r, -(hv - r))], r))


@symbolic("run-build-clean", ["run-build-clean", "run-clean", "run-build-prune"], group="misc")
def broom(s):
    box(s, 0, 0, 16, 16)
    line(s, "M15 1 9.4 6.6")
    body(s, "M6.6 6.4c.8-.8 2.2-.8 3 0s.8 2.2 0 3L9 10l-3-3z")
    body(s, "M5.4 7.6 8.4 10.6 6.8 15c-.2.6-1 .8-1.4.3L.7 10.6c-.5-.4-.3-1.2.3-1.4z")


def _code(s, letter):
    box(s, 0, 0, 16, 16)
    body(s, rr(0, 0, 16, 16, 3.2) + letter)


@symbolic("code-class", ["code-class", "code-typedef", "class"], group="misc")
def code_class(s):
    _code(s, outline([polar(8.4, 8, 3.6, a) for a in range(40, 321, 20)], 2))


@symbolic("code-function", ["code-function"], group="misc")
def code_function(s):
    _code(s, outline([(10.6, 3.8), (9.6, 3.8), (8.6, 4.8), (7.4, 12), (6.4, 13), (5.4, 13)], 2) + outline([(5.6, 7.4), (10.4, 7.4)], 2))


@symbolic("code-variable", ["code-variable"], group="misc")
def code_variable(s):
    _code(s, outline([(5, 5), (11, 11)], 2) + outline([(11, 5), (5, 11)], 2))


# --- objects and transforms
@symbolic("object-rotate-right", ["object-rotate-right", "transform-rotate", "rotation-allowed"], group="misc")
def rotate_right(s):
    box(s, 0, 0, 16, 16)
    body(s, rr(0, 7, 9, 9, 1.6))
    line(s, "M2 4.4A6 6 0 0 1 13.4 5.4M15.6 3.4 13.6 5.8l-2.6-1.4".replace("M15.6 3.4 13.6 5.8l-2.6-1.4", "M15 2.6v3.6h-3.6"))


@symbolic("object-rotate-left", ["object-rotate-left"], group="misc")
def rotate_left(s):
    box(s, 0, 0, 16, 16)
    s.add('<g transform="matrix(-1 0 0 1 16 0)">')
    body(s, rr(0, 7, 9, 9, 1.6))
    line(s, "M2 4.4A6 6 0 0 1 13.4 5.4M15 2.6v3.6h-3.6")
    s.add('</g>')


def _flip(s, rot):
    box(s, 0, 0, 16, 16) if rot else box(s, 0, 1, 16, 15)
    s.add('<g transform="rotate(%d 8 8)">' % rot)
    body(s, hull([(5.6, 2.6), (5.6, 13.4), (1, 13.4)], 1))
    line(s, "M10.4 3.6v9.8h4.2z", width=1.6)
    ev(s, rr(7.2, 1, 1.6, 2.4, .8) + rr(7.2, 6.8, 1.6, 2.4, .8) + rr(7.2, 12.6, 1.6, 2.4, .8))
    s.add('</g>')


@symbolic("object-flip-horizontal", ["object-flip-horizontal"], group="misc")
def flip_h(s):
    _flip(s, 0)


@symbolic("object-flip-vertical", ["object-flip-vertical"], group="misc")
def flip_v(s):
    box(s, 1, 0, 15, 16)
    s.add('<g transform="rotate(90 8 8)">')
    body(s, hull([(5.6, 2.6), (5.6, 13.4), (1, 13.4)], 1))
    line(s, "M10.4 3.6v9.8h4.2z", width=1.6)
    ev(s, rr(7.2, 1, 1.6, 2.4, .8) + rr(7.2, 6.8, 1.6, 2.4, .8) + rr(7.2, 12.6, 1.6, 2.4, .8))
    s.add('</g>')


@symbolic("transform-crop", ["transform-crop", "transform-crop-and-resize", "image-crop", "trim-to-selection", "trim-margins"], group="misc")
def crop(s):
    box(s, 0, 0, 16, 16)
    line(s, "M4 1v10a1 1 0 0 0 1 1h10M1 4h10a1 1 0 0 1 1 1v10")


@symbolic("transform-move", ["transform-move", "transform-browse", "transform-move-horizontal", "transform-move-vertical"], group="misc")
def transform_move(s):
    box(s, 0, 0, 16, 16)
    line(s, "M8 1v14M1 8h14M5.6 3.4 8 1l2.4 2.4M5.6 12.6 8 15l2.4-2.4M3.4 5.6 1 8l2.4 2.4M12.6 5.6 15 8l-2.4 2.4")


@symbolic("transform-scale", ["transform-scale", "image-resize-symbolic", "transform-scale-textbox-points"], group="misc")
def transform_scale(s):
    box(s, 0, 0, 16, 16)
    body(s, rr(0, 9, 7, 7, 1.4))
    line(s, "M9 7 15 1M10 1h5v5")
    line(s, "M1 6V2.4A1.4 1.4 0 0 1 2.4 1H5M15 11v2.6a1.4 1.4 0 0 1-1.4 1.4H11", width=1.6)


# --- drawing tools: what the tool leaves, as an outline
@symbolic("draw-rectangle", ["draw-rectangle", "draw-rectangle-rounded", "draw-square-inverted-corners", "shapes"], group="misc")
def draw_rect(s):
    box(s, 0, 2, 16, 14)
    line(s, rr(1, 3, 14, 10, 1.6))


@symbolic("draw-ellipse", ["draw-ellipse", "draw-circle", "draw-ellipse-whole", "draw-donut"], group="misc")
def draw_ellipse(s):
    box(s, 0, 0, 16, 16)
    line(s, circle(8, 8, 7))


@symbolic("draw-line", ["draw-line", "draw-connector"], group="misc")
def draw_line(s):
    box(s, 0, 0, 16, 16)
    line(s, "M3 13 13 3")
    ev(s, circle(2.4, 13.6, 2.4) + circle(13.6, 2.4, 2.4))


@symbolic("draw-arrow", ["draw-arrow", "draw-arrow-forward", "draw-arrow-back", "draw-arrow-up", "draw-arrow-down"], group="misc")
def draw_arrow(s):
    box(s, 0, 0, 16, 16)
    line(s, "M1 15 14.6 1.4M7.6 1.4h7v7")


@symbolic("draw-polyline", ["draw-polyline", "draw-path", "editpath", "draw-bezier-curves", "format-convert-to-path"], group="misc")
def draw_polyline(s):
    box(s, 0, 0, 16, 16)
    line(s, "M2.6 13.4 6 4l4.4 7L13.4 2.6")
    ev(s, circle(2.6, 13.4, 2.6) + circle(13.4, 2.6, 2.6))


@symbolic("draw-polygon", ["draw-polygon", "draw-cuboid"], group="misc")
def draw_polygon(s):
    box(s, 0, 0, 16, 16)
    line(s, "M" + "L".join(pt(polar(8, 8.4, 7.4, 60 * k)) for k in range(6)) + "z")


@symbolic("draw-star", ["draw-star", "draw-polygon-star"], group="misc")
def draw_star(s):
    box(s, 0, 0, 16, 16)
    pts = [polar(8, 8.7, 7.4 if i % 2 == 0 else 3.2, i * 36) for i in range(10)]
    line(s, "M" + "L".join(pt(p) for p in pts) + "z", width=1.8)


@symbolic("draw-triangle", ["draw-triangle", "draw-triangle1", "draw-triangle2", "draw-triangle3", "draw-triangle4"], group="misc")
def draw_triangle(s):
    box(s, 0, 1, 16, 15)
    line(s, "M8 2 15 14H1z")


@symbolic("draw-eraser", ["draw-eraser", "draw-eraser-delete-objects"], group="misc")
def eraser(s):
    box(s, 0, 0, 16, 16)
    s.add('<g transform="rotate(-45 8 8)">')
    body(s, rr(-.4, 4.4, 16.8, 7.2, 1.8) + "M6.4 5.6v4.8h-1.2V5.6z")
    s.add('</g>')


@symbolic("draw-highlight", ["draw-highlight"], group="misc")
def highlighter(s):
    box(s, 0, 0, 16, 16)
    s.add('<g transform="rotate(45 8 8)">')
    body(s, rr(5, -2, 6, 10, 1.4) + "M5.6 9h4.8l-1 3.2H6.6z")
    s.add('</g>')
    ev(s, rr(0, 14, 7, 2, 1))


# --- tools and games
@symbolic("tools-wizard", ["tools-wizard", "quickwizard", "games-solve", "autocorrection"], group="misc")
def wand(s):
    box(s, 0, 0, 16, 16)
    line(s, "M1 15 9.4 6.6")
    ev(s, "M12 0l.9 2.2L15 3l-2.1.8L12 6l-.9-2.2L9 3l2.1-.8z" + "M5 1l.5 1.3L6.8 3l-1.3.5L5 4.8l-.5-1.3L3.2 3l1.3-.6zM14 8.6l.5 1.3 1.3.5-1.3.6-.5 1.3-.5-1.3-1.3-.6 1.3-.5z")


@symbolic("tools-check-spelling", ["tools-check-spelling"], group="misc")
def spelling(s):
    box(s, 0, 0, 16, 16)
    line(s, "M1 10 4.1 1.6c.3-.8 1.4-.8 1.7 0L8.8 10M2.2 6.8h5.4")
    line(s, "M7.6 12.4 10 14.8l5-5.4")


@symbolic("games-hint", ["games-hint"], group="misc")
def hint(s):
    box(s, 2, 0, 14, 16)
    body(s, "M8 0a6 6 0 0 1 3.6 10.8c-.5.4-.8 1-.8 1.6H5.2c0-.6-.3-1.2-.8-1.6A6 6 0 0 1 8 0z")
    ev(s, rr(5.2, 13.4, 5.6, 1.2, .6) + rr(6, 15, 4, 1, .5))


@symbolic("games-highscores", ["games-highscores", "games-achievements"], group="misc")
def trophy(s):
    box(s, 0, 0, 16, 16)
    line(s, "M3.6 2.4H2a1 1 0 0 0-1 1V4a3.4 3.4 0 0 0 3.4 3.4M12.4 2.4H14a1 1 0 0 1 1 1V4a3.4 3.4 0 0 1-3.4 3.4", width=1.6)
    body(s, "M3.4 0h9.2v4.4a4.6 4.6 0 0 1-3.6 4.5V12H7V8.9A4.6 4.6 0 0 1 3.4 4.4z" + rr(4, 13, 8, 3, 1))


@symbolic("games-config-options", ["games-config-options", "games-config-custom", "games-difficult", "games-config-board", "games-endturn"], group="misc")
def dice(s):
    box(s, 0, 0, 16, 16)
    body(s, rr(0, 0, 16, 16, 3.2) + circle(4.4, 4.4, 1.6) + circle(8, 8, 1.6) + circle(11.6, 11.6, 1.6))


# --- archives: a crate, the lid apart
LID = rr(0, 0, 16, 4, 1.2)


def _archive_badged(s, badge):
    box(s, 0, 0, 16, 16)
    body(s, LID)
    body(s, "M1 5h14" + notch_edge(15, 16) + "H3.4A2.4 2.4 0 0 1 1 13.6z" + rr(4, 7, 4, 2, 1))
    badge(s)


@symbolic("archive-extract", ["archive-extract"], group="misc")
def archive_extract(s):
    _archive_badged(s, lambda s: b_arrow(s, 0))


@symbolic("archive-insert", ["archive-insert", "archive-insert-directory"], group="misc")
def archive_insert(s):
    _archive_badged(s, b_plus)


@symbolic("archive-remove", ["archive-remove", "package-remove"], group="misc")
def archive_remove(s):
    _archive_badged(s, b_minus)


# --- time
@symbolic("clock", ["clock", "chronometer", "appointment-new", "player-time", "preferences-system-time-symbolic"], group="misc")
def clock(s):
    box(s, 0, 0, 16, 16)
    body(s, circle(8, 8, 8) + "M7 3.6h2v4l2.6 1.8-1.1 1.6L7 8.6z")


@symbolic("object-unlocked", ["object-unlocked", "unlock", "changes-allow", "channel-insecure"], group="misc")
def unlocked(s):
    box(s, 2, 0, 14, 16)
    line(s, "M5 7.4V4a3 3 0 0 1 5.8-1.1")
    body(s, rr(2, 7, 12, 9, 2.4) + rr(7, 9.6, 2, 3.8, 1))


@symbolic("password-generate", ["password-generate", "password-copy", "dialog-password"], group="misc")
def key(s):
    box(s, 0, 0, 16, 16)
    body(s, circle(4.8, 11.2, 4.8) + circle(3.6, 12.4, 1.4))
    line(s, "M7.6 8.4 14.6 1.4M12 4l2 2M9.8 6.2l1.6 1.6")

"""Ion symbolic icons, round 3: what KDE Frameworks and the core apps ask for in every window (configure the
shortcuts and the toolbars, show the menu bar, get new stuff, busy and missing images, the sort handle, the
mouse buttons, text direction), Dolphin's and Kate's version control, users and the rating's half star.

Families reuse the round-1 and round-2 silhouettes: the keyboard of input-keyboard, the frame of the
panes, the picture, the mouse, the person, the star; a configure-* action is its thing with the gear badge.
"""

from core import symbolic
from sym_actions_kit import BR, BX, BY, PICTURE, b_arrow, b_clock, b_minus, b_plus, b_x, badge_room, notched, page, picture
from sym_r3_kit import b_gear, b_star, ext, use
from sym_status_kit import body, box, circle, ev, f, ghost, hull, line, outline, polar, pt, rr

# --- the keyboard raised to the top (0..12) to give the badge its corner; keys as input-keyboard's
KEYS_TOP = "".join(rr(x, y, 2, 2, .5) for y in (2, 5) for x in (2, 5, 9, 12)) + rr(2, 8, 5, 2, .8)


def keyboard_badged(s):
    box(s, 0, 0, 16, 16)
    body(s, notched(0, 0, 16, 12, 2.2) + KEYS_TOP)


@symbolic("configure-shortcuts", ["configure-shortcuts"], group="r3-ui")
def configure_shortcuts(s):
    keyboard_badged(s)
    b_gear(s)


# --- a window frame (the panes' 16 x 14) with its toolbar: a band under the top edge
def _frame_toolbar(s):
    ev(s, rr(0, 1, 16, 14, 2.4) + "M2 6h12v6.4a.6.6 0 0 1-.6.6H2.6a.6.6 0 0 1-.6-.6z")


@symbolic("configure-toolbars", ["configure-toolbars"], group="r3-ui")
def configure_toolbars(s):
    box(s, 0, 0, 16, 16)
    s.add('<g transform="translate(0 1)">')
    _frame_toolbar(s)
    s.add('</g>')
    badge_room(s)
    b_gear(s)


@symbolic("show-menu", ["show-menu"], group="r3-ui")
def show_menu(s):
    """the frame with its menu bar: three short items under the top edge"""
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 14, 2.4) + rr(2, 7, 12, 6, .6) + rr(2.5, 3.5, 3, 2, 1) + rr(6.5, 3.5, 3, 2, 1))


# --- get new stuff: the star with the download badge
@symbolic("get-hot-new-stuff", ["get-hot-new-stuff"], group="r3-ui")
def ghns(s):
    box(s, 0, 0, 16, 16)
    body(s, ext("starred", "STAR"))
    badge_room(s)
    b_arrow(s, 180)


# --- busy: eight dots round a ring, fading behind the lead one
@symbolic("process-working", ["process-working", "content-loading"], group="r3-ui")
def working(s):
    box(s, 0, 0, 16, 16)
    for i in range(8):
        x, y = polar(8, 8, 6.2, i * 45)
        ev(s, circle(x, y, 1.8), "text", f(1 - i * .1) if i else None)


# --- images: the picture one lower, with the badge
@symbolic("image-missing", ["image-missing"], group="r3-ui")
def image_missing(s):
    box(s, 0, 0, 16, 16)
    ev(s, picture(1))
    badge_room(s)
    b_x(s)


@symbolic("image-loading", ["image-loading"], group="r3-ui")
def image_loading(s):
    box(s, 0, 0, 16, 16)
    ghost(s, picture(1), .45)
    badge_room(s)
    b_clock(s)


# --- Dolphin's Copy Location: edit-copy's front page with the path's slash knocked out
@symbolic("edit-copy-path", ["edit-copy-path"], group="r3-ui")
def copy_path(s):
    box(s, 0, 0, 16, 16)
    line(s, "M1 11V3a2 2 0 0 1 2-2h8")
    body(s, rr(4, 4, 12, 12, 2.2) + outline([(8.4, 13), (11.6, 7)], 1.8))


# --- the sort handle (Kirigami's list items) and the drag grip
@symbolic("handle-sort", ["handle-sort"], group="r3-ui")
def handle_sort(s):
    box(s, 1, 0, 15, 16)
    ev(s, hull([(8, .9), (11.4, 3.3), (4.6, 3.3)], .8) + rr(1, 5, 14, 2, 1) + rr(1, 9, 14, 2, 1)
       + hull([(8, 15.1), (4.6, 12.7), (11.4, 12.7)], .8))


@symbolic("drag-handle", ["drag-handle"], group="r3-ui")
def drag_handle(s):
    box(s, 3, 0, 13, 16)
    ev(s, "".join(circle(x, y, 2) for x in (5, 11) for y in (2, 8, 14)))


# --- the mouse: input-mouse's body cut into its buttons and wheel; the one clicked is lit
def _mouse(s, lit):
    box(s, 3, 0, 13, 16)
    parts = {
        "left": "M3 7V5a5 5 0 0 1 3.5-4.77V7z",
        "right": "M9.5.23A5 5 0 0 1 13 5v2H9.5z",
        "middle": rr(7.25, 1.5, 1.5, 4.5, .75),
    }
    rest = "M3 8h10v3a5 5 0 0 1-10 0z"
    for k, d in parts.items():
        if k == lit:
            ev(s, d, "highlight")
        else:
            rest += d
    body(s, rest)


for _b in ("left", "middle", "right"):
    symbolic("input-mouse-click-" + _b, ["input-mouse-click-" + _b], group="r3-ui")(lambda s, b=_b: _mouse(s, b))


# --- text direction: the paragraph mark and the way the line runs
PILCROW = "M8 0v7A3.5 3.5 0 0 1 8 0zM8 0h5v2h0V9h-2V2h-1V9H8z"


def _direction(s, rtl):
    box(s, 0, 0, 16, 16)
    ev(s, PILCROW)
    line(s, "M15 13H3M5 11 3 13l2 2" if rtl else "M1 13h12M11 11l2 2-2 2")


@symbolic("format-text-direction-ltr", ["format-text-direction-ltr"], group="r3-ui")
def direction_ltr(s):
    _direction(s, False)


@symbolic("format-text-direction-rtl", ["format-text-direction-rtl"], group="r3-ui")
def direction_rtl(s):
    _direction(s, True)


# --- users: the person with a badge, the group (system-switch-user's pair) with one
@symbolic("list-add-user", ["list-add-user"], group="r3-ui")
def add_user(s):
    use(s, "user-identity")
    badge_room(s)
    b_plus(s)


@symbolic("list-remove-user", ["list-remove-user"], group="r3-ui")
def remove_user(s):
    use(s, "user-identity")
    badge_room(s)
    b_minus(s)


@symbolic("user-group-new", ["user-group-new"], group="r3-ui")
def group_new(s):
    use(s, "system-switch-user")
    badge_room(s)
    b_plus(s)


# --- the rating's half: the star lit on its left, the ghost on its right
@symbolic("semi-starred", ["semi-starred"], group="r3-ui")
def semi_starred(s):
    STAR = ext("starred", "STAR")
    ghost(s, STAR, .35)
    # the left half: the star's points left of the axis, closed down the middle
    pts = [polar(8, 8.6, 8.4 if i % 2 == 0 else 3.6, i * 36) for i in range(5, 11)]
    body(s, "M" + "L".join(pt(p) for p in pts) + "z", "highlight")


# --- version control (Dolphin's git plugin, Kate): commits are rings on a line, strokes in the one weight
def node(x, y):
    return circle(x, y, 2.5)


@symbolic("vcs-commit", ["vcs-commit"], group="r3-ui")
def vcs_commit(s):
    box(s, 0, 4, 16, 12)
    line(s, circle(8, 8, 3) + "M1 8h3M12 8h3")


@symbolic("vcs-branch", ["vcs-branch"], group="r3-ui")
def vcs_branch(s):
    box(s, 0, 0, 16, 16)
    line(s, node(3.5, 3.5) + node(3.5, 12.5) + node(12.5, 3.5) + "M3.5 6v4M12.5 6v.5a3.5 3.5 0 0 1-3.5 3.5H3.5")


@symbolic("vcs-merge", ["vcs-merge"], group="r3-ui")
def vcs_merge(s):
    box(s, 0, 0, 16, 16)
    line(s, node(3.5, 3.5) + node(3.5, 12.5) + node(12.5, 12.5) + "M3.5 6v4M3.5 6.5a6 6 0 0 0 6 6h.5")


@symbolic("vcs-diff", ["vcs-diff"], group="r3-ui")
def vcs_diff(s):
    box(s, 3, 0, 13, 16)
    line(s, "M8 1v8M4 5h8M4 15h8")


def _vcs_arrow(s, up):
    box(s, 3, 0, 13, 16)
    line(s, node(8, 12.5) + ("M8 7V1M4.5 4.5 8 1l3.5 3.5" if up else "M8 1v6M4.5 3.5 8 7l3.5-3.5"))


@symbolic("vcs-pull", ["vcs-pull"], group="r3-ui")
def vcs_pull(s):
    _vcs_arrow(s, False)


@symbolic("vcs-push", ["vcs-push"], group="r3-ui")
def vcs_push(s):
    _vcs_arrow(s, True)


@symbolic("vcs-stash", ["vcs-stash"], group="r3-ui")
def vcs_stash(s):
    box(s, 0, 0, 16, 16)
    line(s, node(8, 3.5) + "M1 8v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8")


# --- colour management: three lights overlapping, drawn as rings so each stays a light of its own
@symbolic("color-management", ["color-management", "color-profile"], group="r3-ui")
def color_management(s):
    box(s, 0, 0, 16, 16)
    for cx, cy in ((8, 4.75), (4.75, 11.25), (11.25, 11.25)):
        line(s, circle(cx, cy, 4), width=1.5)

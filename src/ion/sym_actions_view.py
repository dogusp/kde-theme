"""Ion symbolic icons: views (list modes, panes and sidebars, zoom, sort, filter, page layouts, calendar).

One grid for the list modes (rows on y 0, 6, 12, squares 4 wide), one frame for the panes and sidebars
(16 x 14 on y 1..15, ring 2, the inner panes holes), one lens for zoom (edit-find's: ring 5.6 at 6.6,
the handle to the corner) and one bar set for sorting.
"""

from core import symbolic
from sym_actions_kit import b_plus, b_x, badge_room
from sym_status_kit import body, box, circle, cross, ev, hull, line, outline, rr

# --- list modes
@symbolic("view-list-icons", ["view-list-icons", "view-list-icons-symbolic"], group="view")
def list_icons(s):
    box(s, 0, 0, 16, 16)
    body(s, rr(0, 0, 7, 7, 1.6) + rr(9, 0, 7, 7, 1.6) + rr(0, 9, 7, 7, 1.6) + rr(9, 9, 7, 7, 1.6))


@symbolic("view-list-details", ["view-list-details", "view-list-bullet"], group="view")
def list_details(s):
    box(s, 0, 0, 16, 16)
    ev(s, "".join(rr(0, y, 4, 4, 1) + rr(6, y + 1, 10, 2, 1) for y in (0, 6, 12)))


@symbolic("view-list-text", ["view-list-text", "view-list"], group="view")
def list_text(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 2, 1) + rr(0, 5, 16, 2, 1) + rr(0, 9, 16, 2, 1) + rr(0, 13, 16, 2, 1))


@symbolic("view-list-tree", ["view-list-tree", "view-process-tree"], group="view")
def list_tree(s):
    box(s, 0, 0, 16, 16)
    ev(s, rr(0, 0, 4, 4, 1) + rr(6, 1, 10, 2, 1) + rr(6, 6, 4, 4, 1) + rr(12, 7, 4, 2, 1) + rr(6, 12, 4, 4, 1) + rr(12, 13, 4, 2, 1))
    line(s, "M2 4v8a2 2 0 0 0 2 2h1M2 8h3", width=1.4)


@symbolic("view-file-columns", ["view-file-columns", "object-columns"], group="view")
def columns(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 14, 2.4) + rr(2, 3, 3, 10, .6) + rr(7, 3, 2, 10, .4) + rr(11, 3, 3, 10, .6))


# --- panes and sidebars: one frame
FRAME = rr(0, 1, 16, 14, 2.4)
FRAME_LOW = rr(0, 2, 16, 14, 2.4)     # with a badge: one lower, so the fitted frame stays on whole pixels


@symbolic("view-split-left-right", ["view-split-left-right", "view-dual", "split"], group="view")
def split_lr(s):
    box(s, 0, 1, 16, 15)
    ev(s, FRAME + rr(2, 3, 5, 10, .6) + rr(9, 3, 5, 10, .6))


@symbolic("view-split-top-bottom", ["view-split-top-bottom"], group="view")
def split_tb(s):
    box(s, 0, 1, 16, 15)
    ev(s, FRAME + rr(2, 3, 12, 4, .6) + rr(2, 9, 12, 4, .6))


@symbolic("view-right-new", ["view-right-new"], group="view")
def right_new(s):
    box(s, 0, 2, 16, 16)
    ev(s, FRAME_LOW + rr(2, 4, 5, 10, .6) + rr(9, 4, 5, 10, .6))
    badge_room(s)
    b_plus(s)


@symbolic("view-right-close", ["view-right-close", "view-close"], group="view")
def right_close(s):
    box(s, 0, 1, 16, 15)
    ev(s, FRAME + rr(2, 3, 5, 10, .6) + rr(9, 3, 5, 10, .6))
    line(s, "M10.4 6.9l2.2 2.2M12.6 6.9l-2.2 2.2", width=1.4)


@symbolic("view-left-close", ["view-left-close"], group="view")
def left_close(s):
    box(s, 0, 1, 16, 15)
    ev(s, FRAME + rr(2, 3, 5, 10, .6) + rr(9, 3, 5, 10, .6))
    line(s, "M3.4 6.9l2.2 2.2M5.6 6.9l-2.2 2.2", width=1.4)


def _sidebar(s, right=False, arrow=None):
    """the frame with its side pane solid (6 wide with the ring) and the view a hole; an arrow in the view"""
    box(s, 0, 1, 16, 15)
    ev(s, FRAME + (rr(7, 3, 7, 10, .6) if not right else rr(2, 3, 7, 10, .6)))
    if arrow:
        x = 10.5 if not right else 5.5
        pts = [(x - 1, 5.8), (x + 1.2, 8), (x - 1, 10.2)] if arrow == ">" else [(x + 1, 5.8), (x - 1.2, 8), (x + 1, 10.2)]
        line(s, "M%g %gL%g %gL%g %g" % (pts[0] + pts[1] + pts[2]), width=1.6)


@symbolic("view-sidetree", ["view-sidetree", "sidebar-show", "view-left-new"], group="view")
def sidetree(s):
    _sidebar(s)


@symbolic("sidebar-expand-left", ["sidebar-expand-left"], group="view")
def sidebar_expand_left(s):
    _sidebar(s, False, ">")


@symbolic("sidebar-collapse-left", ["sidebar-collapse-left"], group="view")
def sidebar_collapse_left(s):
    _sidebar(s, False, "<")


@symbolic("sidebar-expand-right", ["sidebar-expand-right", "sidebar-show-right"], group="view")
def sidebar_expand_right(s):
    _sidebar(s, True, "<")


@symbolic("sidebar-collapse-right", ["sidebar-collapse-right"], group="view")
def sidebar_collapse_right(s):
    _sidebar(s, True, ">")


# --- zoom: edit-find's lens with a sign inside the ring
LENS = "M6.6 1a5.6 5.6 0 1 1 0 11.2a5.6 5.6 0 1 1 0-11.2zM10.8 10.8 15 15"


def _lens(s, sign=None):
    box(s, 0, 0, 16, 16)
    line(s, LENS)
    if sign == "+":
        line(s, "M6.6 4.4v4.4M4.4 6.6h4.4", width=1.6)
    elif sign == "-":
        line(s, "M4.4 6.6h4.4", width=1.6)
    elif sign == "1":
        ev(s, rr(5, 4.6, 3.2, 4, .8))


@symbolic("zoom-in", ["zoom-in", "zoom-in-large", "zoom-in-map", "zoom-in-x", "zoom-in-y", "zoom-double-size", "zoom-next"], group="view")
def zoom_in(s):
    _lens(s, "+")


@symbolic("zoom-out", ["zoom-out", "zoom-out-large", "zoom-out-map", "zoom-out-x", "zoom-out-y", "zoom-half-size", "zoom-previous"], group="view")
def zoom_out(s):
    _lens(s, "-")


@symbolic("zoom-original", ["zoom-original", "zoom-pixels", "zoom-1-to-2", "zoom-2-to-1"], group="view")
def zoom_original(s):
    _lens(s, "1")


def _corners(s):
    """four corner brackets on the 16 box"""
    line(s, "M1 5V2.4A1.4 1.4 0 0 1 2.4 1H5M11 1h2.6A1.4 1.4 0 0 1 15 2.4V5M15 11v2.6a1.4 1.4 0 0 1-1.4 1.4H11"
            "M5 15H2.4A1.4 1.4 0 0 1 1 13.6V11")


@symbolic("zoom-fit-best", ["zoom-fit-best", "zoom-fit-page", "zoom-fit-selection", "zoom-select-fit", "zoom-fit-drawing", "zoom-all",
                            "zoom-draw", "zoom-selection"], group="view")
def zoom_fit(s):
    box(s, 0, 0, 16, 16)
    _corners(s)
    body(s, rr(4, 4, 8, 8, 1.2))


@symbolic("zoom-fit-width", ["zoom-fit-width", "zoom-select-x", "transform-scale-horizontal", "object-width"], group="view")
def zoom_fit_width(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 2, 14, 1) + rr(14, 1, 2, 14, 1))
    line(s, "M4.6 8h6.8M6.6 5.6 4.2 8l2.4 2.4M9.4 5.6 11.8 8l-2.4 2.4")


@symbolic("zoom-fit-height", ["zoom-fit-height", "zoom-select-y", "transform-scale-vertical", "object-height"], group="view")
def zoom_fit_height(s):
    box(s, 1, 0, 15, 16)
    ev(s, rr(1, 0, 14, 2, 1) + rr(1, 14, 14, 2, 1))
    line(s, "M8 4.6v6.8M5.6 6.6 8 4.2l2.4 2.4M5.6 9.4 8 11.8l2.4-2.4")


# --- sort and filter: bars shortening downward, an arrow beside
def _sort(s, down=True):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 9, 2, 1) + rr(0, 7, 6.6, 2, 1) + rr(0, 13, 4, 2, 1) if down else rr(0, 1, 4, 2, 1) + rr(0, 7, 6.6, 2, 1) + rr(0, 13, 9, 2, 1))
    line(s, "M13 2v12M10.4 11.4 13 14l2.6-2.6" if down else "M13 14V2M10.4 4.6 13 2l2.6 2.6")


@symbolic("view-sort-descending", ["view-sort-descending", "view-sort", "view-sort-descending-name", "sort-name"], group="view")
def sort_desc(s):
    _sort(s, True)


@symbolic("view-sort-ascending", ["view-sort-ascending", "view-sort-ascending-name"], group="view")
def sort_asc(s):
    _sort(s, False)


FUNNEL = "M1.4 0h13.2c.9 0 1.3 1 .7 1.7L10 7.6V14c0 .4-.2.7-.5.9l-2 1c-.7.3-1.5-.2-1.5-.9V7.6L.7 1.7C.1 1 .5 0 1.4 0z"


@symbolic("view-filter", ["view-filter", "filter"], group="view")
def view_filter(s):
    box(s, 0, 0, 16, 16)
    body(s, FUNNEL)


# --- page layouts (Okular, Gwenview)
@symbolic("view-pages-single", ["view-pages-single", "page-simple"], group="view")
def pages_single(s):
    box(s, 2, 0, 14, 16)
    ev(s, rr(2, 0, 12, 16, 2.2) + rr(4, 2, 8, 12, .6))


@symbolic("view-pages-facing", ["view-pages-facing", "view-pages-facing-first-centered", "page-2sides"], group="view")
def pages_facing(s):
    box(s, 0, 2, 16, 14)
    ev(s, rr(0, 2, 7, 12, 1.6) + rr(2, 4, 3, 8, .4) + rr(9, 2, 7, 12, 1.6) + rr(11, 4, 3, 8, .4))


@symbolic("view-pages-continuous", ["view-pages-continuous"], group="view")
def pages_continuous(s):
    box(s, 3, 0, 13, 16)
    ev(s, rr(3, 0, 10, 7, 1.4) + rr(5, 2, 6, 3, .4) + rr(3, 9, 10, 7, 1.4) + rr(5, 11, 6, 3, .4))


@symbolic("view-pages-overview", ["view-pages-overview", "view-grid"], group="view")
def pages_overview(s):
    box(s, 1, 0, 15, 16)
    ev(s, "".join(rr(x, y, 6, 7, 1.2) + rr(x + 1.6, y + 1.6, 2.8, 3.8, .3) for x in (1, 9) for y in (0, 9)))


# --- calendar: the sheet with its rings; today a dot
CAL = ("M2.4 2H3V1a1 1 0 0 1 2 0v1h6V1a1 1 0 0 1 2 0v1h.6A2.4 2.4 0 0 1 16 4.4v9.2a2.4 2.4 0 0 1-2.4 2.4H2.4A2.4 2.4 0 0 1 0 13.6"
       "V4.4A2.4 2.4 0 0 1 2.4 2z")


@symbolic("view-calendar", ["view-calendar", "view-calendar-month", "view-calendar-week", "view-calendar-day", "view-calendar-agenda",
                            "view-calendar-list"], group="view")
def calendar(s):
    box(s, 0, 0, 16, 16)
    body(s, CAL + rr(2, 6, 12, 8, .6))
    ev(s, "".join(rr(x, y, 2, 2, .5) for y in (7.5, 10.5) for x in (3.5, 7, 10.5)))


@symbolic("go-jump-today", ["go-jump-today"], group="view")
def today(s):
    box(s, 0, 0, 16, 16)
    body(s, CAL + rr(2, 6, 12, 8, .6))
    ev(s, "".join(rr(x, y, 2, 2, .5) for y in (7.5, 10.5) for x in (3.5, 7)) + rr(10.5, 7.5, 2, 2, .5))
    ev(s, rr(10.5, 10.5, 2, 2, .5), "highlight")


@symbolic("view-barcode-qr", ["view-barcode-qr", "view-barcode"], group="view")
def qr(s):
    box(s, 0, 0, 16, 16)
    fin = lambda x, y: rr(x, y, 6, 6, 1.2) + rr(x + 1.5, y + 1.5, 3, 3, .3) + rr(x + 2.25, y + 2.25, 1.5, 1.5, .2)
    ev(s, fin(0, 0) + fin(10, 0) + fin(0, 10))
    ev(s, "M10 10h2v2h-2zM14 10h2v2h-2zM12 12h2v2h-2zM10 14h2v2h-2zM14 14h2v2h-2zM7.5 0h1.5v2H7.5zM7.5 4h1.5v4H7.5zM0 7.5h2v1.5H0zM4 7.5h3v1.5H4z")


@symbolic("view-certificate", ["view-certificate", "view-certificate-server-configure"], group="view")
def certificate(s):
    box(s, 1, 0, 15, 16)
    body(s, circle(8, 6, 6) + circle(8, 6, 3))
    ev(s, "M4.4 10.8V15.2c0 .5.5.8 1 .6L8 14.6l2.6 1.2c.5.2 1-.1 1-.6V10.8A6.8 6.8 0 0 1 8 11.8a6.8 6.8 0 0 1-3.6-1z")


@symbolic("view-presentation", ["view-presentation"], group="view")
def presentation(s):
    box(s, 0, 0, 16, 16)
    ev(s, rr(0, 0, 16, 2, 1) + "M1 2h14v8.6a1.4 1.4 0 0 1-1.4 1.4H2.4A1.4 1.4 0 0 1 1 10.6z" + hull([(6.8, 4.6), (10.4, 7), (6.8, 9.4)], .6))
    line(s, "M8 12v2M5 15l3-1.4 3 1.4")

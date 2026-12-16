"""Ion symbolic icons, round 3: personal information (Kontact, KOrganizer, KAlarm, KMail, KDE Connect's
calls): tasks, the alarm clock, appointments, contacts, notes, the journal, feeds, the rest of mail-* and
call-*.

One clipboard for every task, one card for every contact, the calendar of view-calendar and the envelope
of mail-message for theirs; what happens to them is the 9..16 badge of sym_actions_kit.
"""

from core import BLACK, WHITE, symbolic
from sym_actions_kit import b_check, b_clock, b_lock, b_pencil, b_plus, b_arrow, badge_room, notched
from sym_r3_kit import b_bell, b_eye, b_flag, b_gift, b_heart, b_nope, b_question, b_star, b_sync, ext, use
from sym_status_kit import body, box, circle, dot, ev, f, ghost, line, outline, polar, pt, rr

# --- tasks: a clipboard, its clip a tab on the top edge; the check knocked out
CLIP_TOP = "M4.4 2H5V1a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v1h.6"


def clipboard(badge=False):
    if not badge:
        return CLIP_TOP + "A2.4 2.4 0 0 1 14 4.4v9.2a2.4 2.4 0 0 1-2.4 2.4H4.4A2.4 2.4 0 0 1 2 13.6V4.4A2.4 2.4 0 0 1 4.4 2z"
    return notched(2, 2, 14, 16, 2.4).replace("M4.4 2H11.6", CLIP_TOP + "H11.6", 1)


CHECK = outline([(5, 9.4), (7.2, 11.6), (11, 7)], 2)
CHECK_B = outline([(4.6, 8.4), (6.6, 10.4), (9.8, 6.4)], 2)    # the badge's room pushes it up and left


@symbolic("view-pim-tasks", ["view-pim-tasks", "view-calendar-tasks"], group="r3-pim")
def tasks(s):
    box(s, 0, 0, 16, 16)
    body(s, clipboard() + CHECK)


def _task(s, badge):
    box(s, 0, 0, 16, 16)
    body(s, clipboard(True) + CHECK_B)
    badge(s)


@symbolic("task-new", ["task-new"], group="r3-pim")
def task_new(s):
    _task(s, b_plus)


@symbolic("view-pim-tasks-pending", ["view-pim-tasks-pending"], group="r3-pim")
def tasks_pending(s):
    _task(s, b_clock)


@symbolic("task-reminder", ["task-reminder"], group="r3-pim")
def task_reminder(s):
    _task(s, b_bell)


@symbolic("task-recurring", ["task-recurring"], group="r3-pim")
def task_recurring(s):
    _task(s, b_sync)


# --- appointments: view-calendar's sheet with the badge
def _appointment(s, badge, role="text"):
    """view-calendar's sheet; of its six days only the three the badge's room leaves whole"""
    box(s, 0, 0, 16, 16)
    body(s, ext("view-calendar", "CAL") + rr(2, 6, 12, 8, .6))
    ev(s, rr(3.5, 7.5, 2, 2, .5) + rr(7, 7.5, 2, 2, .5) + rr(3.5, 10.5, 2, 2, .5))
    badge_room(s)
    badge(s, role)


@symbolic("appointment-soon", ["appointment-soon", "view-calendar-upcoming-events"], group="r3-pim")
def appointment_soon(s):
    _appointment(s, b_clock)


@symbolic("appointment-reminder", ["appointment-reminder"], group="r3-pim")
def appointment_reminder(s):
    _appointment(s, b_bell)


@symbolic("appointment-missed", ["appointment-missed"], group="r3-pim")
def appointment_missed(s):
    _appointment(s, b_clock, "negative")


# --- KOrganizer's days: the calendar with what the day is
for _key, _badge in (("view-calendar-birthday", b_gift), ("view-calendar-wedding-anniversary", b_heart),
                     ("view-calendar-special-occasion", b_star), ("view-calendar-holiday", b_flag)):
    symbolic(_key, [_key], group="r3-pim")(lambda s, b=_badge: _appointment(s, b))


# --- meetings: the person with the answer
def _meeting(s, badge, role="text"):
    use(s, "user-identity")
    badge_room(s)
    badge(s, role)


@symbolic("meeting-organizer", ["meeting-organizer"], group="r3-pim")
def meeting_organizer(s):
    _meeting(s, b_star)


@symbolic("meeting-attending", ["meeting-attending"], group="r3-pim")
def meeting_attending(s):
    _meeting(s, b_check, "positive")


@symbolic("meeting-attending-tentative", ["meeting-attending-tentative"], group="r3-pim")
def meeting_tentative(s):
    _meeting(s, b_question, "neutral")


# --- the alarm clock: clock's face with two bells over it and two feet
def _alarm(s, ghosted=False):
    box(s, 0, 0, 16, 16)
    face = circle(8, 9, 6) + "M7 5.4h2v3.2l2.2 1.6-1.1 1.6L7 9.6z"
    bells = "".join(
        "M%sA3 3 0 0 1 %sz" % (pt(polar(cx, cy, 3, a - 90)), pt(polar(cx, cy, 3, a + 90)))
        for cx, cy, a in ((2.9, 2.9, -45), (13.1, 2.9, 45)))
    feet = "M4.2 13.6 2.8 15M11.8 13.6l1.4 1.4"
    if ghosted:
        ghost(s, face + bells, .35)
        line(s, feet, opacity=.35)
        line(s, "M1.6 1.6 14.4 14.4")
    else:
        line(s, feet)
        body(s, face + bells)


@symbolic("alarm", ["alarm"], group="r3-pim")
def alarm(s):
    _alarm(s)


@symbolic("kalarm-disabled", ["kalarm-disabled"], group="r3-pim")
def alarm_off(s):
    _alarm(s, True)


# --- contacts: a card, the person knocked out on its left, two lines on its right
def card(y=2):
    return (rr(0, y, 16, 12, 2.2) + circle(5, y + 4.2, 1.8)
            + "M2 %sc0-1.9 1.3-3.2 3-3.2s3 1.3 3 3.2z" % f(y + 10)
            + rr(10, y + 3, 4, 2, 1) + rr(10, y + 7, 4, 2, 1))


@symbolic("view-pim-contacts", ["view-pim-contacts", "addressbook-details"], group="r3-pim")
def contacts(s):
    box(s, 0, 2, 16, 14)
    body(s, card())


@symbolic("contact-new", ["contact-new", "address-book-new"], group="r3-pim")
def contact_new(s):
    box(s, 0, 0, 16, 16)
    body(s, rr(0, 0, 16, 12, 2.2) + circle(5, 4.2, 1.8) + "M2 10c0-1.9 1.3-3.2 3-3.2s3 1.3 3 3.2z" + rr(10, 3, 4, 2, 1))
    badge_room(s)
    b_plus(s)


# --- notes: a square sheet, its foot's right corner turned up, two lines
@symbolic("view-pim-notes", ["view-pim-notes"], group="r3-pim")
def notes(s):
    box(s, 0, 0, 16, 16)
    body(s, "M2.2 0h11.6A2.2 2.2 0 0 1 16 2.2V10H10v6H2.2A2.2 2.2 0 0 1 0 13.8V2.2A2.2 2.2 0 0 1 2.2 0z"
         + rr(3, 3, 10, 2, 1) + rr(3, 7, 4, 2, 1) + "M11 11h5l-5 5z")


# --- the journal: a bound book, the spine parted from the cover, the label on the cover
JOURNAL = rr(1, 0, 3, 16, 1.2) + "M6.2 0h6.6A2.2 2.2 0 0 1 15 2.2v11.6a2.2 2.2 0 0 1-2.2 2.2H6.2A1.2 1.2 0 0 1 5 14.8V1.2A1.2 1.2 0 0 1 6.2 0z" + rr(7.5, 3, 5, 2, 1)


@symbolic("view-pim-journal", ["view-pim-journal", "view-calendar-journal"], group="r3-pim")
def journal(s):
    box(s, 0, 0, 16, 16)
    body(s, JOURNAL)


@symbolic("journal-new", ["journal-new"], group="r3-pim")
def journal_new(s):
    box(s, 0, 0, 16, 16)
    body(s, JOURNAL)
    badge_room(s)
    b_plus(s)


# --- feeds: the dot and its two waves
@symbolic("view-pim-news", ["view-pim-news"], group="r3-pim")
def news(s):
    box(s, 0, 0, 16, 16)
    ev(s, circle(2.5, 13.5, 2.5))
    line(s, "M1 7.5A7.5 7.5 0 0 1 8.5 15M1 1a14 14 0 0 1 14 14")


@symbolic("view-pim-mail", ["view-pim-mail"], group="r3-pim")
def pim_mail(s):
    use(s, "mail-message")


@symbolic("view-pim-calendar", ["view-pim-calendar"], group="r3-pim")
def pim_calendar(s):
    use(s, "view-calendar")


# --- mail: mail-message's envelope raised for the badge
def _mail(s, badge):
    ext("mail-message", "_mail")(s, badge)


for _key, _names, _badge in (
        ("mail-encrypted", ["mail-encrypted", "mail-encrypted-full"], b_lock),
        ("mail-signed", ["mail-signed", "mail-signed-full", "mail-signed-fully"], b_pencil),
        ("mail-signature-unknown", ["mail-signature-unknown"], b_question),
        ("mail-queue", ["mail-queue"], b_clock),
        ("mail-thread-watch", ["mail-thread-watch"], b_eye),
        ("mail-thread-ignored", ["mail-thread-ignored"], b_nope)):
    symbolic(_key, _names, group="r3-pim")(lambda s, b=_badge: _mail(s, b))


# --- calls: a handset, lifted to answer, laid down to hang up; the call's way a badge
HANDSET = ("M4.2.2 6.4 1.5c.6.3.8 1 .6 1.6L5.9 5.9c-.2.5-.1 1 .2 1.4 1 1.3 1.6 1.9 2.9 2.9.4.3.9.4 1.4.2l2.8-1.1"
           "c.6-.2 1.3 0 1.6.6l1.3 2.2c.3.5.2 1.2-.2 1.6l-1.4 1.4c-1 1-2.5 1.2-3.7.5C6.6 13.6 2.4 9.4.4 5.3-.3 4.1-.1 2.6.9 1.6L2.3.2"
           "C2.8-.1 3.6-.2 4.2.2z")


FIT = "matrix(.9828 0 0 .9828 .01 .164)"    # the drawing measures 16.28 x 16.07 from (-.01, -.06): fit it to 16 wide


def handset(s, role="text", turned=False):
    """turned: drawn inside rotate(135), so the top light runs from the drawing's bottom left corner"""
    s.add('<g transform="%s">' % FIT)
    if not turned:
        body(s, HANDSET, role)
    else:
        ev(s, HANDSET, role)
        g = s.gid()
        s.defs.append('<linearGradient id="%s" x1="0" y1="1" x2="1" y2="0">%s</linearGradient>' % (g, "".join(
            '<stop offset="%s" stop-color="%s" stop-opacity="%s"/>' % st
            for st in ((0, WHITE, .28), (.45, WHITE, 0), (.7, BLACK, 0), (1, BLACK, .14)))))
        s.add('<path d="%s" fill="url(#%s)"/>' % (HANDSET, g))
    s.add('</g>')


def _handset(s, role="text"):
    box(s, 0, 0, 16, 16)
    handset(s, role)


@symbolic("call-start", ["call-start"], group="r3-pim")
def call_start(s):
    _handset(s, "positive")


@symbolic("call-stop", ["call-stop", "call-end"], group="r3-pim")
def call_stop(s):
    """laid down: the handset turned to lie level, then scaled so it spans the box's width (turned, it
    measures 18.83 x 7.96 round (8.035, 7.38))"""
    s.add('<g transform="translate(8 8) scale(.8497) translate(-8.035 -7.38) rotate(135 8 8)">')
    handset(s, "negative", turned=True)
    s.add('</g>')


def _call(s, rot, role="text"):
    box(s, 0, 0, 16, 16)
    handset(s)
    s.add('<path d="M16 0V8.6A7.4 7.4 0 0 1 7.4 0z" class="ColorScheme-Background" fill="currentColor"/>')
    s.add('<g transform="translate(0 -8)">')
    b_arrow(s, rot, role)
    s.add('</g>')


@symbolic("call-incoming", ["call-incoming"], group="r3-pim")
def call_in(s):
    _call(s, 225)


@symbolic("call-outgoing", ["call-outgoing"], group="r3-pim")
def call_out(s):
    _call(s, 45)


@symbolic("call-missed", ["call-missed"], group="r3-pim")
def call_missed(s):
    _call(s, 225, "negative")

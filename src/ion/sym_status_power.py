"""Ion symbolic icons: power (the battery family, power profiles, the session, night light).

One case for every battery: the charge fills 10 px, one whole pixel per 10 %, in PositiveText from 30 %,
NeutralText from 10 %, and an empty battery's case turns NegativeText. Charging sets the bolt over the
charge, cut free of it.
"""

import math

from core import symbolic
from sym_status_kit import arc, body, box, circle, cross, dot, ev, f, ghost, line, polar, pt, rr

# --- the battery: case 14 x 10 on y 3..13, ring 1, the terminal detached 1 px to its right
CASE = rr(0, 3, 14, 10, 3) + rr(1, 4, 12, 8, 2)
NUB = "M15 6h.4a.6.6 0 0 1 .6.6v2.8a.6.6 0 0 1-.6.6H15z"
BOLT = "M9.9 3.8 4.2 8.6h3.4l-1.5 3.6 5.7-5H8.5z"   # as tall as the case allows with its cut (3.1..12.9)


def _case(s, role="text", opacity=.6):
    box(s, 0, 3, 16, 13)
    ev(s, CASE + NUB, role, None if role != "text" else opacity)


def _battery(s, level, charging=False):
    _case(s, "negative" if level == 0 else "text")
    if level:
        role = "positive" if level >= 30 else "neutral"
        body(s, rr(2, 5, level / 10, 6, 1.1 if level > 10 else .5), role)
    if charging:
        s.add('<path d="%s" class="ColorScheme-Background" fill="currentColor" stroke="currentColor" stroke-width="1.4" '
              'stroke-linejoin="round"/>' % BOLT)
        ev(s, BOLT)


ALIAS = {0: "empty", 10: "caution", 30: "low", 70: "good", 100: "full"}
PROFILES = ["", "-profile-balanced", "-profile-performance", "-profile-powersave"]

for _lv in range(0, 101, 10):
    for _ch in (False, True):
        _c = "-charging" if _ch else ""
        _names = ["battery-%03d%s%s" % (_lv, _c, p) for p in PROFILES]
        if _lv in ALIAS:
            _names.append("battery-%s%s" % (ALIAS[_lv], _c))
        if _lv == 100 and _ch:
            _names += ["battery-charged", "battery-full-charged"]
        symbolic("battery-%03d%s" % (_lv, _c), _names, group="power")(lambda s, lv=_lv, ch=_ch: _battery(s, lv, ch))


@symbolic("battery-missing", ["battery-missing", "battery-missing-charging", "battery"], group="power")
def battery_missing(s):
    _case(s)
    ev(s, cross(7, 8, 1.8))


# --- power profiles: a gauge, the needle left, up or right; frame 16 x 9.6 on y 3.2..12.8
def _gauge(s, angle):
    box(s, 0, 3.2, 16, 12.8)
    line(s, arc(8, 11.2, 7, -90, 90))
    line(s, "M8 11.2L%s" % pt(polar(8, 11.2, 4.6, angle)))
    ev(s, circle(8, 11.2, 1.6))


@symbolic("battery-profile-powersave", ["battery-profile-powersave", "power-profile-power-saver"], group="power")
def profile_save(s):
    _gauge(s, -55)


@symbolic("battery-profile-balanced", ["battery-profile-balanced", "power-profile-balanced"], group="power")
def profile_balanced(s):
    _gauge(s, 0)


@symbolic("battery-profile-performance", ["battery-profile-performance", "power-profile-performance"], group="power")
def profile_performance(s):
    _gauge(s, 55)


# --- the session
@symbolic("system-reboot", ["system-reboot", "view-refresh", "system-restart"], group="power")
def reboot(s):
    box(s, .8, 0, 15.2, 16)
    line(s, arc(8, 8.8, 6.2, 60, 360) + "M6.4 1 8 2.6 6.4 4.2")


@symbolic("system-reboot-update", ["system-reboot-update", "system-restart-update"], group="power")
def reboot_update(s):
    """Discover's "restart to apply updates": the restart arrow with the waiting badge of updates"""
    reboot(s)
    dot(s, 12.6, 12.6, 2.6, "neutral")


def crescent(cx, cy, r, ox, oy, r2):
    """a moon: the circle (cx, cy, r) less the circle (ox, oy, r2)"""
    d = math.hypot(ox - cx, oy - cy)
    a = (r * r - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(r * r - a * a)
    ux, uy = (ox - cx) / d, (oy - cy) / d
    mx, my = cx + a * ux, cy + a * uy
    p1, p2 = (mx + h * uy, my - h * ux), (mx - h * uy, my + h * ux)
    return "M%sA%s %s 0 1 0 %sA%s %s 0 0 1 %sz" % (pt(p1), f(r), f(r), pt(p2), f(r2), f(r2), pt(p1))


MOON = crescent(8, 8, 8, 13, 3.4, 6.4)


@symbolic("system-suspend", ["system-suspend", "system-suspend-hibernate", "system-sleep"], group="power")
def suspend(s):
    box(s, 0, 0, 16, 16)
    body(s, MOON)


@symbolic("system-hibernate", ["system-hibernate"], group="power")
def hibernate(s):
    """a snowflake: three strokes through the middle and one small V on each arm, opening outward (the
    V's in the arms' own weight at half their length read as a blot at 16 px)"""
    box(s, .9, 0, 15.1, 16)
    arms = ""
    for a in (0, 60, 120):
        p, q = polar(8, 8, 7, a), polar(8, 8, 7, a + 180)
        arms += "M%sL%s" % (pt(p), pt(q))
    line(s, arms)
    vs = ""
    for a in range(0, 360, 60):
        base = polar(8, 8, 4, a)
        vs += "M%sL%sL%s" % (pt(polar(base[0], base[1], 2.4, a - 45)), pt(base), pt(polar(base[0], base[1], 2.4, a + 45)))
    line(s, vs, width=1.4)


@symbolic("system-log-out", ["system-log-out", "system-logout", "logout"], group="power")
def log_out(s):
    box(s, 0, 0, 16, 16)
    line(s, "M7 1H3.4A2.4 2.4 0 0 0 1 3.4v9.2A2.4 2.4 0 0 0 3.4 15H7")
    line(s, "M6 8h9M11.4 4.4 15 8l-3.6 3.6")


# --- people: one person; the switch shows a second behind
HEAD = circle(8, 3.8, 3.8)
SHOULDERS = "M0 15c0-3.3 3.6-5.6 8-5.6s8 2.3 8 5.6v.2a.8.8 0 0 1-.8.8H.8a.8.8 0 0 1-.8-.8z"


def person(s, role="text", opacity=None):
    if opacity is None:
        body(s, HEAD + SHOULDERS, role)
    else:
        ghost(s, HEAD + SHOULDERS, opacity)


@symbolic("system-switch-user", ["system-switch-user", "system-users", "user-others", "user-group-properties"], group="power")
def switch_user(s):
    box(s, 0, 0, 16, 16)
    body(s, circle(11.4, 3.4, 2.8) + "M8.6 8.6c.9-.4 1.8-.6 2.8-.6 2.6 0 4.6 1.6 4.6 4v.4a.6.6 0 0 1-.6.6h-3.2z")
    s.add('<path d="%s" class="ColorScheme-Background" fill="currentColor" stroke="currentColor" stroke-width="2"/>'
          % (circle(5.6, 6.2, 3.2) + "M0 15.2c0-2.7 2.5-4.6 5.6-4.6s5.6 1.9 5.6 4.6V16H0z"))
    body(s, circle(5.6, 6.2, 3.2) + "M0 15.2c0-2.7 2.5-4.6 5.6-4.6s5.6 1.9 5.6 4.6v.2a.6.6 0 0 1-.6.6H.6a.6.6 0 0 1-.6-.6z")


# --- night light: the moon lit, or struck through
@symbolic("redshift-status-on", ["redshift-status-on", "night-light", "night-light-on", "redshift"], group="power")
def night_on(s):
    box(s, 0, 0, 16, 16)
    body(s, MOON, "highlight")


@symbolic("redshift-status-off", ["redshift-status-off", "night-light-off", "night-light-disabled"], group="power")
def night_off(s):
    box(s, 0, 0, 16, 16)
    ghost(s, MOON)


@symbolic("brightness-low", ["brightness-low", "display-brightness-low"], group="power")
def brightness_low(s):
    box(s, 0, 0, 16, 16)
    body(s, circle(8, 8, 3.6))
    ev(s, "".join(circle(*polar(8, 8, 7, a), 1) for a in range(0, 360, 45)))


# --- the user's presence: the person and a dot at the foot, right
def _presence(s, role):
    box(s, 0, 0, 16, 16)
    person(s, "text", None if role else .3)
    if role:
        dot(s, 13, 13, 2.6, role)


for _key, _role, _names in (("user-available", "positive", ["user-available", "user-online", "im-user-online", "im-user"]),
                             ("user-away", "neutral", ["user-away", "user-idle", "user-away-extended", "im-user-away"]),
                             ("user-busy", "negative", ["user-busy", "im-user-busy"]),
                             ("user-offline", None, ["user-offline", "user-invisible", "im-user-offline", "im-invisible-user"])):
    symbolic(_key, _names, group="power")(lambda s, r=_role: _presence(s, r))


@symbolic("user-identity", ["user-identity", "user-properties", "system-user-prompt", "user", "avatar-default"], group="power")
def user_identity(s):
    box(s, 0, 0, 16, 16)
    person(s)

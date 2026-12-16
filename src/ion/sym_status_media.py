"""Ion symbolic icons: media (transport, repeat, shuffle, playlists).

Play, pause and stop share one frame, so the button does not change size as it toggles. Corners are true
arcs (kit.hull), so the triangles' points are round like the strokes' ends.
"""

from core import symbolic
from sym_status_kit import body, box, circle, cross, ev, hull, line, rr

R = 1.4
# Solid glyphs weigh more than the line drawings beside them in the tray, so the three sit a step in
# from the frame (13 of 16 tall; 2026-12-16, the user found the play button big). The triangle's
# point reaches further right than its base starts, so its weight sits in the middle.
PLAY = hull([(3.2 + R, 1.5 + R), (14.4 - R, 8), (3.2 + R, 14.5 - R)], R)


def _transport(s):
    box(s, 1, 0, 15, 16)


@symbolic("media-playback-start", ["media-playback-start", "media-playback-playing", "media-play", "player-play"], group="media")
def play(s):
    _transport(s)
    body(s, PLAY)


@symbolic("media-playback-pause", ["media-playback-pause", "media-playback-paused", "player-pause"], group="media")
def pause(s):
    _transport(s)
    body(s, rr(3, 1.5, 4, 13, 1.4) + rr(9, 1.5, 4, 13, 1.4))


@symbolic("media-playback-stop", ["media-playback-stop", "media-playback-stopped", "player-stop"], group="media")
def stop(s):
    _transport(s)
    body(s, rr(2.5, 2.5, 11, 11, 2.2))


def _skip(s, forward):
    box(s, 0, 0, 16, 16)
    if forward:
        body(s, hull([(R, R), (11 - R, 8), (R, 16 - R)], R) + rr(13, 0, 3, 16, 1.5))
    else:
        body(s, hull([(16 - R, R), (5 + R, 8), (16 - R, 16 - R)], R) + rr(0, 0, 3, 16, 1.5))


@symbolic("media-skip-forward", ["media-skip-forward", "go-last", "media-next", "player-next", "go-last-view-page"], group="media")
def skip_forward(s):
    _skip(s, True)


@symbolic("media-skip-backward", ["media-skip-backward", "go-first", "media-previous", "player-previous", "go-first-view-page"], group="media")
def skip_backward(s):
    _skip(s, False)


def _seek(s, forward):
    box(s, 0, 2, 16, 14)
    r = 1.2
    if forward:
        tri = [hull([(x + r, 2 + r), (x + 8 - r, 8), (x + r, 14 - r)], r) for x in (0, 8)]
    else:
        tri = [hull([(x + 8 - r, 2 + r), (x + r, 8), (x + 8 - r, 14 - r)], r) for x in (0, 8)]
    body(s, tri[0])
    body(s, tri[1])


@symbolic("media-seek-forward", ["media-seek-forward", "player-fwd"], group="media")
def seek_forward(s):
    _seek(s, True)


@symbolic("media-seek-backward", ["media-seek-backward", "player-rew"], group="media")
def seek_backward(s):
    _seek(s, False)


@symbolic("media-record", ["media-record", "player-record"], group="media")
def record(s):
    box(s, 0, 0, 16, 16)
    body(s, circle(8, 8, 8))


@symbolic("media-eject", ["media-eject", "player-eject"], group="media")
def eject(s):
    box(s, 0, 1, 16, 15)
    body(s, hull([(8, 2.4), (14.6, 8.6), (1.4, 8.6)], 1.4) + rr(0, 12, 16, 3, 1.5))


# --- order: repeat, repeat one, shuffle
REPEAT = "M1 8V5.4A2.4 2.4 0 0 1 3.4 3H14M12 1l2 2-2 2M15 8v2.6a2.4 2.4 0 0 1-2.4 2.4H2M4 11l-2 2 2 2"


@symbolic("media-playlist-repeat", ["media-playlist-repeat", "media-repeat-all", "media-repeat-playlist-amarok", "media-repeat-album-amarok"], group="media")
def repeat(s):
    box(s, 0, 0, 16, 16)
    line(s, REPEAT)


@symbolic("media-playlist-repeat-song", ["media-playlist-repeat-song", "media-repeat-single", "media-repeat-track-amarok"], group="media")
def repeat_one(s):
    box(s, 0, 0, 16, 16)
    line(s, REPEAT)
    line(s, "M7 7l1.2-.8V10", "highlight")


@symbolic("media-repeat-none", ["media-repeat-none", "media-playlist-no-repeat"], group="media")
def repeat_none(s):
    box(s, 0, 0, 16, 16)
    line(s, REPEAT, opacity=.35)


SHUFFLE = ("M1 4h2.4c4.4 0 5.2 8 9.6 8H15M1 12h2.4c4.4 0 5.2-8 9.6-8H15"
           "M12.6 1.6 15 4l-2.4 2.4M12.6 9.6 15 12l-2.4 2.4")


@symbolic("media-playlist-shuffle", ["media-playlist-shuffle", "media-random-tracks-amarok", "media-shuffle"], group="media")
def shuffle(s):
    box(s, 0, .6, 16, 15.4)
    line(s, SHUFFLE)


@symbolic("media-playlist-normal", ["media-playlist-normal", "media-playlist-no-shuffle", "media-standard-track-progression-amarok", "media-playlist-consecutive"], group="media")
def in_order(s):
    box(s, 0, .6, 16, 15.4)
    line(s, "M1 4h14M1 12h14M12.6 1.6 15 4l-2.4 2.4M12.6 9.6 15 12l-2.4 2.4")


# --- playlists: three rows and what is done to them
@symbolic("media-playlist-append", ["media-playlist-append", "media-playlist-append-next", "media-track-add-amarok", "list-add-media"], group="media")
def playlist_append(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 2, 1) + rr(0, 7, 7, 2, 1) + rr(0, 13, 7, 2, 1))
    ev(s, cross(13, 11, 2, 2, 0))


@symbolic("media-playlist-play", ["media-playlist-play", "view-media-playlist", "media-playlist"], group="media")
def playlist_play(s):
    box(s, 0, 1, 16, 15)
    ev(s, rr(0, 1, 16, 2, 1) + rr(0, 7, 7, 2, 1) + rr(0, 13, 7, 2, 1))
    body(s, hull([(10.2, 7.2), (15, 10.6), (10.2, 14)], 1))

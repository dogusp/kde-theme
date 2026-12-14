#!/usr/bin/env python3
"""Where each strip of a window starts and ends: the alignment check (standard library only).

    measure.py SHOT.png --left X --right X --band NAME:Y0:Y1 [--band ...] [--scale 1.5]

SHOT is a screenshot (Spectacle's PNG). --left and --right are the window's inner edges, in the
screenshot's pixels: the first and last pixel of the window's own ground, inside its outline. Each
band is a strip of rows (toolbar, tabs, path bar, list, status bar). For each band the tool prints how
far in from the left edge the first drawn pixel is (icon, glyph, text, a control's fill), and how far
in from the right edge the last one is, in screen pixels and in logical pixels (divided by --scale).

The rule (docs/DESIGN.md, Alignment): every strip starts and ends on the surface's content line,
`space.gutter` in the palette, within its tolerance. Bands outside it are marked. A hover box may sit
outside the line, so measure with the pointer away from the window. A strip packed to one side (a
toolbar, a tab bar) is judged on that side only.
"""

import argparse
import json
import os
import struct
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_png(path):
    """(width, height, rows) for an 8-bit, non-interlaced RGB or RGBA PNG; rows are bytes, RGB(A)."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("measure: not a PNG: %s" % path)
    pos, idat, w = 8, [], None
    while pos < len(data):
        n, kind = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + n]
        pos += 12 + n
        if kind == b"IHDR":
            w, h, depth, ctype, _, _, interlace = struct.unpack(">IIBBBBB", body)
            if depth != 8 or ctype not in (2, 6) or interlace:
                raise SystemExit("measure: only 8-bit RGB/RGBA non-interlaced PNGs (got depth %d, type %d)" % (depth, ctype))
            bpp = 3 if ctype == 2 else 4
        elif kind == b"IDAT":
            idat.append(body)
        elif kind == b"IEND":
            break
    raw = zlib.decompress(b"".join(idat))
    stride = w * bpp
    rows, prev, i = [], bytearray(stride), 0
    for _ in range(h):
        ftype = raw[i]
        line = bytearray(raw[i + 1:i + 1 + stride])
        i += 1 + stride
        if ftype == 1:
            for x in range(bpp, stride):
                line[x] = (line[x] + line[x - bpp]) & 255
        elif ftype == 2:
            for x in range(stride):
                line[x] = (line[x] + prev[x]) & 255
        elif ftype == 3:
            for x in range(stride):
                left = line[x - bpp] if x >= bpp else 0
                line[x] = (line[x] + ((left + prev[x]) >> 1)) & 255
        elif ftype == 4:
            for x in range(stride):
                a = line[x - bpp] if x >= bpp else 0
                b = prev[x]
                c = prev[x - bpp] if x >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append(bytes(line))
        prev = line
    return w, h, bpp, rows


def ink(rows, bpp, y0, y1, left, right, threshold):
    """First and last x in [left, right] whose colour differs from the band's ground at that edge."""
    first, last = None, None
    for y in range(y0, y1):
        row = rows[y]
        px = lambda x: row[x * bpp:x * bpp + 3]
        ground_l, ground_r = px(left), px(right)
        for x in range(left, right + 1):
            if sum(abs(a - b) for a, b in zip(px(x), ground_l)) > threshold:
                first = x if first is None else min(first, x)
                break
        for x in range(right, left - 1, -1):
            if sum(abs(a - b) for a, b in zip(px(x), ground_r)) > threshold:
                last = x if last is None else max(last, x)
                break
    return first, last


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("shot")
    ap.add_argument("--left", type=int, required=True)
    ap.add_argument("--right", type=int, required=True)
    ap.add_argument("--band", action="append", required=True, help="NAME:Y0:Y1")
    ap.add_argument("--scale", type=float, default=1.5)
    ap.add_argument("--threshold", type=int, default=60, help="colour difference counted as ink (sum of RGB)")
    a = ap.parse_args(argv)
    with open(os.path.join(ROOT, "palette", "my-kde.json"), encoding="utf-8") as f:
        space = json.load(f)["space"]
    gutter, tol = space["gutter"], space["tolerance"]
    _, _, bpp, rows = read_png(a.shot)
    print("%-10s %12s %12s   (logical px; line %d +- %d)" % ("band", "left", "right", gutter, tol))
    bad = 0
    for spec in a.band:
        name, y0, y1 = spec.split(":")
        first, last = ink(rows, bpp, int(y0), int(y1), a.left, a.right, a.threshold)
        cells = []
        for v in ((first - a.left) if first is not None else None,
                  (a.right - last) if last is not None else None):
            if v is None:
                cells.append("%12s" % "-")
                continue
            lg = v / a.scale
            off = abs(lg - gutter) > tol
            bad += off
            cells.append("%5d %5.1f%s" % (v, lg, "!" if off else " "))
        print("%-10s %s %s" % (name, cells[0], cells[1]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

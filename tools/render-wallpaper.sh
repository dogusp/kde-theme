#!/usr/bin/env bash
# Render the wallpaper, "Obsidian", from the palette into src/wallpaper/obsidian.jpg.
#
# A one-time asset step, run after the palette's wallpaper block changes: Python's standard library
# cannot blur or write JPEG, so tools/build.py writes the picture as SVG (wallpaper_svg), a headless
# Chromium-based browser draws it at 3840x2160 and ImageMagick saves it as JPEG. Both are
# development tools only: install.sh never runs this, the picture is committed. The SVG's sha256
# goes into src/wallpaper/SOURCE.md; tools/check.py fails when the palette and the picture differ.
#
#   tools/render-wallpaper.sh            (CHROME=/path/to/chrome to pick the browser)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
QUALITY=92
CHROME="${CHROME:-}"
if [[ -z "$CHROME" ]]; then
    for c in google-chrome chromium-browser chromium microsoft-edge; do
        command -v "$c" >/dev/null && { CHROME="$(command -v "$c")"; break; }
    done
fi
[[ -n "$CHROME" ]] || { echo "no Chromium-based browser found (set CHROME=...)" >&2; exit 1; }
command -v magick >/dev/null || { echo "ImageMagick missing (dnf install ImageMagick)" >&2; exit 1; }

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

digest="$(cd "$ROOT" && python3 -c '
import sys; sys.path.insert(0, "tools"); import build
p = build.load_palette("dark")
open(sys.argv[1], "w", encoding="utf-8").write(build.wallpaper_svg(p))
print(build.wallpaper_digest(p))' "$work/wallpaper.svg")"

{
    printf '%s' "<!doctype html><html><head><meta charset='utf-8'><style>html,body{margin:0;overflow:hidden}svg{display:block}</style></head><body>"
    cat "$work/wallpaper.svg"
    printf '%s' "</body></html>"
} > "$work/wallpaper.html"

# its own profile, so a running browser of the user's is neither reused nor touched
"$CHROME" --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --window-size=3840,2160 --user-data-dir="$work/profile" --no-first-run \
    --screenshot="$work/wallpaper.png" "file://$work/wallpaper.html" >/dev/null 2>&1 || true
[[ -s "$work/wallpaper.png" ]] || { echo "the browser wrote no screenshot" >&2; exit 1; }
size="$(magick identify -format '%wx%h' "$work/wallpaper.png")"
[[ "$size" == "3840x2160" ]] || { echo "screenshot is $size, not 3840x2160" >&2; exit 1; }

magick "$work/wallpaper.png" -strip -sampling-factor 4:4:4 -quality "$QUALITY" "$ROOT/src/wallpaper/obsidian.jpg"
sed -i -E "s/svg-sha256: [0-9a-f]{64}/svg-sha256: $digest/" "$ROOT/src/wallpaper/SOURCE.md"
echo "src/wallpaper/obsidian.jpg  3840x2160  q=$QUALITY  svg-sha256: $digest"

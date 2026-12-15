# Wallpaper: Obsidian

A near-black ground with two faint, deeply blurred graphite glows, one in the top left and one in
the bottom right, and a fine grain. No colour, so it sits under every accent. One picture for the
desktop, the lock screen and the login screen, in the dark and the light variant alike. It replaced
"Bloom" (blue, cobalt, violet and teal fields on slate) on 2026-12-16: the user asked for something
black, clean and soft.

Drawn from the palette, not photographed: the colours, sizes, blur and grain are the `wallpaper`
block of `palette/my-kde.json`, and `wallpaper_svg()` in `tools/build.py` turns them into an SVG.
Python's standard library can neither blur nor write JPEG, so the picture is rendered once and
committed:

```
tools/render-wallpaper.sh
```

It draws the SVG at 3840x2160 with a headless Chromium-based browser (Chrome, Chromium or Edge),
saves `obsidian.jpg` (quality 92) with ImageMagick, and writes the SVG's hash below.
`tools/check.py` recomputes the hash from the palette and fails when they differ, so a palette
change cannot leave an old picture behind.

svg-sha256: d42ec59f26af75babaf0bfc62a93ccd8a04b4c87bbd7ed107220e72ee79d6c26

Licence: the same as the code (GPL-3.0-or-later); it is the project's own work.

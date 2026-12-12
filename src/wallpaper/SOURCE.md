# Wallpaper: Bloom

Large, deeply blurred fields of blue, cobalt, violet and teal on a slate ground, with a fine grain.
One picture for the desktop and the lock screen, in the dark and the light variant alike.

Drawn from the palette, not photographed: the colours, sizes, blur and grain are the `wallpaper`
block of `palette/my-kde.json`, and `wallpaper_svg()` in `tools/build.py` turns them into an SVG.
Python's standard library can neither blur nor write JPEG, so the picture is rendered once, on
Windows, and committed:

```
powershell -File tools/render-wallpaper.ps1
```

It draws the SVG at 3840x2160 with Microsoft Edge (headless), saves `bloom.jpg` (quality 92) with
GDI+, and writes the SVG's hash below. `tools/check.py` recomputes the hash from the palette and fails
when they differ, so a palette change cannot leave an old picture behind.

svg-sha256: d16f7f8a6b46491a217789d8eeeb1c5d6138b4e8bd3d5146b350e4b548166a88

Licence: the same as the code (GPL-3.0-or-later); it is the project's own work.

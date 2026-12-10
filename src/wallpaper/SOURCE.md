# Wallpaper source

| | |
| --- | --- |
| Photo | 1969 Dodge Charger R/T, front, at a car meet |
| Photographer | Ritesh Singh |
| Page | https://www.pexels.com/photo/a-vintage-dodge-charger-on-a-parking-lot-15836735/ |
| Original | `https://images.pexels.com/photos/15836735/pexels-photo-15836735.jpeg`, 3879x5818 |
| License | [Pexels License](https://www.pexels.com/license/): free to use and modify; not to be sold unaltered or redistributed on stock photo platforms |

## Files

| File | Use |
| --- | --- |
| `charger-desktop.jpg` | desktop, 3840x2160 |
| `charger-lock.jpg` | lock screen, same frame, darker |

Both are produced from the original by `tools/prepare-wallpaper.ps1` (Windows, GDI+), because
python3's standard library cannot decode JPEG:

```
powershell -File tools/prepare-wallpaper.ps1 -Source <original.jpg> -Out src/wallpaper
```

What it does: a 16:9 crop of the full width starting at y=2250 (windscreen to licence plate),
scaled to 3840x2160; a grade toward the palette (x0.82 brightness, slightly cooler, 15% less
saturation); a fade to `bg0` from the top edge to 55% of the height, which hides the fence and the
bystanders behind the car and gives the top bar a calm ground; a soft vignette. The lock screen
copy uses x0.55 brightness.

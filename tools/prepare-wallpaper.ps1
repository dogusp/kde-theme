# Prepare the photo wallpaper from its original (see src/wallpaper/SOURCE.md).
#
# A one-time asset step, run on Windows (GDI+ ships with it): python3's standard library cannot
# decode JPEG, so the prepared files are committed and tools/build.py only copies them.
#
#   powershell -File tools/prepare-wallpaper.ps1 -Source <original.jpg> -Out src/wallpaper
#
# Desktop: 16:9 crop centred on the car, 3840x2160, graded toward the palette (slightly darker,
# a little cooler). A dark fade from the top hides the fence and the bystanders behind the car and
# gives the top bar a calm ground; a soft vignette keeps the edges quiet. Lock screen: the same
# frame, darker still, so the clock and the password field read at a glance.
param(
    [Parameter(Mandatory)] [string] $Source,
    [Parameter(Mandatory)] [string] $Out,
    [int] $CropTop = 2250,          # y of the crop in the original (3879x5818); windscreen to plate
    [double] $Desktop = 0.82,       # brightness multiplier
    [double] $Lock = 0.55
)
Add-Type -AssemblyName System.Drawing

function Save-Graded([System.Drawing.Image] $src, [string] $path, [double] $k) {
    $W = 3840; $H = 2160
    $cropW = $src.Width
    $cropH = [int][math]::Round($cropW * 9 / 16)
    $bmp = New-Object System.Drawing.Bitmap $W, $H
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    # grade: scale each channel, blue kept a touch higher, slight desaturation toward the palette
    $s = 0.85; $lr = 0.2126 * (1 - $s); $lg = 0.7152 * (1 - $s); $lb = 0.0722 * (1 - $s)
    $m = New-Object System.Drawing.Imaging.ColorMatrix
    $m.Matrix00 = ($lr + $s) * $k * 0.97; $m.Matrix01 = $lr * $k;           $m.Matrix02 = $lr * $k
    $m.Matrix10 = $lg * $k;               $m.Matrix11 = ($lg + $s) * $k * 0.99; $m.Matrix12 = $lg * $k
    $m.Matrix20 = $lb * $k;               $m.Matrix21 = $lb * $k;           $m.Matrix22 = ($lb + $s) * $k * 1.04
    $m.Matrix33 = 1; $m.Matrix44 = 1
    $attr = New-Object System.Drawing.Imaging.ImageAttributes
    $attr.SetColorMatrix($m)
    $dst = New-Object System.Drawing.Rectangle 0, 0, $W, $H
    $g.DrawImage($src, $dst, 0, $CropTop, $cropW, $cropH, [System.Drawing.GraphicsUnit]::Pixel, $attr)

    # top fade, palette bg0 (#0d0f12): opaque at the top edge, gone by 55% of the height
    $bg = [System.Drawing.Color]::FromArgb(255, 13, 15, 18)
    $fadeH = [int]($H * 0.55)
    $fade = New-Object System.Drawing.Drawing2D.LinearGradientBrush (New-Object System.Drawing.Rectangle 0, 0, $W, $fadeH), $bg, ([System.Drawing.Color]::FromArgb(0, 13, 15, 18)), 90.0
    $blend = New-Object System.Drawing.Drawing2D.Blend 4
    $blend.Positions = [single[]](0.0, 0.35, 0.7, 1.0)
    $blend.Factors   = [single[]](0.0, 0.18, 0.62, 1.0)   # 0 = start colour (opaque), 1 = end (clear)
    $fade.Blend = $blend
    $g.FillRectangle($fade, 0, 0, $W, $fadeH)

    # vignette: dark edges, untouched centre
    $ellipse = New-Object System.Drawing.Drawing2D.GraphicsPath
    $ellipse.AddEllipse([int](-$W * 0.25), [int](-$H * 0.30), [int]($W * 1.5), [int]($H * 1.65))
    $vig = New-Object System.Drawing.Drawing2D.PathGradientBrush $ellipse
    $vig.CenterColor = [System.Drawing.Color]::FromArgb(0, 13, 15, 18)
    $vig.SurroundColors = [System.Drawing.Color[]]@([System.Drawing.Color]::FromArgb(150, 13, 15, 18))
    $vb = New-Object System.Drawing.Drawing2D.Blend 3
    $vb.Positions = [single[]](0.0, 0.35, 1.0)
    $vb.Factors   = [single[]](0.0, 0.0, 1.0)              # 0 = surround, 1 = centre
    $vig.Blend = $vb
    $g.FillRectangle($vig, 0, 0, $W, $H)
    $g.Dispose()
    $enc = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
    $p = New-Object System.Drawing.Imaging.EncoderParameters 1
    $p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), ([long]92)
    $bmp.Save($path, $enc, $p)
    $bmp.Dispose()
    Write-Output "$path  ${W}x${H}  crop y=$CropTop h=$cropH  k=$k"
}

$img = [System.Drawing.Image]::FromFile((Resolve-Path $Source))
if ($img.Width -lt 3840) { throw "source is narrower than 3840 px: $($img.Width)" }
New-Item -ItemType Directory -Force $Out | Out-Null
Save-Graded $img (Join-Path $Out 'charger-desktop.jpg') $Desktop
Save-Graded $img (Join-Path $Out 'charger-lock.jpg') $Lock
$img.Dispose()

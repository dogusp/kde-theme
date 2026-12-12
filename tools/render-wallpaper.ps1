# Render the wallpaper, "Bloom", from the palette into src/wallpaper/bloom.jpg.
#
# A one-time asset step, run on Windows after the palette's wallpaper block changes: Python's
# standard library cannot blur or write JPEG, so tools/build.py writes the picture as SVG
# (wallpaper_svg), Microsoft Edge draws it at 3840x2160 without a window, and GDI+ (ships with
# Windows) saves it as JPEG. The SVG's sha256 goes into src/wallpaper/SOURCE.md; tools/check.py
# fails when the palette and the committed picture no longer match.
#
#   powershell -File tools/render-wallpaper.ps1
param(
    [string] $Edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
    [int] $Quality = 92
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path $Edge)) { throw "Microsoft Edge not found at $Edge (pass -Edge <path>)" }
$work = Join-Path ([System.IO.Path]::GetTempPath()) ("my-kde-wallpaper-" + [guid]::NewGuid())
New-Item -ItemType Directory $work | Out-Null
try {
    $py = "import sys; sys.path.insert(0, 'tools'); import build; p = build.load_palette('dark'); " +
          "open(sys.argv[1], 'w', encoding='utf-8').write(build.wallpaper_svg(p)); print(build.wallpaper_digest(p))"
    Push-Location $root
    $digest = (& python -c $py (Join-Path $work 'bloom.svg')).Trim()
    Pop-Location
    $svg = Get-Content -Raw -Encoding UTF8 (Join-Path $work 'bloom.svg')
    $html = "<!doctype html><html><head><meta charset='utf-8'><style>html,body{margin:0;overflow:hidden}svg{display:block}</style></head><body>$svg</body></html>"
    Set-Content -Encoding UTF8 (Join-Path $work 'bloom.html') $html
    $png = Join-Path $work 'bloom.png'
    # Edge logs harmless errors on stderr, which Windows PowerShell would turn into a terminating error
    $ErrorActionPreference = 'Continue'
    & $Edge --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=1 `
        --window-size=3840,2160 "--user-data-dir=$(Join-Path $work 'profile')" `
        "--screenshot=$png" ("file:///" + (Join-Path $work 'bloom.html').Replace('\', '/')) 2>$null | Out-Null
    $ErrorActionPreference = 'Stop'
    for ($i = 0; $i -lt 60 -and -not (Test-Path $png); $i++) { Start-Sleep -Milliseconds 500 }
    if (-not (Test-Path $png)) { throw "Edge wrote no screenshot" }

    Add-Type -AssemblyName System.Drawing
    $img = [System.Drawing.Image]::FromFile($png)
    if ($img.Width -ne 3840 -or $img.Height -ne 2160) { throw "screenshot is $($img.Width)x$($img.Height), not 3840x2160" }
    $enc = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
    $prm = New-Object System.Drawing.Imaging.EncoderParameters 1
    $prm.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), ([long]$Quality)
    $out = Join-Path $root 'src\wallpaper\bloom.jpg'
    $img.Save($out, $enc, $prm)
    $img.Dispose()

    $src = Join-Path $root 'src\wallpaper\SOURCE.md'
    $text = (Get-Content -Raw -Encoding UTF8 $src) -replace 'svg-sha256: [0-9a-f]{64}', "svg-sha256: $digest"
    [System.IO.File]::WriteAllText($src, $text.Replace("`r`n", "`n"), (New-Object System.Text.UTF8Encoding $false))
    Write-Output "src\wallpaper\bloom.jpg  3840x2160  q=$Quality  svg-sha256: $digest"
}
finally {
    Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
}

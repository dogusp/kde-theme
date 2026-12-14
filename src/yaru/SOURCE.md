# Yaru, Ubuntu's icon theme

`yaru-theme-icon_26.04.5.1ubuntu_all.deb` is Ubuntu 26.04's own icon package, unchanged, as
published in the Ubuntu archive (`pool/main/y/yaru-theme/`, also on Launchpad).

- sha256: `d0269daa895d85a72948995497a0848ab3bd6138df59b52c21a814ccf4c7b0a6` (checked by `yaru.py`
  before it unpacks anything)
- Upstream: https://github.com/ubuntu/yaru
- Icons: Copyright 2018 Sam Hewitt, Canonical Ltd. and the Yaru authors, licensed under
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

`install.sh icons` unpacks the package's themes (Yaru, Yaru-dark and the accent themes
Yaru-<accent>, Yaru-<accent>-dark) into `~/.local/share/icons/` and makes the symbolic layer
`my-kde-symbolic` from them with `yaru.py`: Yaru's monochrome icons in KDE's text colour, also
under the plain names KDE applications ask for. Nothing is redrawn.

`glyphs.json` holds the path data of nine of those monochrome icons (window minimize, maximize,
restore, close; pin, up, down, shade, help) for the parts built before Yaru is on the machine:
the window decoration, Konsole's tab close and the JetBrains title bar. Same licence.

To move to a newer Yaru: replace the package, update `VERSION` and `SHA256` in `yaru.py` and this
file, and compare `glyphs.json` with the new `Yaru/scalable/{ui,actions}/*-symbolic.svg`.

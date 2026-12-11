# Changelog

All notable changes to this project are written down here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/). The version lives in `palette/my-kde.json`.

## [Unreleased]

### Added
- Application style: own CSS for Union (Plasma 6.8's style engine), layered on its Breeze style, for
  Qt Widgets and Qt Quick apps alike.
- Login screen for Plasma Login Manager (`./install.sh --system`), with backup and
  `--uninstall --system`.
- Cursor theme: 25 SVG cursors drawn from the palette, answering every name Breeze answers.
- Font rendering for a dark screen (greyscale anti-aliasing, slight hinting) through fontconfig.
- `tools/check.py` (static checks), `tools/preview/` (control and cursor previews) and CI.

### Changed
- The top bar floats: a gap on the left, right and top, rounded corners, a soft shadow; it docks when
  a window is maximised.
- The clock stays vertically centred; the window marks rest on the pill's lower edge.
- Document and Konsole tabs are a medium height.

## [0.1.0]

### Added
- Palette "Ion" and the generators: colour scheme, Plasma style, Aurorae decoration, icons, Konsole,
  Kate, wallpaper, look-and-feel with splash, and the top bar widgets.
- `install.sh`: one command for install and update, `--dry-run`, `--uninstall` with restored settings.

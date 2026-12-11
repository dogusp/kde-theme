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
- Font rendering for a dark screen (greyscale anti-aliasing, slight hinting) through fontconfig.
- `tools/check.py` (static checks), `tools/preview/` (control preview) and CI.
- Own launcher on the bar's grid button and on Meta: search first (apps, files, settings), pinned apps,
  recent files, all apps, user and power; line glyphs instead of colour icons. Replaces Kickoff in the
  `--layout` panel.
- "Get New…" store buttons are hidden (KDE kiosk `ghns=false`); uninstall restores them.

### Changed
- The top bar floats: a gap on the left, right and top, rounded corners, a soft shadow; it docks when
  a window is maximised.
- The clock stays vertically centred; the window marks rest on the pill's lower edge.
- Document and Konsole tabs are a medium height.
- One 24-hour clock: the time format (`LC_TIME` only) is set to `en_GB.UTF-8`, so the lock and login
  screens show 24-hour time like the bar.
- Alt+Space opens KRunner in the middle of the screen, as the command palette.
- The mouse pointer stays Breeze's: the theme's own cursors were dropped, and an install that had
  them is switched back.

### Fixed
- Choosing the global theme in System Settings no longer switches windows and apps back to Breeze: its
  defaults now name the Aurorae decoration and Union.

## [0.1.0]

### Added
- Palette "Ion" and the generators: colour scheme, Plasma style, Aurorae decoration, icons, Konsole,
  Kate, wallpaper, look-and-feel with splash, and the top bar widgets.
- `install.sh`: one command for install and update, `--dry-run`, `--uninstall` with restored settings.

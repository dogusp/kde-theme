# my-kde

A KDE Plasma 6 theme written end to end in this repo: colours, Plasma style, window decoration
settings, icons, terminal, editor, wallpaper, fonts and the top bar widgets all come from one palette
(`palette/my-kde.json`). No store downloads, no Kvantum, no third-party widgets.

Target: Fedora 45 KDE Plasma Edition (Plasma 6.8, Wayland). Dark only.

## Install and update

```bash
git clone https://github.com/dogusp/kde-theme.git
cd kde-theme
./install.sh              # first install and every update are the same command
./install.sh --layout     # once: replace your panels with the my-kde top bar (old layout is backed up)
```

| Command | What it does |
| --- | --- |
| `./install.sh` | build, install changed files, apply |
| `./install.sh colors konsole` | only the named components (`--list` shows them) |
| `./install.sh --dry-run` | print what would be written and run, change nothing |
| `./install.sh --no-apply` | install files only, keep the active theme |
| `./install.sh --layout` | also apply the top bar layout |
| `./install.sh --uninstall` | remove everything installed, restore previous settings and panels |

Everything goes to `~/.local/share` and `~/.config`; no root needed. State lives in
`~/.local/state/my-kde/`:

- `manifest`: every file and folder the install wrote
- `backup`: every setting it changed, with the value it had before
- a one-time snapshot taken by the first install, before anything is touched: your panels, your
  wallpaper and `~/.config/kdedefaults` (where Plasma keeps the defaults of the active global theme)

`--uninstall` removes the manifest, puts every setting back, re-applies your previous colour scheme
and icon theme (so already-copied colours and GTK settings follow), restores the snapshot and restarts
the shell. Checked on Fedora 45: after install + uninstall the desktop is identical to before.

Requirements: what Fedora KDE ships (`python3`, `kwriteconfig6`, `kpackagetool6`, `plasma-apply-*`,
`fc-cache`, `qdbus-qt6`).

## The top bar

One bar at the top, full width:

- **left**: launcher, desktop dots (current desktop is the long blue pill; scroll to switch), the app you are in
- **middle**: the clock drawer. Date and time, with one small mark per open app underneath.
  - rest the pointer on it (or press `Meta+Space`): a shelf of your open apps and launchers drops down;
    arrows and Enter work too
  - click it: the shelf plus a month calendar; click again to close
- **right**: system tray

## Components

| Component | Source | Installs to |
| --- | --- | --- |
| fonts (Inter, Geist Mono, OFL) | `src/fonts/` | `~/.local/share/fonts/my-kde/` |
| colors | generated | `~/.local/share/color-schemes/my-kde.colors` |
| plasma (panel, popups, tooltips) | generated | `~/.local/share/plasma/desktoptheme/my-kde/` |
| decoration (Aurorae: outline, shadow, line buttons) | generated | `~/.local/share/aurorae/themes/my-kde/` |
| icons (duotone, inherits Breeze) | `src/icons/` | `~/.local/share/icons/my-kde/` |
| konsole | generated | `~/.local/share/konsole/` |
| kate | generated | `~/.local/share/org.kde.syntax-highlighting/themes/` |
| wallpaper (desktop and lock screen) | `src/wallpaper/` | `~/.local/share/wallpapers/my-kde/` |
| plasmoids | `src/plasmoids/` | `~/.local/share/plasma/plasmoids/` |
| lookandfeel (defaults, top bar layout, splash) | `src/look-and-feel/` | `~/.local/share/plasma/look-and-feel/org.mykde.desktop/` |

The Plasma style also carries the tray icons (`icons/*.svg`): panel applets look there before the icon
theme, so they are generated from the same duotone sources.

Not written yet: lock screen QML (the lock screen uses the darker Charger image), login screen
(`--system`; Fedora 45 ships Plasma Login Manager, not SDDM), cursors.

## Wallpaper

A black 1969 Dodge Charger R/T, photo by Ritesh Singh on Pexels
([source](https://www.pexels.com/photo/a-vintage-dodge-charger-on-a-parking-lot-15836735/), Pexels
License: free to use and modify). `tools/prepare-wallpaper.ps1` cropped it to 16:9, darkened it and
faded the top into the panel colour; the two results (desktop, darker lock screen) are committed in
`src/wallpaper/`, with the details in `src/wallpaper/SOURCE.md`. Python's standard library cannot
decode JPEG, so the build only copies them.

## If something goes wrong

- Panels broken: `./install.sh --uninstall` puts the old panels back (only if `--layout` replaced
  them). By hand:
  `cp ~/.local/state/my-kde/plasma-org.kde.plasma.desktop-appletsrc.orig ~/.config/plasma-org.kde.plasma.desktop-appletsrc`
  then `systemctl --user restart plasma-plasmashell`.
- Widget errors: `journalctl --user -u plasma-plasmashell -b | grep -i mykde`.
- Locked out of a session (once a lock screen ships): switch to a TTY with `Ctrl+Alt+F3`, log in,
  run `loginctl unlock-session <id>` (`loginctl list-sessions` shows the id).

## License

Code: GPL-3.0-or-later. Fonts: SIL Open Font License 1.1 (see `src/fonts/*-OFL.txt`).

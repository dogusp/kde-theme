# my-kde

[![CI](https://github.com/dogusp/kde-theme/actions/workflows/ci.yml/badge.svg)](https://github.com/dogusp/kde-theme/actions/workflows/ci.yml)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)

A KDE Plasma 6 theme written end to end in this repo: colours, Plasma style, window decoration,
application style, icons, terminal, editor, wallpaper, fonts and the top bar widgets all come from one palette
(`palette/my-kde.json`). No store downloads, no Kvantum, no third-party widgets.

Target: Fedora 45 KDE Plasma Edition (Plasma 6.8, Wayland). Dark, with a light variant (`--light`).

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
| `./install.sh --light` / `--dark` | switch variant; remembered, so a plain `./install.sh` keeps it. Both are installed, so System Settings › Global Theme can switch too, but Konsole and Kate follow only this switch |
| `./install.sh --layout` | also apply the top bar layout |
| `./install.sh --system` | also theme the login screen (asks for `sudo`; see below) |
| `./install.sh --uninstall` | remove everything installed, restore previous settings and panels |
| `./install.sh --uninstall --system` | the same, and put the login screen back |

Everything goes to `~/.local/share` and `~/.config`; only `--system` needs root. State lives in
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

One bar at the top, floating: a small gap on the left, right and top, rounded corners and a soft shadow.
When a window is maximised the bar docks flush to the edge.

- **left**: launcher, desktop dots (current desktop is the long blue pill; scroll to switch), the app you are in
- **middle**: the clock drawer. Date and time, always centred in their pill; one small mark per open app
  rests on the pill's lower edge.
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
| decoration (Aurorae: rounded outline, shadow, line buttons) | generated | `~/.local/share/aurorae/themes/my-kde/` |
| appstyle (application style, CSS for Union) | `src/union/` | `~/.local/share/union/styles/my-kde/` |
| icons (duotone, inherits Breeze) | `src/icons/` | `~/.local/share/icons/my-kde/` |
| konsole | generated | `~/.local/share/konsole/` |
| kate | generated | `~/.local/share/org.kde.syntax-highlighting/themes/` |
| wallpaper (desktop and lock screen) | `src/wallpaper/` | `~/.local/share/wallpapers/my-kde/` |
| plasmoids (top bar widgets, launcher) | `src/plasmoids/` | `~/.local/share/plasma/plasmoids/` |
| switcher (Alt+Tab: window previews in a row) | `src/switcher/` | `~/.local/share/kwin/tabbox/my-kde/` |
| dolphin (a developer's commander, settings only) | `src/dolphin/` | `~/.config/dolphinrc`, Dolphin's view, toolbar/shortcut, places and window state files |
| lookandfeel (defaults, top bar layout, splash) | `src/look-and-feel/` | `~/.local/share/plasma/look-and-feel/org.mykde.desktop/` |

The Plasma style also carries the tray icons (`icons/*.svg`): panel applets look there before the icon
theme, so they are generated from the same duotone sources.

The application style is CSS for Union, the style engine Plasma 6.8 ships (package `plasma-union`).
It imports the Breeze (Union) style that comes with Plasma and restyles what carries the look:
buttons, fields, lists, tabs, scrollbars, menus, tooltips. It is data, not a compiled plugin, so a
Fedora or Plasma upgrade does not break it. It covers Qt Widgets apps (Dolphin, Konsole, Kate) and
Qt Quick apps (System Settings, Discover) alike. If Union is missing, or its CSS format version moves
past the one this style declares, the install warns and keeps the classic Breeze style instead.

The window decoration has a 4 px side and bottom frame in the window colour. Applications draw a
square client area; inset by that much, its corners fall inside the 10 px rounded outline, so all
four corners read round without a compiled decoration.

The lock screen is Plasma's own, dressed by the theme: the darker Charger image, our fonts and
colours.

Dolphin is set up as a commander for a developer: it opens with two panes, lists every folder as
details (name, size, modified, permissions) in Geist Mono with compact rows, folders first and dot files
shown, and marks git state on each file. The path is always typed text, and the view choices (icons, compact, details, zoom, sort, hidden
files) open from the ☰ menu with one click: Dolphin's own view button, a split button with an arrow,
is taken off the toolbar so the ☰ menu picks them up. Up (↑) sits after back and forward, in the space left of the path; the button at the start of the path opens the places (home first). There is no side panel: the
two panes take the whole window, and the places list (Remote and Recent hidden) opens on `F9` when you
want it. Dolphin saves its window layout when it quits, so close it before the first install for the
panel to start closed; the installer says so when Dolphin is running. `F4` opens a terminal at the bottom that
follows the folder; it starts closed, as in an IDE, and Dolphin remembers the last state. Keys, Midnight
Commander style:

| Key | Does |
| --- | --- |
| `F2` | rename |
| `F3` | split / unsplit |
| `F4` | terminal panel, open / close |
| `F5` / `F6` | copy / move the selection to the other pane |
| `F7` | new folder (the folder tree panel moves to `Shift+F7`) |
| `F8` | move to trash (`Del` too) |
| `F9` | places panel, open / close |
| `Tab` | the other pane |
| `Ctrl+L` | type a path |
| `Ctrl+R` | reload |

Git state needs KDE's `dolphin-plugins`, which Fedora's KDE edition installs. Restart Dolphin after an
install to see the changes; `--uninstall` puts back each setting and shortcut it changed.

The mouse pointer stays Breeze's own: a pointer is read by habit, all day, and the familiar one
works best. An install of an earlier version that shipped its own cursors is put back to it.

## Login screen

Fedora 45 logs in with Plasma Login Manager. Its greeter is a small Plasma session of its own user
(`plasmalogin`), so it cannot see anything in your home folder. `./install.sh --system` (run after
the normal install, asks for `sudo` once):

- copies the installed Plasma style, colour scheme, fonts, icons and application style to
  `/usr/local/share`;
- writes the same settings System Settings' *Login Screen → Apply Plasma Settings* would into the
  greeter's own `kdeglobals` and `plasmarc` (`/var/lib/plasmalogin/.config/`);
- sets the darker Charger image as the login wallpaper (`/etc/plasmalogin.conf`, `[Greeter]`).

What it changes is backed up once in `/var/lib/my-kde`; `./install.sh --uninstall --system` puts the
login screen back exactly as it was. The login screen keeps its own copy, so after updating the
theme run `--system` again (the normal install reminds you).

## Wallpaper

A black 1969 Dodge Charger R/T, photo by Ritesh Singh on Pexels
([source](https://www.pexels.com/photo/a-vintage-dodge-charger-on-a-parking-lot-15836735/), Pexels
License: free to use and modify). `tools/prepare-wallpaper.ps1` cropped it to 16:9, darkened it and
faded the top into the panel colour; the two results (desktop, darker lock screen) are committed in
`src/wallpaper/`, with the details in `src/wallpaper/SOURCE.md`. Python's standard library cannot
decode JPEG, so the build only copies them.

## Development

```
palette/my-kde.json   design tokens: colours, fonts, radii, opacity (the only place a colour is written)
src/<component>/      hand-written sources and templates, with {{tokens}} from the palette
tools/build.py        palette + src -> build/ (standard library only, deterministic)
tools/check.py        static checks: palette, no hand-written colours, deterministic build, every output parses
tools/preview/        a window that shows every control at once
install.sh            build/ -> your session: install, update, uninstall, login screen
```

Checks that run anywhere (CI runs the same on every push):

```bash
bash -n install.sh
shellcheck --severity=warning install.sh
python3 tools/check.py
```

How it looks can only be judged in Plasma. After `./install.sh appstyle`, open the control preview with
Union as its style; Union reads its CSS when an application starts, so reopen the window after every
install. The `qml` runner comes with `qt6-qtdeclarative-devel` on Fedora.

```bash
QT_QUICK_CONTROLS_STYLE=org.kde.union /usr/lib64/qt6/bin/qml tools/preview/controls.qml
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the ground rules and [CHANGELOG.md](CHANGELOG.md) for what
changed.

## If something goes wrong

- Panels broken: `./install.sh --uninstall` puts the old panels back (only if `--layout` replaced
  them). By hand:
  `cp ~/.local/state/my-kde/plasma-org.kde.plasma.desktop-appletsrc.orig ~/.config/plasma-org.kde.plasma.desktop-appletsrc`
  then `systemctl --user restart plasma-plasmashell`.
- Widget errors: `journalctl --user -u plasma-plasmashell -b | grep -i mykde`.
- Locked out of a session: switch to a TTY with `Ctrl+Alt+F3`, log in,
  run `loginctl unlock-session <id>` (`loginctl list-sessions` shows the id).

## License

Code: GPL-3.0-or-later (see [LICENSE](LICENSE)). Fonts: Inter and Geist Mono, SIL Open Font License 1.1
(see `src/fonts/*-OFL.txt`). Wallpaper photo: Pexels License (see `src/wallpaper/SOURCE.md`).

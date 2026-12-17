# my-kde

[![CI](https://github.com/dogusp/my-kde/actions/workflows/ci.yml/badge.svg)](https://github.com/dogusp/my-kde/actions/workflows/ci.yml)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg)](LICENSE)

A developer-friendly KDE Plasma 6 theme, written end to end in this repo for long days at the screen:
colours, Plasma style, window decoration, application style, icons, terminal, editors and IDEs (Kate,
VS Code, JetBrains IDEs), wallpaper, fonts and the top bar widgets all come from one palette
(`palette/my-kde.json`). The icons are the theme's own set, Ion, drawn in code from the same
palette: one frame for every app, one grid for every symbol, folders and file types to match, with
Ubuntu's Yaru beneath for names Ion has not drawn yet. The fonts are Ubuntu Sans from Ubuntu 26.04,
kept in the repository as Ubuntu ships them. No store downloads, no Kvantum, no
third-party widgets.

Made for development work: syntax colours shared by Kate, VS Code and JetBrains IDEs, Dolphin set up
as a two-pane commander with Midnight Commander keys, Konsole in the same colours, Ubuntu Sans Mono for code.
Tested with PyCharm 2026.3, RustRover 2026.3 and VS Code 1.150 on Fedora 45; the apps checked are listed under [Tested apps](#tested-apps).

Target: Fedora 45 KDE Plasma Edition (Plasma 6.8, Wayland). Every one of Ubuntu's ten accent colours
(orange, Ubuntu's default, blue, magenta, olive, prussiangreen, purple, red, sage, wartybrown,
yellow) comes as a theme of its own, dark and light: twenty in System Settings › Global Theme, all
installed, each with a Dock edition beside it (forty in all) that also puts the dock down the left edge. The first install applies dark blue (the closest to the theme's first accent); pick another there, or with `--accent=` and
`--light`.

| Dark | Light |
| --- | --- |
| ![my-kde, dark](docs/screenshots/dark.jpg) | ![my-kde, light](docs/screenshots/light.jpg) |
| ![my-kde, dark, with the dock](docs/screenshots/dark-dock.jpg) | ![my-kde, light, with the dock](docs/screenshots/light-dock.jpg) |

## Icons: Ion

The theme draws its own icons, Ion, in code from the same palette (`src/ion/`, built by
`tools/ion.py`). Every app sits in one frame, one flat tone under glass, and only its inside changes; symbols are drawn on one
16 px grid in the text colour, with the accent where a state needs it; folders, drives and file
types share one folder and one page. Each variant has its own set. Names Ion has not drawn yet
fall to Ubuntu's Yaru underneath. The pictures below show every icon at one size;
`python3 tools/ion.py preview` draws them again.

**Apps**

| Dark | Light |
| --- | --- |
| ![Ion app icons, dark](docs/ion/apps-dark.png) | ![Ion app icons, light](docs/ion/apps-light.png) |

**System Settings and categories**

| Dark | Light |
| --- | --- |
| ![Ion settings icons, dark](docs/ion/settings-dark.png) | ![Ion settings icons, light](docs/ion/settings-light.png) |

**Folders, drives and file types**

| Dark | Light |
| --- | --- |
| ![Ion folders and file types, dark](docs/ion/files-dark.png) | ![Ion folders and file types, light](docs/ion/files-light.png) |

**Symbols** (the tray, toolbars and menus)

| Dark | Light |
| --- | --- |
| ![Ion symbols, dark](docs/ion/symbols-dark.png) | ![Ion symbols, light](docs/ion/symbols-light.png) |

## Tested apps

Checked on the Fedora 45 machine the theme is developed on. A brand app shows its maker's real
logo inside Ion's one frame; the apps that take a colour theme get ours too.

| Dark | Light |
| --- | --- |
| ![Tested apps, dark](docs/ion/tested-dark.png) | ![Tested apps, light](docs/ion/tested-light.png) |

| App | What the theme does |
| --- | --- |
| VS Code | its own icon, path for path; a colour theme extension in both variants, the title bar drawn by our decoration |
| PyCharm, RustRover | their own icons, path for path; a theme plugin over JetBrains' Islands, editor scheme in Kate's token colours, our window buttons |
| GitHub Desktop | Ion icon (GitHub's mark) |
| Slack | Ion icon in the dock and launcher; its tray icon is a picture no theme reaches, so the tray keeps it in the hidden section |
| Teams for Linux | Ion icon; a theme in our colours and a one-colour tray icon (Flatpak too) |
| WhatsApp Web, YouTube, Gather | Ion icons for the Chrome web apps, which name their icon by file path (`install.sh icons` points them at Ion) |
| KeePassXC | Ion icon; our colours on Breeze's style (Fedora's package; the Flatpak ignores part of the colour scheme) |
| Remote Desktop Manager | Ion icon |
| Freelens | its own lens mark; a theme in our colours; its tray icon is a picture no theme reaches, so the tray keeps it in the hidden section |
| Virtual Machine Manager | Ion icon |
| Chrome, Firefox | Ion icons |
| Cloudflare One Client | Ion icon |
| Grafana | its own mark, also for Grafana opened as an app from Chrome when its menu entry names the icon `grafana` (by name or by a file called `grafana.svg`) |

## Install and update

```bash
git clone https://github.com/dogusp/my-kde.git
cd my-kde
./install.sh              # first install and every update are the same command
./install.sh --layout     # once: replace your panels with the my-kde top bar (old layout is backed up)
./install.sh --dock       # optional: a dock down the left edge (apps, Downloads, trash); --no-dock removes it
```

| Command | What it does |
| --- | --- |
| `./install.sh` | build, install changed files, apply |
| `./install.sh colors konsole` | only the named components (`--list` shows them) |
| `./install.sh --dry-run` | print what would be written and run, change nothing |
| `./install.sh --no-apply` | install files only, keep the active theme |
| `./install.sh --accent=blue` | switch accent (one of the ten above); remembered like the variant |
| `./install.sh --light` / `--dark` | switch variant; remembered, so a plain `./install.sh` keeps it. Every variant is installed, so System Settings › Global Theme (or Plasma's light/dark switch) switches everything too: the follower applies what that page cannot (application style, Konsole, Kate, VS Code); JetBrains IDEs follow by themselves |
| `./install.sh --layout` | also apply the top bar layout |
| `./install.sh --dock` / `--no-dock` | switch to the Dock edition of the theme or back (each colour has one in System Settings › Global Theme, "My KDE Dark Blue Dock"; picking it there does the same). The dock is a bar down the left edge, like Ubuntu's, as long as the screen and always there (windows open beside it): pinned and open apps at the top (Dolphin, Konsole, VS Code if installed, System Settings at first), then a separator, Downloads and the trash at the foot, next to your panels (none of them is touched; a dock from an earlier version, at the bottom, moves to the left with its pinned apps). Right-click it, *Show Panel Configuration*, for its size, hiding and position. Downloads opens newest first as a grid with previews or as a list (the two buttons in its header); the trash opens in Dolphin and empties from its right-click menu |
| `./install.sh --system` | also theme the login screen (asks for `sudo`; see below) |
| `./install.sh --doctor` | after a Fedora or Plasma update: what of the theme still holds, and what to run; changes nothing |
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

One bar on the top edge, a step darker than the windows and with no edge line. With the dock, the
bar and the dock are one L: the launcher's icon stands over the dock's middle, at the corner.

- **left**: launcher (with the dock it stands at the corner where the bar and the dock meet, as one piece), desktop dots (current desktop is the long blue pill; scroll to switch), the app you are in
  - to pin an app to the launcher, right-click it in *All apps* or in the search results (or press the
    Menu key on it) and choose *Pin to launcher*; the same menu on a pinned app unpins it or moves it
    left or right. A pinned app carries a small pin in the lists
- **middle**: the clock. Date and time, always centred in their pill, nothing else (open apps live
  in the dock); click it or press `Meta+Space` for a month calendar, click again to close
- **right**: usage, a separator, the system tray. Usage shows CPU and memory in percent and the
  network rate down and up, as a menu bar stats app does; a value turns amber above 80 % and red above
  95 %. Click it for graphs of the last three minutes, memory in bytes and a button into System
  Monitor. The numbers come from Plasma's own sensors.

## Components

| Component | Source | Installs to |
| --- | --- | --- |
| fonts (Ubuntu Sans, Ubuntu Sans Mono; Ubuntu Font Licence) | `src/fonts/` | `~/.local/share/fonts/my-kde/` |
| colors | generated | `~/.local/share/color-schemes/my-kde.colors` |
| plasma (panel, popups, tooltips) | generated | `~/.local/share/plasma/desktoptheme/my-kde/` |
| decoration (Aurorae: square, no outline, frame or shadow, Yaru's window glyphs) | generated | `~/.local/share/aurorae/themes/my-kde/` |
| appstyle (application style, CSS for Union) | `src/union/` | `~/.local/share/union/styles/my-kde/`, and `~/.var/app/<id>/data/union/styles/` for KDE Flatpaks |
| icons (Ion, our own set, in both variants; under it Ubuntu's Yaru 26.04, its accent themes and the `my-kde-symbolic` layer; one index theme per variant) | `src/ion/`, `tools/ion.py`, `src/yaru/` | `~/.local/share/icons/` |
| gtk (GTK apps: the theme's corners, hover, focus, tabs and title buttons over Breeze GTK) | `src/gtk/` | `~/.local/share/my-kde/gtk/`, a marked block in `~/.config/gtk-{3,4}.0/gtk.css`, a read-only grant of both folders in `~/.local/share/flatpak/overrides/global` |
| konsole | generated | `~/.local/share/konsole/` |
| kate | generated | `~/.local/share/org.kde.syntax-highlighting/themes/` |
| vscode (VS Code, Insiders or VSCodium, if present) | generated | an extension, `mykde.my-kde-theme`, through the editor's own `--install-extension` |
| wallpaper (Obsidian: desktop and lock screen) | `src/wallpaper/` | `~/.local/share/wallpapers/my-kde/` |
| plasmoids (top bar widgets, launcher) | `src/plasmoids/` | `~/.local/share/plasma/plasmoids/` |
| switcher (Alt+Tab: window previews in a row) | `src/switcher/` | `~/.local/share/kwin/tabbox/my-kde/` |
| dolphin (a developer's commander, settings only) | `src/dolphin/` | `~/.config/dolphinrc`, Dolphin's view, toolbar/shortcut, places and window state files |
| jetbrains (JetBrains IDEs, if any has run) | generated | a theme plugin, `my-kde-theme.jar`, in each IDE's plugins folder |
| apps (Freelens, Teams for Linux, KeePassXC, if present) | generated | `~/.local/share/my-kde/apps/`, Freelens' `themes/my-kde.yaml`, Teams' `themes/my-kde/`, one setting each in their own config |
| follow (a theme switch in System Settings reaches every component) | `src/follow/` | `~/.local/share/my-kde/follow/`, `~/.config/systemd/user/my-kde-follow.{path,service}` |
| lookandfeel (defaults, top bar layout, splash) | `src/look-and-feel/` | `~/.local/share/plasma/look-and-feel/org.mykde.desktop/` |

Panel applets look an icon up in the Plasma style's `icons/*.svg` before the icon theme, and would
fall back to Breeze's there: the Plasma style carries an empty file for each, so the tray takes
Yaru's icons too.

The application style is CSS for Union, the style engine Plasma 6.8 ships (package `plasma-union`).
It imports the Breeze (Union) style that comes with Plasma and restyles what carries the look:
buttons, fields, lists, tabs, scrollbars, menus, tooltips. It is data, not a compiled plugin, so a
Fedora or Plasma upgrade does not break it. It covers Qt Widgets apps (Dolphin, Konsole, Kate) and
Qt Quick apps (System Settings, Discover) alike. If Union is missing, or its CSS format version moves
past the one this style declares, the install warns and keeps the classic Breeze style instead.

Flatpak apps see neither `~/.local/share` nor `~/.config` from their sandbox. A KDE Flatpak gets the
application style copied into its own data folder (`~/.var/app/<id>/data/union/styles/`), checked
against its runtime's Union; GTK Flatpaks get a read-only view of `gtk-3.0` and `gtk-4.0` through the
user's global Flatpak override. Both follow the variant on their own. A Flatpak installed later is
covered the next time `./install.sh` runs; `--uninstall` takes back exactly what it added.

The window decoration is square, with no side or bottom frame, no outline and no shadow: KWin's border
size is `None`, so its resize borders stand invisibly outside the window. The title bar takes the
palette's `header` tone, a step lighter than the window.

The lock screen is Plasma's own, dressed by the theme: the Obsidian wallpaper, our fonts, colours and
icons. It looks the same in both variants, light text on the blurred wallpaper, as the logout and
login screens do.

VS Code gets "My KDE Dark" and "My KDE Light", built from the palette with Kate's syntax colours. The
install picks the one for the active variant in `settings.json` and sets `window.titleBarStyle` to
`native`, so KDE draws VS Code's title bar with the theme's window buttons like every other window
(only when that file is plain JSON, without comments; otherwise choose both under *Preferences*).
`--uninstall` puts both values back. Nothing happens when no VS Code is
installed.

JetBrains IDEs (PyCharm, RustRover, IntelliJ IDEA, CLion, GoLand and the rest; Flatpak too) get a
theme plugin with "My KDE Dark" and "My KDE Light": the interface on top of JetBrains' own Islands
theme, the editor and console in the palette's colours, the same syntax colours as Kate and VS Code.
The install drops the plugin into every IDE that has run once and selects the theme; the IDE then
follows Plasma's dark/light switch by itself. Nothing else in the IDE (fonts, keymap, plugins) is
touched, and `--uninstall` puts the previous theme back. The title bar the IDE draws itself gets the
same window buttons as every other window and no per-project colour gradient. Restart a running IDE to load it. JetBrains
shows a "Cannot update plugin" notice for any plugin installed outside its marketplace: dismiss it,
or pick "none" under *Choose where to get updates from*.

Other apps that draw themselves get the palette where they can take it (component `apps`; each only
if installed, the Flatpak too):

- **Freelens** gets a theme, "My KDE", with both variants (`~/.config/Freelens/themes/my-kde.yaml`),
  selected with the variant following the system. Freelens keeps its settings in memory, so the
  selection is written only while it is closed: quit it and run `./install.sh apps`, or pick
  *My KDE* under *Preferences › Personalization › Theme*. Its window buttons are its own.
- **Teams for Linux** gets a user theme (`themes/my-kde/`) over Teams' Fluent colours, following
  the system's dark or light, and its one-colour tray icon (white on the dark bar, black on the
  light one). Both are read at start: quit Teams from the tray and open it again.
  A tray icon of your own (Teams' App Icon menu, `tray.icon`) follows dark and light too when it
  comes as a pair: `NAME.png` for the dark bar and `NAME-light.png` beside it for the light one.
- **KeePassXC** is set to its *Classic* theme, which draws with the system style, so it takes the
  application style and colours like any KDE app (its toolbar icons stay its own).
- **Remote Desktop Manager** draws everything itself (Avalonia) and has no theme file: it stays
  in its own dark look with its own blue.

`--uninstall` puts back every setting it changed and removes the theme files.

Night Light is left to you: the theme does not turn it on. If you want warmer colours after sunset,
turn it on under *System Settings › Display & Monitor › Night Light*. An install from before 2.1.10
turned it on; updating puts back the setting you had before it.

Dolphin is set up as a commander for a developer: it opens with one pane and splits into two from the toolbar (or `F3`), lists every folder as
details (name, size, modified, permissions) in Ubuntu Sans Mono with compact rows, folders first and dot files
shown, and marks git state on each file; a status bar runs along the bottom of each pane. The path is always typed text, and the view choices (icons, compact, details, zoom, sort, hidden
files) open from the ☰ menu with one click: Dolphin's own view button, a split button with an arrow,
is taken off the toolbar so the ☰ menu picks them up. Each pane has its own path on top of it, lined up
with the pane; the button at its start opens the places (home first). The toolbar is a commander's
button bar, icons only (names on hover): back, forward, up; new tab, new folder; copy and move to the
other pane, rename, trash; cut, copy, paste; hidden files, previews, filter; a terminal (Konsole, in its
own window), split, search and the menu. There is no side panel: the
panes take the whole window, and the places list (Remote and Recent hidden) opens on `F9` when you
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
- sets the Obsidian wallpaper as the login wallpaper (`/etc/plasmalogin.conf`, `[Greeter]`).

What it changes is backed up once in `/var/lib/my-kde`; `./install.sh --uninstall --system` puts the
login screen back exactly as it was. The login screen keeps its own copy, so after updating the
theme run `--system` again (the normal install reminds you).

## Wallpaper

"Obsidian": a near-black ground with two faint, soft graphite glows (top left, bottom right) and a
fine grain, no colour, so it sits under every accent. One picture for the desktop, the lock screen
and the login screen in both variants.

It is drawn from the palette (the `wallpaper` block of `palette/my-kde.json`), not photographed.
Python's standard library can neither blur nor write JPEG, so `tools/render-wallpaper.sh` renders it
once (a headless Chrome or Chromium, 3840x2160, saved with ImageMagick; development tools only,
install never needs them) into `src/wallpaper/obsidian.jpg`, which is committed; `tools/check.py` fails if the palette changed and the picture was not rendered again.
Details in `src/wallpaper/SOURCE.md`.

## Development

```
palette/my-kde.json   design tokens: colours, fonts, radii, opacity (the only place a colour is written)
src/<component>/      hand-written sources and templates, with {{tokens}} from the palette
tools/build.py        palette + src -> build/ (standard library only, deterministic)
tools/check.py        static checks: palette, contrast (both variants), no hand-written colours, deterministic build, every output parses
tools/preview/        a window that shows every control at once
tools/ion.py          Ion, the icon set: build, check, measure, and the previews in docs/ion/
tools/release.sh      a release in two steps: prepare (checks, previews, version, private scan), publish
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

A release is `tools/release.sh prepare X.Y.Z`, a look at what it staged, then
`tools/release.sh publish X.Y.Z "Title"`; the release notes are the changelog's section.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the ground rules and [CHANGELOG.md](CHANGELOG.md) for what
changed.

## If something goes wrong

- After an update something looks like Breeze again: `./install.sh --doctor` checks Union's CSS
  format, Aurorae, the chosen settings, the installed files, Breeze style parts, the Yaru icon
  themes, the fonts and the follower, and says what to run for each finding.
- Panels broken: `./install.sh --uninstall` puts the old panels back (only if `--layout` replaced
  them). By hand:
  `cp ~/.local/state/my-kde/plasma-org.kde.plasma.desktop-appletsrc.orig ~/.config/plasma-org.kde.plasma.desktop-appletsrc`
  then `systemctl --user restart plasma-plasmashell`.
- Widget errors: `journalctl --user -u plasma-plasmashell -b | grep -i mykde`.
- Locked out of a session: switch to a TTY with `Ctrl+Alt+F3`, log in,
  run `loginctl unlock-session <id>` (`loginctl list-sessions` shows the id).

## License

Code: GPL-3.0-or-later (see [LICENSE](LICENSE)). Fonts: Ubuntu Sans and Ubuntu Sans Mono, Copyright
Canonical Ltd., Ubuntu Font Licence 1.0 (see `src/fonts/UbuntuFont-LICENCE.txt`). Icons: Yaru, Copyright
Sam Hewitt, Canonical Ltd. and the Yaru authors, CC BY-SA 4.0 (see `src/yaru/SOURCE.md`). The wallpaper is the project's own work, under the code's licence.

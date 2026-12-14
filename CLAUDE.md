# kde-theme

The user's own KDE Plasma 6 theme: **written end to end in this repo, installed by one script and updated by
the same script.** The goal is not a setup stitched together from downloaded parts, but one coherent whole
where every surface (colors, panels, window decorations, icons, lock screen, login screen, terminal,
editor, wallpaper) comes from the same design language.

KDE-specific technical detail (file formats, paths, `plasma-apply-*` commands, caches, pitfalls) lives in the
project skill: `.claude/skills/kde-plasma-theme/SKILL.md`. Read it before touching a component.

## Hard rules

- **Everything is written in English**: code, comments, file names, docs, README, commit messages, this file.
- **No external dependencies.** No store themes (`Get New…`, KNewStuff), no Kvantum, no Latte, no third-party
  plasmoids or KWin scripts, no `pip install`, no `npm`. Allowed: what Plasma 6 ships (`kwriteconfig6`,
  `kreadconfig6`, `plasma-apply-*`, `kpackagetool6`, `qdbus6`), bash, coreutils and `python3` with the
  **standard library only**. If a component needs compiling (a C++ Qt style, a KDecoration plugin), that is
  an explicit decision to ask the user about, and the build tools get listed in the README.
- **Single source of truth: the palette.** Colors (and design tokens such as radius, spacing, opacity,
  fonts) are defined only under `palette/`. The `.colors` scheme, Konsole, Kate, the Plasma style `colors`
  file, SVGs, Aurorae, the login screen and the lock screen are **generated** from it; no color is hand-written into a
  generated file. A color written by hand in two places is a bug.
- **Install is idempotent.** `install.sh` gives the same result however many times it runs; first install
  and update are the same command. It writes changed files, clears the relevant caches and reloads the
  affected component. Every file it writes goes into a manifest; `--uninstall` removes only what the
  manifest lists and restores the user's previous settings (values from `kdeglobals`, `kwinrc`,
  `plasmarc`… backed up before the first install).
- **User space first.** Everything installs under `~/.local/share` and `~/.config`. The only thing that
  needs root is the login screen (Plasma Login Manager: `/usr/local/share`, the greeter's config in
  `/var/lib/plasmalogin/.config`, `/etc/plasmalogin.conf`): it is a separate step (`--system`), asks for
  `sudo` explicitly, backs up to `/var/lib/my-kde`, and the user install works fully without it.
- **Never touch the panel layout unasked.** `plasma-apply-lookandfeel --resetLayout` or an `evaluateScript`
  layout wipes the user's panels; it only runs with the `--layout` flag, after a warning and a backup.
- **The lock screen can lock the user out.** A broken `LockScreen.qml` makes the session impossible to
  unlock. Lock screen changes are tried with `kscreenlocker_greet --testing` before installing; the recovery
  path (`loginctl unlock-session` from another TTY) is written in the README.
- **Verification happens on the machine.** Development currently happens on Windows; the theme runs on
  Linux. Checks possible on Windows: `bash -n`, `shellcheck` (if present) and `python3 tools/check.py`
  (compiles, builds twice, parses every output). CI runs the same. Something is "working" only after it
  was installed and looked at in Plasma; if it was not, say so.
- **The repository is public** (github.com/dogusp/kde-theme). Nothing private goes into it: no host
  names, IPs, paths from the developer's machines, test-VM details, credentials or work information.
  Check the diff for these before every commit.

## Architecture

```
palette/              design tokens (colors, dark/light variants), the single source of truth
src/<component>/      templates and hand-written sources (SVG, QML, INI templates)
tools/build.py        palette + templates -> build/ (stdlib python3, deterministic output)
docs/DESIGN.md        the design system: tokens, states, shapes, checklist
tools/check.py        static checks (also CI): palette, no hand-written colour, deterministic build, outputs parse
tools/preview/        a QML window showing every control; run in Plasma, see README "Development"
build/                generated, install-ready packages (not in git)
install.sh            build/ -> system: install, update, uninstall, single component
```

Components and where they install (details in the skill):

| Component | Target |
| --- | --- |
| Color scheme | `~/.local/share/color-schemes/` |
| Plasma style (panel, popup, tooltip SVGs) | `~/.local/share/plasma/desktoptheme/` |
| Window decoration (Aurorae, SVG) | `~/.local/share/aurorae/themes/` |
| Application style (CSS for Union, layered on its Breeze style; KDE Flatpaks get a copy) | `~/.local/share/union/styles/`, `~/.var/app/<id>/data/union/styles/` |
| Global theme (L&F: splash, defaults, panel layout) | `~/.local/share/plasma/look-and-feel/` |
| Icons (`Inherits=breeze`, only the overridden ones) | `~/.local/share/icons/` |
| GTK layer (over Breeze GTK, both variants; the active one between markers; Flatpaks get a read-only grant) | `~/.local/share/my-kde/gtk/`, `~/.config/gtk-{3,4}.0/gtk.css`, `~/.local/share/flatpak/overrides/global` |
| Konsole colors + profile | `~/.local/share/konsole/` |
| Kate/KWrite color theme | `~/.local/share/org.kde.syntax-highlighting/themes/` |
| VS Code color theme (an extension; only if VS Code, Insiders or VSCodium is installed) | the editor's extensions folder via `--install-extension`, `workbench.colorTheme` and `window.titleBarStyle` in its `settings.json` |
| Wallpaper | `~/.local/share/wallpapers/` |
| Window switcher (Alt+Tab, QML) | `~/.local/share/kwin/tabbox/` |
| Dolphin commander (settings and shortcuts; no files of its own) | `~/.config/dolphinrc`, `~/.local/share/dolphin/view_properties/global/`, `~/.local/share/kxmlgui5/dolphin/`, `~/.local/share/user-places.xbel`, `~/.local/state/dolphinstaterc` |
| Own plasmoids and KWin scripts/effects | via `kpackagetool6` |
| Dock (optional, `--dock`): one panel of Plasma's, scripts in `src/dock/` | `plasma-org.kde.plasma.desktop-appletsrc`, via `evaluateScript` |
| JetBrains color theme (a plugin jar; only for IDEs that have run once, Flatpak too) | `~/.local/share/JetBrains/<IDE>/my-kde-theme.jar`, `laf.xml` and `colors.scheme.xml` in the IDE's `options/` |
| Follower (a `systemd --user` path unit: a theme switch in System Settings reaches every component) | `~/.local/share/my-kde/follow/`, `~/.config/systemd/user/my-kde-follow.{path,service}` |
| Login screen (root, `--system`): Plasma Login Manager, our installed files copied system-wide + greeter settings | `/usr/local/share/`, `/var/lib/plasmalogin/.config/`, `/etc/plasmalogin.conf` |

The application style is **our own CSS for Union**, Plasma's data-driven style engine (package
`plasma-union`, Plasma 6.8+). It imports Union's Breeze style and overrides it, so every Breeze rule we
did not rewrite still draws, but in palette colours; the goal is that no control reads as Breeze. It
covers QtWidgets and QtQuick apps alike. If Union is missing or its CSS input version changed, install
falls back to Breeze + our colour scheme with a warning. GTK apps get the colour scheme through Breeze
GTK and our layer over it (`src/gtk/gtk.css`: corners, hover, focus, tabs, GTK4 title buttons).

## `install.sh` contract

```
./install.sh                    build + install/update all user components + apply
./install.sh colors aurorae     only the named components
./install.sh --dry-run          show what would be written and which commands would run, touch nothing
./install.sh --no-apply         install files, do not change the active theme
./install.sh --light            switch to the light variant (--dark back); remembered
./install.sh --system           login screen (asks for sudo)
./install.sh --layout           also apply the panel layout (with a warning and a backup)
./install.sh --dock             add the dock, one panel of its own (--no-dock removes it); no other panel touched
./install.sh --uninstall        remove manifest entries, restore backed-up settings
./install.sh --doctor           after an update: check what still holds, change nothing, exit 1 on findings
```

- `set -euo pipefail`; each step prints one line saying what it does; an error names its component.
- Preflight: is this Plasma 6 (`plasmashell --version`), are the required commands present; if not, exit
  with a clear message.
- Targets Wayland on Fedora; build-time tools that are not installed by default are checked in preflight
  and named with their `dnf` package (none so far).

## Working conventions

- Line endings are LF (`.gitattributes`), so scripts edited on Windows do not break on Linux.
- Visual decisions (palette, corner radius, transparency, animation feel) belong to the user: propose,
  show options, never settle the main direction without approval. Once made, a decision is recorded with
  its date under **Design decisions** below.
- **`docs/DESIGN.md` is the design system**: tokens, interaction states (hover, pressed, selected,
  focus), shapes, colour use, per-surface notes, known Plasma limits and the quality checklist. Read it
  before any visual work; when a decision below changes a rule, update that file in the same change.
- **Quality is checked live.** A visual change is done only after the checklist in `docs/DESIGN.md`
  §9 ran in the VM in both variants: at least a hover sweep of the changed controls *and their
  neighbours*, compared side by side. When the user corrects one place, look for the same pattern in
  the whole theme.
- Adding a component means: `src/<component>/`, a generator in `tools/build.py`, install/apply/uninstall
  steps in `install.sh`, a row in the table above. All four together, otherwise the component is
  incomplete.

## Design decisions

- **Name: `my-kde`** (2026-12-10; 2026-12-12 the shown names became "My KDE Dark" and "My KDE Light",
  "My KDE" for shared packages, ids unchanged). Used as the package name for every component (`my-kde.colors`,
  `desktoptheme/my-kde`, `aurorae/themes/my-kde`, ...); the look-and-feel id is
  `org.mykde.desktop`.
- **Target: Fedora 45 KDE Plasma Edition** (2026-12-10). Wayland only; X11 is not a target. Fedora specifics
  are in the skill's "Fedora" section.
- **Dark and light** (2026-12-10 dark only; 2026-12-12 the user asked for a light one too and picked
  option B, "Ion Mist": a soft light grey, `bg0 #d8dce3` … `bg2 #e9ecf0`, `fg #232831`, accent `#2a62bc`;
  never pure white). The light colours live in `palette/my-kde.json` under `variants.light`; every
  per-variant component builds twice (`my-kde`, `my-kde-light`, look-and-feel `org.mykde.desktop.light`),
  both are installed, `./install.sh --light` / `--dark` applies one and is remembered. The bar's widgets
  and Alt+Tab are one package each and pick colours at run time from the theme's lightness
  (generated `Palette.js`). The light terminal is opaque: the dark wallpaper smudged through it.

- **Palette: option A "Ion"** (2026-12-10): cool graphite with an electric blue accent. Tokens:
  `bg0 #0d0f12` (panel), `bg1 #14171c` (window), `bg2 #1a1e24` (view), `bg3 #232830` (hover),
  `border #2c323b`, `fg #e6e9ef`, `muted #9aa3b2`, `accent #4c9aff`, `positive #3fcf8e`,
  `neutral #f2b84b`, `negative #ff6b6b`. Terminal normal: `#1a1e24 #ff6b6b #3fcf8e #f2b84b #4c9aff
  #c58cff #45d0e0 #c9cfd8`, bright: `#57616f #ff8f8f #6ee0a9 #ffd27a #7db6ff #d8adff #7ee3ee #f2f4f8`.
  Hues may still be nudged.
- **Monospace font: Geist Mono** (2026-12-10), bundled in the repo (OFL).
- **Interface font: Inter** (2026-12-10), bundled in the repo (OFL).
- **Built for long days** (2026-12-10). The user is a developer at the screen 10+ hours a day. Comfort
  outranks flash: no large bright areas in a dark UI, no pure white text, saturated color only where it
  carries meaning (focus, status, links), quiet animations, nothing that blinks or pulses for attention.
  Every visual choice is checked against this.

- **No compiled plugins, for longevity** (2026-12-11). The theme must survive Fedora upgrades for years
  without rebuilding: no C++ Qt style, no KDecoration plugin. Applications are styled with Union CSS,
  windows with Aurorae; Aurorae gets rounded bottom corners from a 4 px frame in the window colour.
- **The bar floats** (2026-12-11): a gap on the left, right and top, 12 px corners, a soft shadow.
  The gap is Plasma's own (8 px) and is not ours to change from data. When a window is maximised
  Plasma docks the bar flush to the edge and makes it opaque (`AdaptiveTransparency`); the user saw
  the colour change and kept it (2026-12-13).
- **Union everywhere** (2026-12-11): every control Union can style is restyled; nothing may look like Breeze.
  The default (Enter) button is not tinted: Qt Widgets marks every auto-default dialog button as
  highlighted, so a tint lands on Cancel too (seen in the file dialog); check boxes, radios and switches fill with
  `control_fill`; messages are low tints of their meaning.
- **Mouse pointer: Breeze's own** (2026-12-11). Our palette-drawn cursors were tried and dropped: the
  user prefers the familiar dark Breeze pointer. The theme does not ship cursors.
- **Launcher: own corner panel** (2026-12-11, option A of the canvas): opens under the bar's grid button
  and on Meta; search first, pinned apps, recent files, user and power in the footer.
- **Command palette: KRunner, centred** (2026-12-11): Alt+Space, `krunnerrc FreeFloating=true`; its look
  comes from the Plasma style, nothing of our own to maintain.
- **Alt+Tab: thumbnails** (2026-12-11, option A): window previews in a row, the chosen one ringed in the
  accent.
- **One 24-hour clock** (2026-12-11): the bar, the lock screen and the login screen all show `HH:mm`.
  The lock and login screens follow the time format, so only `LC_TIME` is set to `en_GB.UTF-8` in
  `plasma-localerc` (language, numbers and money untouched); takes effect at the next login.
- **Motion: Plasma's defaults** (2026-12-11), only slightly quicker (`AnimationDurationFactor 0.8`).
- **Selection: the dark blue tint** (2026-12-11), as it is now; not the full accent, not grey.
- **Sounds: Plasma's own** (2026-12-11). The theme ships no sound theme.
- **Logout screen and volume/brightness OSD: Plasma's own** (2026-12-11). In Plasma 6 they live in the
  shell package and in compiled code, not in the look-and-feel package; replacing them means shadowing
  the whole desktop shell, which breaks on upgrades. Both already draw with our Plasma style (checked).
- **Lock screen: Plasma's own, dressed by the theme** (2026-12-11). Plasma 6.8's `kscreenlocker_greet` loads
  its QML only from the shell package; a `lockscreen/` folder in the look-and-feel package is ignored
  (probed: the greeter still ran `/usr/share/plasma/shells/.../lockscreen`). It takes our wallpaper,
  fonts, Plasma style, icons and 24-hour clock, which is all a data-only theme can change there.
  **The lock, logout and login screens look the same in both variants** (2026-12-13, KDE's own rule):
  light text on the deep Bloom wallpaper (logout: on Plasma's black backdrop). They draw with the
  Complementary colour set, which KDE means to be dark in every scheme (Breeze Light's is), so ours
  is built from the dark palette for both variants, and the Plasma style declares `X-Plasma-API`,
  without which the logout screen ignored that set. Before this the light variant showed dark text
  on a 1.6x brightened wallpaper on the lock screen and unreadable dark text on the logout screen;
  that was the bug, not a choice. A light lock image was tried on 2026-12-12 and rejected ("a silly
  whiteness"), so the light variant has no light lock screen of its own.
- **Window buttons in the one hover** (2026-12-13, option B of the window button canvas; from
  2026-12-11 they were Firefox's circles). A muted glyph; under the pointer a rounded rectangle in the
  theme's hover fill and the glyph in the text colour, wider than tall (36 x 26 px). Close is no
  different: a pink fill and then a red tint were tried and read as heavy ("no red at all, like min
  and max"). It is the
  theme's standard for every small window-like button: Aurorae, the icon theme's `window-*` icons
  (apps that draw their own title bar), tab close buttons (Union and Konsole), dock and sub-window
  title bar buttons (Union), JetBrains' title bar and the launcher's icon buttons.
- **Window title centred** (2026-12-11): the title sits in the middle of the title bar (Aurorae
  `TitleAlignment=Center`).
- **Dolphin is a developer's commander** (2026-12-11, the user picked every option): two panes, details
  in Geist Mono (kept after seeing it against Inter) with size, modified and permissions, dot files shown, git state (`dolphin-plugins`,
  already on Fedora's KDE edition, so nothing to install), the path as typed text, no side panel
  (2026-12-12: the places panel starts closed, once, and F9 brings it back with Remote and Recent hidden;
  its rows are drawn by KIO's own delegate, which Union cannot inset or pad, and the user found it
  amateurish; a folder tree, alone or under places like Windows' navigation pane, was tried twice and
  dropped), a terminal on F4 that starts closed (the IDE standard: the user
  found it open by default odd), and Midnight Commander keys (F5 copy and F6
  move to the other pane, F7 new folder, F8 trash, Tab the other pane). Dolphin's own uses of those keys
  move: reload to Ctrl+R, the folder panel to Shift+F7. View choices (mode, sort, zoom, hidden files) open from the ☰ menu: Dolphin's
  view button is a split button with an arrow and the user wants one click, no arrow; off the toolbar,
  the ☰ menu takes them in. Up follows back and forward (← → ↑), filling the bare space left of the
  path, which Dolphin keeps aligned with the file view; a home button was there too and went when the
  places panel closed, since the path's own places button (shown only without the panel) starts with home.
- **Wallpaper: "Bloom", one for everything** (2026-12-12, option E of the second canvas; replaces the
  Charger photo, and a light "misty Charger" tried the same day). The user wanted something simple and
  4K-perfect, the same for both variants and the lock screen. Deeply blurred blue, cobalt, violet and
  teal fields on slate, fine grain; drawn from the palette's `wallpaper` block, rendered once on Windows
  (`tools/render-wallpaper.ps1`, Edge headless) because stdlib can't blur or write JPEG; `check.py`
  guards the palette/picture match by the SVG's hash in `src/wallpaper/SOURCE.md`.
- **Night Light on** (2026-12-12), Plasma's own schedule. Automatic dark/light switching by time of
  day was offered and declined: the variant changes only with `--light` / `--dark`.
- **Contrast is checked, in both variants** (2026-12-12): `tools/check.py` fails below WCAG 7:1 for
  body text (and above 16:1, glare), 4.5:1 for secondary text, links and accent, 3:1 for status
  colours, and checks the terminal colours on the terminal ground. Everything the theme does is
  done and looked at in both variants.
- **Dolphin's status bar runs full width** (2026-12-12): `ShowStatusBar=FullWidth`, a band under each
  pane in the window colour, instead of the small box Dolphin floats over the view's corner (the user
  found it out of place). Its free-space bar is `KCapacityBar`, which Union does not draw: KF6 paints
  it itself, so it stays as it is.
- **Dolphin shows no folder sizes** (2026-12-12): `DirectorySizeMode=None`; the item count was cut off
  in the monospace Size column. Restored tabs keep their own split state (Dolphin's session), only new
  windows and tabs open split. Union's dial handle ignores the CSS size (its `Dial.qml` sets no
  implicit size from the style): upstream, not fixable from data.
- **Usage in the bar** (2026-12-12): like the macOS menu bar stats apps, our own plasmoid
  (`org.mykde.sysmon`) before the tray, reading Plasma's own sensors (`org.kde.ksysguard.sensors`):
  CPU, memory and network (down/up) as caption-over-value text in Geist Mono. Mini graphs in the bar
  were built first and dropped by the user ("too scattered"); graphs live only in the click popup.
  No disk or temperature. Values turn amber above 80 %, red above 95 %.
- **Separators on the bar** (2026-12-12, the user asked): `org.mykde.separator`, the same 18 px
  border-colour line as the one before the active app's name, between the launcher and the desktop
  dots and between usage and the tray, to gather the groups.
- **One hover, everywhere** (2026-12-12, after a live audit the user asked for): pointed-at controls
  fill with the text colour at `state.hover` (0.07), pressed or open at `state.press` (0.11), both
  palette tokens used by Union, Plasma's buttons, our widgets, Konsole and Alt+Tab. Every control is a
  rounded rectangle (`radius.control`); icon-only buttons in apps were circles and now match (user's
  pick); since 2026-12-13 the window buttons too. The launcher's pointed-at item shows
  the neutral lift, the selection tint only for the keyboard (user's pick). We ship our own
  `widgets/button.svg`: without it Plasma fell back to Breeze's outlined hover. Tray icons keep
  Plasma's icon-only hover (compiled QML).
- **App icons: the duotone line style** (2026-12-12, option A of the icon canvas; a neutral tile and
  tiles tinted by kind were shown too): KDE apps get our own `apps/` icons in the same style as the
  System Settings sidebar, so KRunner, Alt+Tab and the launcher read as one set (Discover
  shows AppStream's own icons, not the theme's; found 2026-12-13). Brands are left alone
  (the user's call): Firefox, LibreOffice, VS Code and Fedora's own tools keep their logos.
  Info Center's sidebar followed the same day (the user asked); Wayland and X.Org keep theirs.
- **VS Code follows the palette** (2026-12-12): a generated extension with both variants, Kate's token
  colours, installed only where VS Code is. 2026-12-12, the user asked: `window.titleBarStyle` is
  set to `native`, so KDE draws its title bar with our decoration (VS Code's own has buttons no
  colour theme can change).
- **JetBrains IDEs follow the palette** (2026-12-12; the user develops in Python and Rust with
  PyCharm and RustRover): a generated theme plugin, both variants, on top of JetBrains' Islands theme
  (only its semantic colours are overridden), editor and console in Kate's token colours. The install
  only selects the theme (`laf.xml`, with autodetect so the IDE follows Plasma's dark/light) and the
  editor scheme; **nothing else in the IDE is touched** (the user's rule: "only the theme").
  2026-12-12, the user asked: the IDE's own title bar looks like ours, from the theme alone. Its
  window buttons are swapped by icon path for our Aurorae buttons (same glyphs, hover circle, soft
  pink close) and the per-project colour gradient is flattened to the window colour.
- **README screenshots double as the Global Theme previews** (2026-12-12): one scene per variant
  (PyCharm and Dolphin side by side), shot in the VM, scaled on Windows into `docs/screenshots/`;
  the look-and-feel packages copy them, so System Settings no longer shows Breeze's preview.
- **Squarer corners, one scale** (2026-12-12, the user found the theme too round and asked for it
  everywhere): `popup` 10, `panel` 10, `window` 8, `tooltip` 6, `control` 6, `small` 4, `tiny` 3 (was
  14/12/10/10/8). Every corner in the theme comes from these tokens; pills and circles stay round.
- **The light bar is nearly opaque** (2026-12-12): at 0.78 the dark wallpaper turned it mid-grey and the
  launcher's blue and the empty desktop dots faded (the user's report); light `panel` opacity is 0.92,
  and on the light bar the desktop dots are one step darker (`faint` empty, `muted` holding windows).
- **Tabs: one language with the buttons** (2026-12-13, option A of the tabs canvas; the user found the
  accent line under the open tab in Plasma's popups out of place, and the theme had three tab looks).
  No accent on any tab: page tabs fill like a pressed button, document tabs are floating chips in the
  view colour with a hairline frame (Union, Konsole, GTK, VS Code, JetBrains alike).
- **File type and folder icons stay Breeze's** (2026-12-13): our own file type set (option A of the
  file type canvas) shipped in 0.8.0 and the user found Breeze's much better (reverted in 0.8.1); the
  same day they did not like our folders either (0.8.2). Do not redraw them. Only the monochrome
  `-symbolic` folders (sidebars) stay ours; `src/icons/scalable/places/BREEZE` lists the full-size
  names left to Breeze.
- **Dock: optional, option A of the dock canvas** (2026-12-14). `./install.sh --dock` adds one
  panel of its own at the bottom, marked in its config so `--no-dock` and `--uninstall` remove only
  it; the top bar stays as it is. Plasma's task manager (pinned and open apps), our separator, and
  our own Downloads stack (`org.mykde.stack`: newest first, grid with previews or a list, switched in
  its popup's header) and trash (`org.mykde.trash`). Floating, centred, fit to content, 56 px, hides
  while a window covers it (dodge windows); size and hiding are Plasma's own panel settings, as on
  macOS. Plasma's Folder View and trash could not match the apps, hence our own. An open app has a
  short line under its icon, the active one in the accent: the user picked Plasma's task manager
  over a dot of our own, which would mean rewriting it. No magnification: Plasma has none.
  **App icons are coloured tiles at 48 px and up** (2026-12-14, option B of the dock canvas's third
  board): the first build had bare line icons ("very far apart"), then grey tiles behind them, which
  the user found amateurish. Now every app icon is a tile of its own in a palette hue
  (`app_tiles`) with its line glyph in white (`large/apps`, generated); below 48 px, in the bar,
  KRunner and the launcher, the line icons stay. Nothing is drawn behind a dock icon, at rest or
  under the pointer (a box round it pushed them apart, the user's words); the icon itself lights
  up. Plasma rounds a task's icon to a standard size (32, 48), so the dock is sized for 48 with
  room to spare and the tile is drawn at 44 of the 48, an even 6 px above and below it.
- **Status colours differ in lightness** (2026-12-12, option B of the status canvas): the three sat at
  nearly one lightness and merged for red-green colour blindness (light variant: 0.1 L* apart). Same
  hues, spread: dark `positive #36c888`, `neutral #feca6e`, `negative #f15e5f`; light `#20905c`,
  `#8f5c0c`, `#a11620`. `check.py` fails below 6 L* between any two, in normal vision and simulated
  protanopia and deuteranopia. The terminal's ANSI colours are separate and unchanged.

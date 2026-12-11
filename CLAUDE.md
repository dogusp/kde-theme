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
| Application style (CSS for Union, layered on its Breeze style) | `~/.local/share/union/styles/` |
| Global theme (L&F: splash, lock screen, logout, defaults) | `~/.local/share/plasma/look-and-feel/` |
| Icons (`Inherits=breeze`, only the overridden ones) | `~/.local/share/icons/` |
| Konsole colors + profile | `~/.local/share/konsole/` |
| Kate/KWrite color theme | `~/.local/share/org.kde.syntax-highlighting/themes/` |
| Wallpaper | `~/.local/share/wallpapers/` |
| Own plasmoids and KWin scripts/effects | via `kpackagetool6` |
| Login screen (root, `--system`): Plasma Login Manager, our installed files copied system-wide + greeter settings | `/usr/local/share/`, `/var/lib/plasmalogin/.config/`, `/etc/plasmalogin.conf` |

The application style is **our own CSS for Union**, Plasma's data-driven style engine (package
`plasma-union`, Plasma 6.8+). It imports Union's Breeze style and overrides it, so every Breeze rule we
did not rewrite still draws, but in palette colours; the goal is that no control reads as Breeze. It
covers QtWidgets and QtQuick apps alike. If Union is missing or its CSS input version changed, install
falls back to Breeze + our colour scheme with a warning. GTK apps pick up the color scheme through Breeze
GTK.

## `install.sh` contract

```
./install.sh                    build + install/update all user components + apply
./install.sh colors aurorae     only the named components
./install.sh --dry-run          show what would be written and which commands would run, touch nothing
./install.sh --no-apply         install files, do not change the active theme
./install.sh --system           login screen (asks for sudo)
./install.sh --layout           also apply the panel layout (with a warning and a backup)
./install.sh --uninstall        remove manifest entries, restore backed-up settings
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
- Adding a component means: `src/<component>/`, a generator in `tools/build.py`, install/apply/uninstall
  steps in `install.sh`, a row in the table above. All four together, otherwise the component is
  incomplete.

## Design decisions

- **Name: `my-kde`** (2026-12-10). Used as the package name for every component (`my-kde.colors`,
  `desktoptheme/my-kde`, `aurorae/themes/my-kde`, ...); the look-and-feel id is
  `org.mykde.desktop`.
- **Target: Fedora 45 KDE Plasma Edition** (2026-12-10). Wayland only; X11 is not a target. Fedora specifics
  are in the skill's "Fedora" section.
- **Dark only** (2026-12-10). The palette has a single dark variant; a light variant is not planned.

- **Palette: option A "Ion"** (2026-12-10): cool graphite with an electric blue accent. Tokens:
  `bg0 #0d0f12` (panel), `bg1 #14171c` (window), `bg2 #1a1e24` (view), `bg3 #232830` (hover),
  `border #2c323b`, `fg #e6e9ef`, `muted #9aa3b2`, `accent #4c9aff`, `positive #3fcf8e`,
  `neutral #f2b84b`, `negative #ff6b6b`. Terminal normal: `#1a1e24 #ff6b6b #3fcf8e #f2b84b #4c9aff
  #c58cff #45d0e0 #c9cfd8`, bright: `#4a525e #ff8f8f #6ee0a9 #ffd27a #7db6ff #d8adff #7ee3ee #f2f4f8`.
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
Open: how loud selection is (full accent, dark blue tint, or neutral
gray). Previews: https://claude.ai/artifact/1nY6VTXeENitSH1vQYt11K

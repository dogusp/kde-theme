# kde-theme

The user's own KDE Plasma 6 theme: **written end to end in this repo, installed by one script and updated by
the same script.** The goal is not a setup stitched together from downloaded parts, but one coherent whole
where every surface (colors, panels, window decorations, icons, cursors, lock screen, login screen, terminal,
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
  file, SVGs, Aurorae, SDDM and the lock screen are **generated** from it; no color is hand-written into a
  generated file. A color written by hand in two places is a bug.
- **Install is idempotent.** `install.sh` gives the same result however many times it runs; first install
  and update are the same command. It writes changed files, clears the relevant caches and reloads the
  affected component. Every file it writes goes into a manifest; `--uninstall` removes only what the
  manifest lists and restores the user's previous settings (values from `kdeglobals`, `kwinrc`,
  `plasmarc`… backed up before the first install).
- **User space first.** Everything installs under `~/.local/share` and `~/.config`. The only thing that
  needs root is the SDDM theme (`/usr/share/sddm/themes`, `/etc/sddm.conf.d`): it is a separate step
  (`--system`), asks for `sudo` explicitly, and the user install works fully without it.
- **Never touch the panel layout unasked.** `plasma-apply-lookandfeel --resetLayout` or an `evaluateScript`
  layout wipes the user's panels; it only runs with the `--layout` flag, after a warning and a backup.
- **The lock screen can lock the user out.** A broken `LockScreen.qml` makes the session impossible to
  unlock. Lock screen changes are tried with `kscreenlocker_greet --testing` before installing; the recovery
  path (`loginctl unlock-session` from another TTY) is written in the README.
- **Verification happens on the machine.** Development currently happens on Windows; the theme runs on
  Linux. Checks possible on Windows: `bash -n`, `shellcheck` (if present), `python3 -m py_compile`, parsing
  the generator output as INI/JSON/SVG. Something is "working" only after it was installed and looked at in
  Plasma; if it was not, say so.

## Architecture

```
palette/              design tokens (colors, dark/light variants), the single source of truth
src/<component>/      templates and hand-written sources (SVG, QML, INI templates)
tools/build.py        palette + templates -> build/ (stdlib python3, deterministic output)
build/                generated, install-ready packages (not in git)
install.sh            build/ -> system: install, update, uninstall, single component
```

Components and where they install (details in the skill):

| Component | Target |
| --- | --- |
| Color scheme | `~/.local/share/color-schemes/` |
| Plasma style (panel, popup, tooltip SVGs) | `~/.local/share/plasma/desktoptheme/` |
| Window decoration (Aurorae, SVG) | `~/.local/share/aurorae/themes/` |
| Global theme (L&F: splash, lock screen, logout, defaults) | `~/.local/share/plasma/look-and-feel/` |
| Icons (`Inherits=breeze`, only the overridden ones) | `~/.local/share/icons/` |
| Cursors | `~/.local/share/icons/<name>-cursors/` |
| Konsole colors + profile | `~/.local/share/konsole/` |
| Kate/KWrite color theme | `~/.local/share/org.kde.syntax-highlighting/themes/` |
| Wallpaper | `~/.local/share/wallpapers/` |
| Own plasmoids and KWin scripts/effects | via `kpackagetool6` |
| Login screen (root, `--system`): SDDM or Plasma Login Manager, whichever Fedora 45 ships | `/usr/share/sddm/themes/` or its PLM equivalent |

The application style (Qt widgets) is **Breeze + our own color scheme** for now: Kvantum is an external
dependency, and an own Qt style means C++ compilation. GTK apps pick up the color scheme through Breeze GTK.

## `install.sh` contract

```
./install.sh                    build + install/update all user components + apply
./install.sh colors aurorae     only the named components
./install.sh --dry-run          show what would be written and which commands would run, touch nothing
./install.sh --no-apply         install files, do not change the active theme
./install.sh --system           SDDM (asks for sudo)
./install.sh --layout           also apply the panel layout (with a warning and a backup)
./install.sh --uninstall        remove manifest entries, restore backed-up settings
```

- `set -euo pipefail`; each step prints one line saying what it does; an error names its component.
- Preflight: is this Plasma 6 (`plasmashell --version`), are the required commands present; if not, exit
  with a clear message.
- Targets Wayland on Fedora; build-time tools that are not installed by default (e.g. `xcursorgen` for
  cursors) are checked in preflight and named with their `dnf` package.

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
  `desktoptheme/my-kde`, `aurorae/themes/my-kde`, `my-kde-cursors`, ...); the look-and-feel id is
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

Open: how loud selection is (full accent, dark blue tint, or neutral
gray). Previews: https://claude.ai/artifact/1nY6VTXeENitSH1vQYt11K

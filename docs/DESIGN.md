# my-kde design system

This file holds the theme's design language: the rules every surface follows, the values they share,
and how a change is checked before it counts as done. Read it before any visual work. `CLAUDE.md`
records each decision and its date; this file gathers them into rules that apply everywhere.

The person this theme is for spends 10+ hours a day at the screen. Comfort comes before flash, in
every choice below.

## 1. Principles

1. **One source of values.** Colours, strengths, radii, fonts and sizes live in `palette/my-kde.json`.
   CSS, SVG, QML, INI and JSON are generated from it. A value written by hand in two places is a bug.
   QML reads it through the generated `Palette.js` (`Pal.c(name, background)`, `Pal.state`).
2. **Quiet by default, colour only for meaning.** Large areas are dark (or soft grey in light),
   never pure white or black. Saturated colour appears only where it means something: focus, the
   current item, status, links, values that are too high.
3. **The same thing looks the same everywhere.** A pointed-at control, a pressed control, a selected
   item and keyboard focus each have one look, whether Union, a Plasma popup, one of our widgets,
   Konsole or Alt+Tab draws it. Section 3 lists them.
4. **Both variants, always.** Every change is made, checked and photographed in dark *and* light.
5. **Data only.** No compiled plugins. If something can only be changed in compiled code, it stays as
   Plasma draws it, and section 8 records it.

## 2. Tokens (`palette/my-kde.json`)

| Group | Tokens | Use |
| --- | --- | --- |
| Grounds | `bg0` bar, `bg1` window, `bg2` view, `bg3` raised/hover fields, `editor` | each surface sits one step from its neighbour |
| Lines | `border` hairlines and separators, `border_strong` hovered field edges, slider/check outlines | |
| Text | `fg` body, `fg_soft` secondary values, `muted` captions and labels, `faint` disabled and hints | body text 7:1 to 16:1, secondary 4.5:1 (checked by `check.py`) |
| Meaning | `accent` focus, current, links; `selection` selected items (a tint, not the accent); `positive` `neutral` `negative` status | status at least 3:1, and at least 6 L* apart from each other, also under simulated red-green colour blindness (`check.py`) |
| State | `state.hover` 0.07, `state.press` 0.11 | text colour at this opacity over what is under it |
| Radius | `popup` 10, `panel` 10, `window` 8, `tooltip` 6, `control` 6, `small` 4, `tiny` 3 | every corner in the theme is one of these (2026-12-12: the scale was 14/12/10/10/8 and some 30 corners were hand-written; the user found it too round) |
| Opacity | `panel` 0.78 (light 0.92), `popup` 0.86, `terminal` 0.96 (light 1.0) | translucent surfaces over KWin blur; the light bar is nearly opaque, the dark wallpaper turned it mid-grey |
| Fonts | Inter (UI) 10/9 pt, Geist Mono 11 pt (code, numbers, file lists) | numbers that change sit in the monospace face, so they do not jitter |

## 3. Interaction states

| State | Look | Where it comes from |
| --- | --- | --- |
| Rest | Flat controls (tool buttons, rows, bar items) draw nothing. Raised controls (push buttons, combos, fields) are `bg3` with a `border` hairline. | |
| **Hover** | A fill of the text colour at `state.hover`, with the control's corner radius. **Never an outline**, never the accent. A raised control keeps its fill and its edge turns `border_strong`. | Union `--mk-hover`; Plasma `widgets/button.svg` `toolbutton-hover`; QML `Pal.state.hover`; Konsole tab CSS |
| **Pressed / open** | The same fill at `state.press`. An open popup's button stays at this strength while the popup is open. | `--mk-press`, `toolbutton-pressed`, `Pal.state.press` |
| **Selected** | The `selection` tint (a dark blue in dark, a pale blue in light), text stays `fg`. In our widgets the tint is drawn at 0.55 opacity. Inactive windows use `selection_inactive`. Never outlined. | Plasma lists (KRunner, clipboard, notifications): `widgets/viewitem.svg`, the tint with the control radius |
| **Keyboard focus** | The accent: a 2 px ring (`--focus-outline`, the accent at `state.focus`, 80%) on controls, at least 3:1 against the ground in both variants (`check.py`); tool buttons draw it as a border, since Qt Widgets' tool buttons draw no outline and their focus fill alone matched the checked buttons beside them; in lists the selection tint follows the keyboard. The pointer wins over the keyboard: an item under the pointer shows hover, not the selection tint. | |
| Disabled | Text `faint`, fields `bg2`, no hover. | |

Rules that follow from the table:
- An item that becomes "current" on hover (launcher lists) shows the **hover** look while pointed at;
  the selection tint is for keyboard choice.
- A hover fill covers the whole control, inset 3 px from its edge on the bar. It must not look smaller
  than its neighbours' (check it live next to them).
- **Tabs speak the same language** (2026-12-13, option A of the tabs canvas): no accent line anywhere.
  Tabs that switch a page (Plasma's popups, settings dialogs, Kirigami pages) fill the open one at
  `state.press`, like a pressed button. Document tabs (Dolphin, Kate, Konsole, the file dialog's
  properties, GTK notebooks, IDEs) are chips floating in the tab bar: the open one in the view colour
  with a `border` hairline, the others bare muted text with the usual hover. Plasma's `widgets/tabbar`
  is also the marker behind an open bar widget, which the shell stretches over the bar's height: the
  fill keeps 4 px clear above and below inside the SVG itself.
- Hover changes fade in Plasma's short duration (`Kirigami.Units.shortDuration`) where we draw them.

## 4. Shapes

- **Every control is a rounded rectangle with `radius.control` (6 px)**: buttons, tool buttons,
  icon-only buttons (2026-12-12: they were circles in apps), list rows, bar items, tiles. Items inside a
  control (menu rows, chips, spin buttons, the focus frame) take `radius.small`, check boxes `radius.tiny`.
  No radius is written by hand: QML uses `{{radius_*}}`, Union CSS `var(--mk-radius-*)`.
- **Pills and circles stay round** whatever the scale: radios, switches, slider and scroll handles,
  progress bars, the desktop dots.
- **Window buttons follow the one hover** (minimise, maximise, close, 2026-12-13; until then
  Firefox-style circles): a muted glyph; under the pointer a rounded rectangle in the hover fill
  (`state.hover`, pressed `state.press`) with the glyph in the text colour; close is no different (a
  pink fill, then a red tint, both read as heavy). Title bar buttons are 36 x 26 px, wider than
  tall. The same rule reaches the small buttons that stand for them: tab close buttons (Union,
  Konsole), dock and sub-window title bars, JetBrains' title bar, the launcher's lock, sleep and power.
- Pills (fully round ends) only for the current desktop dot and things that read as one token.
- Surfaces: windows 10 px, popups 14 px, tooltips 10 px, the floating bar 12 px.

## 5. Colour use

- Accent: focus rings, the current desktop, links, the focused field's
  edge, the clock's open-app marks. Not on hover, not on large fills.
- Status colours mean a threshold: the usage widget's values turn `neutral` above 80 % and
  `negative` above 95 %, the same steps the alarms use.
- The selection is a tint, not the accent (2026-12-11), so long lists of selected files stay calm.
- Light variant: "Ion Mist", soft grey grounds, no pure white anywhere; the terminal is opaque.

## 6. Layout and the bar

- The bar floats (Plasma's own 8 px gap on three sides, `radius.panel` corners, soft shadow) and docks flush when a window is
  maximised. Groups: launcher | desktop dots, active app ... clock drawer (centred) ... usage | tray.
- **Separators** (`org.mykde.separator`) are an 18 px line in `border`, the same as the line before
  the active app's name. Use them to close a group, not between every item.
- Bar text is small; numbers in Geist Mono with a fixed width (`TextMetrics` on the widest value) so
  the bar does not shift as values change.
- **The dock** (optional, `--dock`): a floating, centred panel at the bottom, 56 px, hiding while a
  window covers it. Apps | separator | Downloads, trash. Each item is a 48 px icon in a square slot
  (`iconSpacing` 0), the icon being a coloured tile (`large/apps`): 44 of its 48 px, corner 13/64,
  a vertical gradient in its `app_tiles` hue, light on the top edge, a hairline, a soft shadow, the
  line glyph in white (the text colour on `paper` and `amber`). Nothing behind it at rest or under
  the pointer: the icon lights up. Plasma rounds a task's icon to a standard size, so the slot's
  margins are even numbers (whole pixels at 1.25 and 1.5) and leave room above 48. An open app has
  a short line under its icon (muted text colour; the active one in the accent, a minimised one
  fainter, one asking for attention in `neutral`). Our Downloads and trash draw the same frame and
  round their icon the same way (`DockTile.qml`), so they match the apps at every scale.
- **Large app icons** (48 px and up, anywhere): the same coloured tiles; hues by kind of app
  (files blue, terminals and system tools graphite, documents paper, graphics violet, media red,
  network teal, office and games green, archives amber, everything else slate).
- No graphs, meters or animation in the bar itself (mini graphs were tried for usage and dropped as
  clutter, 2026-12-12); detail goes in the click popup.

## 7. Per-surface notes

| Surface | Made by | Notes |
| --- | --- | --- |
| Qt apps (Dolphin, Konsole, Kate, Settings) | Union CSS over Union's Breeze style | `src/union/contents/css/overrides.css`; a rule that does not match draws Breeze, so check it live. **Union keeps the first definition of a variable**: our values live in `tokens.css`, imported *before* Breeze; a variable set in `overrides.css` reaches only our own rules |
| Plasma popups, tray popups, bar | Plasma style SVGs we generate (`build_plasma_style`) + `FallbackTheme=default` | any `widgets/*.svg` we do not ship falls back to **Breeze**; that is how the outlined "All apps" hover appeared. When a Plasma element looks foreign, first check whether we ship that SVG. The same holds for icons: plasmashell looks an icon up in the Plasma style's `icons/<file>.svg` before the icon theme, so every Breeze `icons/*.svgz` element we draw ourselves is listed in `PLASMA_ICONS` (2026-12-13: Breeze's gear, pin and clipboard showed there). `widgets/switch.svg` draws Union's switch, one piece (three pieces left a seam at 1.5); `checkmarks`, `radiobutton`, `lineedit` and `scrollbar` draw Union's check box, radio, text field and thin scroll pill (2026-12-13: Breeze's unchecked radio was nearly invisible). Frames come in `translucent/`, `opaque/` and `solid/`: `solid/` is named directly by the bar when it turns opaque and by PC3 menus, combo box lists and tooltips (with an empty `shadow` frame round them). The check box's frame is `widgets/button`'s; the checkmark element is the whole filled box, since Plasma fades it in over the frame |
| GTK apps (Firefox's dialogs, GNOME tools) | Breeze GTK, coloured by KDE's `colors.css`, plus our layer `src/gtk/gtk.css` | a marked block in the user's `gtk.css` at user priority: control corners, hover without an outline, tabs like Union's, checked buttons in the selection tint, GTK4 title buttons from KDE's renders of our decoration. **User priority beats specificity against the theme, not within our file**: a broad rule of ours (`headerbar button`) outranks our own `.linked` corners unless kept low. Flatpaks: a read-only grant of both GTK folders (checked 2026-12-13 with a GTK3 Flatpak, both variants) |
| Our widgets | QML under `src/plasmoids/` | colours and states only from `Palette.js` |
| Window frame | Aurorae SVG (`decoration_svg`) | buttons in the one hover (close alike), centred title, 4 px frame for round bottom corners |
| Terminal | Konsole scheme + tab CSS | hover from `state.hover` |
| Alt+Tab | `src/switcher` QML | same hover and selection as the launcher |
| Editors | Kate theme, VS Code extension | token colours shared |
| Icons (`src/icons/`) | hand-written 24 px SVGs, built with the palette | one duotone line style everywhere: a 1.75 px stroke in `fg` (`ColorScheme-Text`, so it follows the scheme) and one soft `accent` fill at 0.30. Applications (`apps/`) are drawn the same way: they show in KRunner, Alt+Tab and the launcher, beside our controls (not in Discover, see section 8). Third-party apps keep their own logos (Firefox, LibreOffice, VS Code, Fedora's tools); anything we do not draw falls back to Breeze. File types and full-size folders stay Breeze's (2026-12-13: our line-style sets were tried and the user preferred Breeze's); only the `-symbolic` folders are ours (`places/BREEZE` lists the rest). In the light variant the remaining place icons' fills are opaque (the colour the 0.30 accent shows over a view), because the desktop keeps the dark wallpaper |

**Complementary is dark in both variants** (2026-12-13). Plasma's lock and logout screens draw with
the Complementary set on the wallpaper or a black backdrop; a light Complementary made the light
logout screen unreadable. It is built from the dark palette for every variant, as Breeze Light does.

## 8. Known limits (Plasma draws these in compiled code)

Accept these unless the user asks otherwise. Each was probed.
- **Tray icons have no hover fill.** The system tray's QML is compiled into its plugin and only
  brightens the icon (`active`). Our widgets beside it do have the fill.
- Dolphin's free-space bar (`KCapacityBar`): Union does not draw it; KF6 paints its own gradient.
- Dolphin's places panel rows: KIO's own delegate, cannot be padded from CSS.
- System Settings › Colors: the scheme cards draw their button and list rows with the *active*
  scheme, not the card's, so a light card under a dark theme shows a dark button and near-invisible
  "Normal text" (Breeze Light too). Union reads colours from the system scheme and ignores the
  per-item `Kirigami.Theme` the card sets; stock Union Breeze does the same (probed 2026-12-13).
- System Settings page titles drop an `&` ("Wi-Fi  Networking"): stock Union Breeze does the same
  (probed 2026-12-13), it is read as a keyboard mnemonic upstream.
- A QtQuick app open during a dark/light switch can crash (Discover: twice in about eight switches,
  2026-12-13): the stack ends in Union's own `IconPropertyGroup::color` while the style reloads.
  Not reproducible from any single step (style, colours, icons, Plasma style alone never did);
  upstream, the app just needs reopening.
- Discover shows AppStream's own icons, the PNGs cached with the catalogue, for installed apps too
  (Akregator, Ark, Kate in colour; fonts as a black "Aa" that nearly vanishes in the dark variant,
  Breeze Dark too). The icon theme is not asked, so our `apps/` icons cannot reach it (2026-12-13).
- KRunner selects the row under the pointer, so hover shows the selection tint, not the neutral
  lift of the launcher: compiled into KRunner.
- Still Breeze's (2026-12-13 sweep): a tail of app-specific actions in Okular, Gwenview and Kdenlive (pens, paper colour, timers).
- "Configure for System" in Notifications settings shows the Plasma logo (`plasma-symbolic`): a
  brand mark, left alone like Firefox's and Fedora's.
- Union's dial handle size; the lock screen's QML (layout and blur are Plasma's);
  the logout screen and OSDs (shell package).
- At scale 2.0 one device pixel next to the window outline is a shade lighter than the shadow beyond it
  (KWin filters the shadow texture at the frame's edge; absent at 1.0, lost in the outline's antialiasing
  at 1.5). Not reachable from the decoration's SVG.
- At the fractional scales (1.25, 1.75) a window's bottom edge can sit half a device pixel off, softer
  on some window sizes than on others: KWin rounds the window to device pixels, the decoration cannot
  choose where. Every piece of the decoration itself is a multiple of 4 px so that it lands on whole
  device pixels at 1.25 and 1.75 (`tools/build.py` refuses to build otherwise).

## 9. Quality checklist

Run through this for every visual change. Something is done when it was installed in the VM and
looked at, in **both variants**, at the target scale (1.5).

**Static:** `python3 tools/check.py` (palette, no hand-written colour, contrast, deterministic build,
outputs parse), `bash -n install.sh`. It also checks the status colours with Night Light on (Plasma's
default 4500 K, both ways KWin may apply it): at least 20 delta E apart and 3:1 on the window. A
screenshot cannot show this, the tint is applied at the output. Not covered: red-green colour
blindness *and* Night Light together, where positive and negative fall to about 2-6 L* apart in the
dark variant.
Motion was audited on 2026-12-13: every animation in our QML takes `Kirigami.Units` durations (so
Plasma's 0.8 factor applies), the CSS has no transitions, the terminal cursor and the launch feedback
do not blink. A new animation keeps to that; a hard-coded millisecond is a bug.

**Live, every time a control or surface changes:**
1. **Hover sweep.** Point at every interactive thing the change touches *and its neighbours*, take a
   screenshot each, and lay the crops side by side: the fill has the same strength, radius and size as
   its neighbours, no outline, no accent. Do the bar, the popup it opens, and the app surfaces.
2. **Pressed and open.** Click and hold; open the popup. The open state stays at `state.press`.
3. **Keyboard.** Tab and arrows through it: a focus ring or the selection tint is visible, and the
   pointer resting elsewhere does not fight it.
4. **Disabled and empty.** Disabled controls are `faint`; empty lists and zero values look intended.
5. **Both variants.** Repeat 1-4 in light.
6. **Edges and corners.** Zoom 3x on corners of popups, the bar and frames: no grey squares, seams,
   1 px gaps or blurry half-pixel lines (1.5 blurs odd sizes, 1.25 and 1.75 anything that is not a
   multiple of 4 px).
7. **Text.** Nothing truncated or clipped (monospace columns, translations of longer strings), no
   jitter when numbers change.
8. **Foreign look.** Anything that still looks like Breeze is either an SVG or CSS rule we do not ship
   yet, or a known limit (section 8). Find out which, write it down.

**When a decoration, the bar or a corner changes:** every scale the user may pick, 1.0, 1.25, 1.5, 1.75
and 2.0, in both variants, and two screens at different scales (a fractional one on the second), with a
window moved across. Checked on 2026-12-13 (two screens) and 2026-12-14 (all five scales, both variants:
bar, launcher, KRunner, menus, notifications, Alt+Tab, Dolphin, Konsole, System Settings, GTK, window
buttons; the decoration's corners were fixed then), the wallpaper fills both screens, the bar stays on
the primary screen (Plasma's default). How to get two screens in a VM: the skill's
Debugging section.

**When an icon, the Plasma style or a colour changes:** the shell surfaces too, in both variants.
Notifications (normal, critical, with actions; the history with Do not disturb on and off), the
volume and brightness OSD (it fades: capture about 0.7 s after `osdService.volumeChanged`), KRunner
results, Discover (home and installed) and a few System Settings pages (Notifications, Colors,
Display, Sound). First checked on 2026-12-13; that pass found Breeze's switch and Breeze icons in
plasmashell (section 5, Plasma popups) and our gear drawn as a sun.

## 10. Working method

- Visual direction belongs to the user: propose options (a canvas with both variants), let them pick,
  record the choice with its date in `CLAUDE.md` and fold the rule into this file.
- When the user corrects one place, look for the same pattern everywhere (the hover audit of
  2026-12-12 began with one widget's highlight being smaller than its neighbour's).
- After a change, report what was checked live and what was not.

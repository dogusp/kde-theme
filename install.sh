#!/usr/bin/env bash
# my-kde: install, update or remove the theme. Same command for first install and updates.
#
#   ./install.sh                    build + install/update every user component + apply
#   ./install.sh colors plasma      only the named components
#   ./install.sh --dry-run          show what would happen, touch nothing
#   ./install.sh --no-apply         install files, do not change the active theme
#   ./install.sh --layout           also replace the panel layout (backs up the old one)
#   ./install.sh --system           login screen (asks for sudo)  [not yet implemented]
#   ./install.sh --uninstall        remove what was installed, restore previous settings
#   ./install.sh --list             list components
#
# Everything goes to ~/.local/share and ~/.config. Every file written is recorded in
# ~/.local/state/my-kde/manifest; every setting changed is backed up first in
# ~/.local/state/my-kde/backup so --uninstall can put it back.

set -Eeuo pipefail

NAME="my-kde"
LNF_ID="org.mykde.desktop"
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILD="$REPO/build"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
CONF="${XDG_CONFIG_HOME:-$HOME/.config}"
CACHE="${XDG_CACHE_HOME:-$HOME/.cache}"
STATE="${XDG_STATE_HOME:-$HOME/.local/state}/$NAME"
MANIFEST="$STATE/manifest"
BACKUP="$STATE/backup"

ALL_COMPONENTS=(fonts colors plasma decoration icons konsole kate wallpaper plasmoids lookandfeel settings)

DRY_RUN=0
APPLY=1
LAYOUT=0
SYSTEM=0
UNINSTALL=0
WANTED=()

# ------------------------------------------------------------------ output

if [[ -t 1 ]]; then
    C_DIM=$'\e[2m'; C_BLUE=$'\e[34m'; C_GREEN=$'\e[32m'; C_YELLOW=$'\e[33m'; C_RED=$'\e[31m'; C_OFF=$'\e[0m'
else
    C_DIM=""; C_BLUE=""; C_GREEN=""; C_YELLOW=""; C_RED=""; C_OFF=""
fi
CURRENT="setup"
step()  { printf '%s==>%s %-11s %s\n' "$C_BLUE" "$C_OFF" "$CURRENT" "$*"; }
ok() {
    local msg="$*"
    (( DRY_RUN )) && [[ "$msg" == applied* ]] && msg="would apply"
    printf '%s==>%s %-11s %s%s%s\n' "$C_BLUE" "$C_OFF" "$CURRENT" "$C_GREEN" "$msg" "$C_OFF"
}
warn()  { printf '%swarn%s  %-11s %s\n' "$C_YELLOW" "$C_OFF" "$CURRENT" "$*" >&2; }
die()   { printf '%sfail%s  %-11s %s\n' "$C_RED" "$C_OFF" "$CURRENT" "$*" >&2; exit 1; }
trap 'printf "%sfail%s  %-11s stopped at line %s: %s\n" "$C_RED" "$C_OFF" "$CURRENT" "$LINENO" "$BASH_COMMAND" >&2' ERR

# run a command, or only print it in --dry-run
run() {
    if (( DRY_RUN )); then
        printf '%s      would run: %s%s\n' "$C_DIM" "$*" "$C_OFF" >&2
    else
        "$@"
    fi
}

# ------------------------------------------------------------------ args

usage() { sed -n '2,15p' "$0" | sed 's/^# \{0,1\}//'; }

for arg in "$@"; do
    case "$arg" in
        --dry-run)   DRY_RUN=1 ;;
        --no-apply)  APPLY=0 ;;
        --layout)    LAYOUT=1 ;;
        --system)    SYSTEM=1 ;;
        --uninstall) UNINSTALL=1 ;;
        --list)      printf '%s\n' "${ALL_COMPONENTS[@]}"; exit 0 ;;
        -h|--help)   usage; exit 0 ;;
        -*)          die "unknown option: $arg (see --help)" ;;
        *)           WANTED+=("$arg") ;;
    esac
done
if (( ${#WANTED[@]} == 0 )); then WANTED=("${ALL_COMPONENTS[@]}"); fi
for w in "${WANTED[@]}"; do
    [[ " ${ALL_COMPONENTS[*]} " == *" $w "* ]] || die "unknown component: $w (see --list)"
done

# ------------------------------------------------------------------ preflight

QDBUS=""
preflight() {
    CURRENT="preflight"
    local missing=()
    for cmd in python3 kwriteconfig6 kreadconfig6 kpackagetool6 plasma-apply-colorscheme \
               plasma-apply-desktoptheme plasma-apply-wallpaperimage fc-cache; do
        command -v "$cmd" >/dev/null 2>&1 || missing+=("$cmd")
    done
    (( ${#missing[@]} == 0 )) || die "missing commands: ${missing[*]}"
    QDBUS="$(command -v qdbus6 || command -v qdbus-qt6 || command -v qdbus || true)"
    [[ -n "$QDBUS" ]] || die "no qdbus found (qdbus6 / qdbus-qt6); on Fedora: sudo dnf install qt6-qttools"
    local ver
    ver="$(plasmashell --version 2>/dev/null | awk '{print $2}')"
    [[ "${ver%%.*}" == "6" ]] || die "needs Plasma 6, found: ${ver:-none}"
    step "Plasma $ver, ${XDG_SESSION_TYPE:-unknown} session"
    local d found=0
    for d in /usr/lib64/qt6/plugins /usr/lib/qt6/plugins /usr/lib/*/qt6/plugins; do
        [[ -e "$d/org.kde.kdecoration3/org.kde.kwin.aurorae.so" ]] && found=1
    done
    (( found )) || warn "Aurorae is not installed, window decoration stays as it is (Fedora: sudo dnf install aurorae)"
    mkdir -p "$STATE"
    touch "$MANIFEST" "$BACKUP"
}

# ------------------------------------------------------------------ files

# install_tree SRC DST: replace DST with SRC, record DST in the manifest
install_tree() {
    local src="$1" dst="$2"
    [[ -e "$src" ]] || die "build output missing: $src"
    if [[ -e "$dst" ]] && diff -rq "$src" "$dst" >/dev/null 2>&1; then
        step "unchanged  ${dst/#$HOME/\~}"
        record "$dst"
        return 0
    fi
    step "write      ${dst/#$HOME/\~}"
    run mkdir -p "$(dirname "$dst")"
    run rm -rf "$dst"
    run cp -r "$src" "$dst"
    record "$dst"
    CHANGED=1
}

record() {
    (( DRY_RUN )) && return 0
    grep -qxF "$1" "$MANIFEST" 2>/dev/null || printf '%s\n' "$1" >> "$MANIFEST"
}

# ------------------------------------------------------------------ settings

# setcfg FILE GROUP[/SUBGROUP...] KEY VALUE [DEFAULT]   (groups separated by '/')
# An absent key and an empty value are different: an empty value is written. DEFAULT is the
# program's own default for the key: an absent key then counts as DEFAULT, so keys that the
# program strips when they equal its default (KWin does) do not look changed on every run.
setcfg() {
    local file="$1" groups="$2" key="$3" value="$4" default="${5-__UNSET__}"
    local args=() g
    IFS='/' read -r -a gs <<< "$groups"
    for g in "${gs[@]}"; do args+=(--group "$g"); done
    local id="$file|$groups|$key" raw
    raw="$(kreadconfig6 --file "$file" "${args[@]}" --key "$key" --default __UNSET__ 2>/dev/null || echo __UNSET__)"
    if (( ! DRY_RUN )) && ! grep -qF "$id"$'\t' "$BACKUP"; then
        printf '%s\t%s\n' "$id" "$raw" >> "$BACKUP"
    fi
    local cur="$raw"
    [[ "$cur" == "__UNSET__" ]] && cur="$default"
    [[ "$cur" == "$value" ]] && return 0
    run kwriteconfig6 --notify --file "$file" "${args[@]}" --key "$key" "$value"
    CHANGED=1
}

delcfg() {
    local file="$1" groups="$2" key="$3"
    local args=() g
    IFS='/' read -r -a gs <<< "$groups"
    for g in "${gs[@]}"; do args+=(--group "$g"); done
    local old
    old="$(kreadconfig6 --file "$file" "${args[@]}" --key "$key" 2>/dev/null || true)"
    [[ -z "$old" ]] && return 0
    local id="$file|$groups|$key"
    (( DRY_RUN )) || grep -qF "$id"$'\t' "$BACKUP" || printf '%s\t%s\n' "$id" "$old" >> "$BACKUP"
    run kwriteconfig6 --notify --file "$file" "${args[@]}" --key "$key" --delete
}

kwin_reconfigure() { run "$QDBUS" org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true; }
# KWin's reconfigure does not make loaded effects re-read their own groups ([Effect-overview],
# [Effect-blur]); each one has to be told.
kwin_reconfigure_effect() { run "$QDBUS" org.kde.KWin /Effects org.kde.kwin.Effects.reconfigureEffect "$1" >/dev/null 2>&1 || true; }

# ------------------------------------------------------------------ components

c_fonts() {
    install_tree "$BUILD/fonts/$NAME" "$DATA/fonts/$NAME"
    if (( CHANGED )); then run fc-cache -f "$DATA/fonts/$NAME" >/dev/null; fi
    (( APPLY )) || return 0
    local ui mono
    ui="$(python3 -c 'import json;p=json.load(open("'"$REPO"'/palette/my-kde.json"));f=p["fonts"];print(f["ui"],f["ui_size"],f["small_size"],f["mono"],f["mono_size"],sep="|")')"
    IFS='|' read -r UI_FONT UI_SIZE SMALL_SIZE MONO_FONT MONO_SIZE <<< "$ui"
    local tail=",-1,5,400,0,0,0,0,0,0,0,0,0,0,1"
    setcfg kdeglobals General font "$UI_FONT,$UI_SIZE$tail"
    setcfg kdeglobals General menuFont "$UI_FONT,$UI_SIZE$tail"
    setcfg kdeglobals General toolBarFont "$UI_FONT,$UI_SIZE$tail"
    setcfg kdeglobals General smallestReadableFont "$UI_FONT,$SMALL_SIZE$tail"
    setcfg kdeglobals General fixed "$MONO_FONT,$MONO_SIZE$tail"
    setcfg kdeglobals WM activeFont "$UI_FONT,$UI_SIZE,-1,5,600,0,0,0,0,0,0,0,0,0,0,1"
}

# plasma-apply-colorscheme does nothing for the scheme it believes is active, so step away first.
apply_scheme() {
    local other=BreezeDark
    [[ "$1" == BreezeDark ]] && other=BreezeLight
    run plasma-apply-colorscheme "$other" >/dev/null 2>&1 || true
    run plasma-apply-colorscheme "$1" >/dev/null
}

c_colors() {
    install_tree "$BUILD/color-schemes/$NAME.colors" "$DATA/color-schemes/$NAME.colors"
    (( APPLY )) || return 0
    setcfg kdeglobals General ColorScheme "$NAME" >/dev/null
    delcfg kdeglobals General AccentColor
    delcfg kdeglobals General LastUsedCustomAccentColor
    if (( CHANGED )); then
        apply_scheme "$NAME"
        ok "applied"
    fi
}

c_plasma() {
    install_tree "$BUILD/plasma-style/$NAME" "$DATA/plasma/desktoptheme/$NAME"
    (( APPLY )) || return 0
    if (( CHANGED )); then
        run rm -rf "$CACHE"/plasma_theme_"$NAME"* "$CACHE"/plasma-svgelements* "$CACHE"/plasmarc
        setcfg plasmarc Theme name "$NAME" >/dev/null
        run plasma-apply-desktoptheme breeze-dark >/dev/null 2>&1 || true
        run plasma-apply-desktoptheme "$NAME" >/dev/null
        ok "applied"
    fi
}

c_decoration() {
    # Our own Aurorae (SVG) decoration, generated from the palette: rounded window, 1 px outline,
    # soft drop shadow, line-glyph buttons. Aurorae ships with Plasma (Fedora: package aurorae).
    install_tree "$BUILD/aurorae/$NAME" "$DATA/aurorae/themes/$NAME"
    (( APPLY )) || return 0
    setcfg kwinrc org.kde.kdecoration2 library org.kde.kwin.aurorae org.kde.breeze
    setcfg kwinrc org.kde.kdecoration2 theme "__aurorae__svg__$NAME" Breeze
    setcfg kwinrc org.kde.kdecoration2 ButtonsOnLeft ""
    setcfg kwinrc org.kde.kdecoration2 ButtonsOnRight "IAX"
    setcfg kwinrc org.kde.kdecoration2 BorderSize "Normal"
    setcfg kwinrc org.kde.kdecoration2 BorderSizeAuto "false"
    if (( CHANGED )); then
        # KWin keeps rendered SVG pieces in memory and in ~/.cache/ksvg-elements: drop the file
        # and step through Breeze so the decoration is loaded again from the new SVGs.
        run rm -f "$CACHE/ksvg-elements"
        run kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.breeze
        kwin_reconfigure
        (( DRY_RUN )) || sleep 1.5      # two reconfigures in a row collapse into one
        run kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
        kwin_reconfigure
        ok "applied"
    fi
}

c_icons() {
    install_tree "$BUILD/icons/$NAME" "$DATA/icons/$NAME"
    (( APPLY )) || return 0
    if (( CHANGED )); then run rm -f "$CACHE"/icon-cache.kcache; fi
    local changer
    changer="$(ls /usr/libexec/plasma-changeicons /usr/lib/plasma-changeicons /usr/lib/*/libexec/plasma-changeicons 2>/dev/null | head -1 || true)"
    if [[ -n "$changer" ]]; then
        local before; before="$(kreadconfig6 --file kdeglobals --group Icons --key Theme || true)"
        setcfg kdeglobals Icons Theme "$NAME" >/dev/null
        if (( CHANGED )) || [[ "$before" != "$NAME" ]]; then run "$changer" "$NAME" >/dev/null 2>&1 || true; ok "applied"; fi
    else
        setcfg kdeglobals Icons Theme "$NAME"
    fi
}

c_konsole() {
    install_tree "$BUILD/konsole/$NAME.colorscheme" "$DATA/konsole/$NAME.colorscheme"
    install_tree "$BUILD/konsole/$NAME.profile" "$DATA/konsole/$NAME.profile"
    (( APPLY )) || return 0
    setcfg konsolerc "Desktop Entry" DefaultProfile "$NAME.profile"
}

c_kate() {
    install_tree "$BUILD/kate/$NAME.theme" "$DATA/org.kde.syntax-highlighting/themes/$NAME.theme"
    (( APPLY )) || return 0
    # KTextEditor picks a theme matching the palette (Breeze Dark) unless auto selection is off
    local rc
    for rc in katerc kwriterc; do
        setcfg "$rc" "KTextEditor Renderer" "Auto Color Theme Selection" "false" "true"
        setcfg "$rc" "KTextEditor Renderer" "Color Theme" "$NAME"
    done
}

c_wallpaper() {
    install_tree "$BUILD/wallpaper/$NAME" "$DATA/wallpapers/$NAME"
    (( APPLY )) || return 0
    local img
    img="$(ls "$DATA/wallpapers/$NAME/contents/images/"*.jpg 2>/dev/null | head -1 || true)"
    [[ -n "$img" || $DRY_RUN -eq 1 ]] || die "wallpaper image missing"
    # apply when the files changed, or when the desktop shows something else (a reset, a manual change)
    local rc="$CONF/plasma-org.kde.plasma.desktop-appletsrc"
    if (( CHANGED )) || ! grep -qxF "Image=file://$DATA/wallpapers/$NAME" "$rc" 2>/dev/null; then
        run plasma-apply-wallpaperimage "$DATA/wallpapers/$NAME" >/dev/null
        setcfg kscreenlockerrc "Greeter/Wallpaper/org.kde.image/General" Image "file://$DATA/wallpapers/$NAME/contents/lock/3840x2160.jpg"
        setcfg kscreenlockerrc "Greeter/Wallpaper/org.kde.image/General" PreviewImage "file://$DATA/wallpapers/$NAME/contents/lock/3840x2160.jpg"
        ok "applied"
    fi
}

c_plasmoids() {
    local pkg id restart=0
    for pkg in "$BUILD"/plasmoids/*/; do
        id="$(basename "$pkg")"
        local dst="$DATA/plasma/plasmoids/$id"
        if [[ -e "$dst" ]] && diff -rq "$pkg" "$dst" >/dev/null 2>&1; then
            step "unchanged  $id"
        elif [[ -e "$dst" ]]; then
            step "upgrade    $id"
            run kpackagetool6 --type Plasma/Applet --upgrade "$pkg" >/dev/null
            restart=1
        else
            step "install    $id"
            run kpackagetool6 --type Plasma/Applet --install "$pkg" >/dev/null
            restart=1
        fi
        record "$dst"
    done
    if (( restart && APPLY )); then
        step "restarting plasmashell to load the new widget code"
        run systemctl --user restart plasma-plasmashell.service
    fi
}

c_lookandfeel() {
    local pkg="$BUILD/look-and-feel/$LNF_ID" dst="$DATA/plasma/look-and-feel/$LNF_ID"
    if [[ -e "$dst" ]] && diff -rq "$pkg" "$dst" >/dev/null 2>&1; then
        step "unchanged  $LNF_ID"
    elif [[ -e "$dst" ]]; then
        step "upgrade    $LNF_ID"; run kpackagetool6 --type Plasma/LookAndFeel --upgrade "$pkg" >/dev/null
    else
        step "install    $LNF_ID"; run kpackagetool6 --type Plasma/LookAndFeel --install "$pkg" >/dev/null
    fi
    record "$dst"
    (( APPLY )) || return 0
    setcfg kdeglobals KDE LookAndFeelPackage "$LNF_ID" >/dev/null
}

c_settings() {
    # small behaviour settings that belong to the look
    (( APPLY )) || return 0
    setcfg kdeglobals KDE widgetStyle Breeze
    setcfg kdeglobals KDE AnimationDurationFactor "0.8"
    setcfg kwinrc Plugins blurEnabled "true"
    setcfg kwinrc Plugins contrastEnabled "true"
    setcfg kwinrc Effect-blur BlurStrength "10"
    setcfg kwinrc Effect-blur NoiseStrength "2"
    # The launcher sits in the top-left corner, so that corner must not also open Overview:
    # reaching for the launcher would trigger it. Overview stays on Meta+W.
    setcfg kwinrc Effect-overview BorderActivate "9"
    if (( CHANGED )); then
        kwin_reconfigure
        kwin_reconfigure_effect overview
        kwin_reconfigure_effect blur
        ok "applied"
    fi
}

apply_layout() {
    CURRENT="layout"
    local js="$BUILD/look-and-feel/$LNF_ID/contents/layouts/org.kde.plasma.desktop-layout.js"
    [[ -f "$js" ]] || die "layout script missing: $js"
    warn "replacing your panels with the my-kde top bar"
    local rc="$CONF/plasma-org.kde.plasma.desktop-appletsrc"
    if [[ ! -f "$STATE/plasma-org.kde.plasma.desktop-appletsrc.orig" && -f "$rc" ]]; then
        run cp "$rc" "$STATE/plasma-org.kde.plasma.desktop-appletsrc.orig"
    fi
    step "your panels are saved in ${STATE/#$HOME/\~}"
    (( DRY_RUN )) || : > "$STATE/layout-applied"
    run "$QDBUS" org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "$(cat "$js")" >/dev/null
    drop_stale_widget_shortcuts
    tray_show_bell
    # The bar's desktop dots are drawn for a few desktops in one row; a single desktop
    # would leave them as one lonely pill. Only ever raises the count, never removes one.
    local n i
    n="$("$QDBUS" org.kde.KWin /VirtualDesktopManager org.kde.KWin.VirtualDesktopManager.count 2>/dev/null || echo 4)"
    if (( n < 4 )); then
        [[ -f "$STATE/desktops.orig" ]] || { (( DRY_RUN )) || echo "$n" > "$STATE/desktops.orig"; }
        for (( i = n; i < 4; i++ )); do
            run "$QDBUS" org.kde.KWin /VirtualDesktopManager org.kde.KWin.VirtualDesktopManager.createDesktop "$i" "Desktop $((i + 1))" >/dev/null
        done
        step "four virtual desktops in one row (was $n)"
    fi
    ok "panel layout applied"
}

# The tray's own containment is created after the layout script returns, so the script cannot
# reach it. Once the shell has written it, stop the shell (it saves on quit), add the bell to
# the shown items and start it again: the bell stays in the bar instead of behind the arrow.
tray_show_bell() {
    (( DRY_RUN )) && return 0
    local rc="$CONF/plasma-org.kde.plasma.desktop-appletsrc" section shown g
    local args=()
    sleep 2
    run systemctl --user stop plasma-plasmashell.service
    # Plasma 6.8 keeps the tray's items under the tray applet itself; older releases in a
    # separate org.kde.plasma.private.systemtray containment. Take whichever this one wrote.
    section="$(awk '/^\[/ { h = $0 }
                    /^plugin=org\.kde\.plasma\.(private\.)?systemtray$/ { print h }' "$rc" | tail -1)"
    if [[ -n "$section" ]]; then
        section="${section#[}"; section="${section%]}"
        IFS='|' read -r -a gs <<< "${section//][/|}"
        for g in "${gs[@]}"; do args+=(--group "$g"); done
        shown="$(kreadconfig6 --file "$rc" "${args[@]}" --group General --key shownItems)"
        [[ ",$shown," == *",org.kde.plasma.notifications,"* ]] || \
            run kwriteconfig6 --file "$rc" "${args[@]}" --group General \
                --key shownItems "${shown:+$shown,}org.kde.plasma.notifications"
    else
        warn "could not find the tray; the bell stays behind the arrow"
    fi
    run systemctl --user start plasma-plasmashell.service
}

# Removing a panel leaves its widgets' global shortcuts ("activate widget N") registered, so a
# second layout run would have two widgets fighting over Meta+Space. Drop every widget shortcut
# whose applet id no longer exists.
drop_stale_widget_shortcuts() {
    local rc="$CONF/plasma-org.kde.plasma.desktop-appletsrc" name id
    (( DRY_RUN )) && { printf '%s      would drop widget shortcuts of removed applets%s\n' "$C_DIM" "$C_OFF" >&2; return 0; }
    while IFS= read -r name; do
        id="${name##* }"
        [[ "$id" =~ ^[0-9]+$ ]] || continue
        if ! grep -q "^\[Containments\]\[[0-9]*\]\[Applets\]\[$id\]$" "$rc"; then
            "$QDBUS" org.kde.kglobalaccel /kglobalaccel org.kde.KGlobalAccel.unregister plasmashell "$name" >/dev/null 2>&1 || true
            step "dropped    stale shortcut: $name"
        fi
    done < <("$QDBUS" org.kde.kglobalaccel /component/plasmashell org.kde.kglobalaccel.Component.shortcutNames 2>/dev/null | grep '^activate widget ')
}

# ------------------------------------------------------------------ uninstall

# The colour scheme the active look-and-feel package sets by default.
default_color_scheme() {
    local lnf dir f
    lnf="$(kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage || true)"
    [[ -n "$lnf" ]] || lnf="org.kde.breeze.desktop"
    for dir in "$DATA/plasma/look-and-feel" /usr/share/plasma/look-and-feel; do
        f="$dir/$lnf/contents/defaults"
        if [[ -f "$f" ]]; then
            kreadconfig6 --file "$f" --group kdeglobals --group General --key ColorScheme --default BreezeLight
            return 0
        fi
    done
    echo BreezeLight
}

uninstall() {
    CURRENT="uninstall"
    [[ -s "$MANIFEST" || -s "$BACKUP" ]] || { warn "nothing recorded, nothing to remove"; return 0; }
    # settings first, so the old theme names are back before files disappear
    local line id old file groups key args g
    while IFS=$'\t' read -r id old; do
        [[ -n "$id" ]] || continue
        IFS='|' read -r file groups key <<< "$id"
        args=()
        IFS='/' read -r -a gs <<< "$groups"
        for g in "${gs[@]}"; do args+=(--group "$g"); done
        if [[ "$old" == "__UNSET__" ]]; then
            run kwriteconfig6 --notify --file "$file" "${args[@]}" --key "$key" --delete
        else
            run kwriteconfig6 --notify --file "$file" "${args[@]}" --key "$key" "$old"
        fi
    done < "$BACKUP"
    # Applying a scheme also copies its colours into kdeglobals ([Colors:*], [WM]); putting the old
    # name back is not enough, the old scheme has to be applied again. No name recorded means the
    # look-and-feel default (Fedora: BreezeLight).
    local scheme style unset=0
    scheme="$(kreadconfig6 --file kdeglobals --group General --key ColorScheme || true)"
    [[ -n "$scheme" ]] || { scheme="$(default_color_scheme)"; unset=1; }
    style="$(kreadconfig6 --file plasmarc --group Theme --key name || true)"
    if [[ -n "$scheme" && "$scheme" != "$NAME" ]]; then
        step "colour scheme back to $scheme"
        apply_scheme "$scheme" || true
        # it was the default before, keep it the default (the colours copied in are the same)
        (( unset )) && run kwriteconfig6 --notify --file kdeglobals --group General --key ColorScheme --delete
    fi
    [[ -n "$style" && "$style" != "$NAME" ]] && run plasma-apply-desktoptheme "$style" >/dev/null 2>&1 || true
    if [[ -d "$STATE/kdedefaults.orig" ]]; then
        step "look-and-feel defaults back"
        run rm -rf "$CONF/kdedefaults"
        run cp -a "$STATE/kdedefaults.orig" "$CONF/kdedefaults"
    elif [[ -e "$STATE/kdedefaults.absent" ]]; then
        run rm -rf "$CONF/kdedefaults"
    fi
    # GTK apps take the icon theme from their own settings files; plasma-changeicons rewrites them
    local icons changer
    icons="$(kreadconfig6 --file kdeglobals --group Icons --key Theme || true)"
    changer="$(ls /usr/libexec/plasma-changeicons /usr/lib/plasma-changeicons /usr/lib/*/libexec/plasma-changeicons 2>/dev/null | head -1 || true)"
    [[ -n "$icons" ]] || icons="$(kreadconfig6 --file "$CONF/kdedefaults/kdeglobals" --group Icons --key Theme --default breeze)"
    if [[ -n "$changer" ]]; then
        # like the colour scheme, the name it believes is active is a no-op: step away first
        local other=breeze-dark
        [[ "$icons" == breeze-dark ]] && other=breeze
        run "$changer" "$other" >/dev/null 2>&1 || true
        run "$changer" "$icons" >/dev/null 2>&1 || true
    fi
    # files go before the shell restarts, so it does not start against half-removed packages
    run systemctl --user stop plasma-plasmashell.service
    if [[ -f "$STATE/layout-applied" && -f "$STATE/plasma-org.kde.plasma.desktop-appletsrc.orig" ]]; then
        step "restoring your previous panels"
        run cp "$STATE/plasma-org.kde.plasma.desktop-appletsrc.orig" "$CONF/plasma-org.kde.plasma.desktop-appletsrc"
    fi
    local path
    while IFS= read -r path; do
        [[ -n "$path" && "$path" == "$HOME"/* ]] || continue
        step "remove     ${path/#$HOME/\~}"
        run rm -rf "$path"
    done < "$MANIFEST"
    run fc-cache -f >/dev/null 2>&1 || true
    run rm -rf "$CACHE"/icon-cache.kcache "$CACHE"/plasma_theme_*.kcache "$CACHE"/plasma-svgelements*
    run systemctl --user start plasma-plasmashell.service
    local wp=""
    [[ -f "$STATE/layout-applied" ]] || wp="$(cat "$STATE/wallpaper.orig" 2>/dev/null || true)"
    if [[ -n "$wp" ]]; then
        sleep 3   # the shell has to be up to take a wallpaper
        run plasma-apply-wallpaperimage "${wp#file://}" >/dev/null 2>&1 || warn "could not put back wallpaper ${wp#file://}"
    fi
    # desktops the layout added: remove the last ones (their windows move to the others)
    if [[ -f "$STATE/desktops.orig" ]]; then
        local want n id
        want="$(cat "$STATE/desktops.orig")"
        n="$("$QDBUS" org.kde.KWin /VirtualDesktopManager org.kde.KWin.VirtualDesktopManager.count 2>/dev/null || echo 0)"
        while (( n > want && want >= 1 )); do
            id="$(kreadconfig6 --file kwinrc --group Desktops --key "Id_$n")"
            [[ -n "$id" ]] || break
            run "$QDBUS" org.kde.KWin /VirtualDesktopManager org.kde.KWin.VirtualDesktopManager.removeDesktop "$id" >/dev/null || break
            (( n-- ))
        done
        step "back to $want virtual desktop(s)"
    fi
    kwin_reconfigure
    (( DRY_RUN )) || rm -rf "$STATE"
    ok "removed; previous settings restored"
}

# What the first install changes outside single keys, saved once before anything is touched:
# - the panel file (restored on uninstall only if --layout replaced the panels),
# - the wallpaper the desktop showed,
# - ~/.config/kdedefaults, where Plasma writes the defaults of the active look-and-feel package
#   (it fills it from ours as soon as LookAndFeelPackage points at it).
snapshot_once() {
    (( DRY_RUN || ! APPLY )) && return 0
    [[ -e "$STATE/snapshot" ]] && return 0
    # an install from before snapshots existed: the current state is already ours, do not save it
    if [[ -s "$MANIFEST" ]]; then : > "$STATE/snapshot"; return 0; fi
    CURRENT="snapshot"
    local rc="$CONF/plasma-org.kde.plasma.desktop-appletsrc" defaults="$CONF/kdedefaults"
    [[ -f "$rc" ]] && cp "$rc" "$STATE/plasma-org.kde.plasma.desktop-appletsrc.orig"
    awk '/^\[Containments\]\[[0-9]+\]\[Wallpaper\]\[org\.kde\.image\]\[General\]$/ {w=1; next}
         /^\[/ {w=0} w && /^Image=/ {sub(/^Image=/, ""); print; exit}' "$rc" > "$STATE/wallpaper.orig" 2>/dev/null || true
    if [[ -d "$defaults" ]]; then cp -a "$defaults" "$STATE/kdedefaults.orig"; else : > "$STATE/kdedefaults.absent"; fi
    : > "$STATE/snapshot"
    step "saved your current panels, wallpaper and look-and-feel defaults"
}

# ------------------------------------------------------------------ main

preflight

if (( UNINSTALL )); then
    uninstall
    exit 0
fi

snapshot_once

CURRENT="build"
step "python3 tools/build.py"
python3 "$REPO/tools/build.py" >/dev/null

for c in "${WANTED[@]}"; do
    CURRENT="$c"
    CHANGED=0
    "c_$c"
done

if (( LAYOUT )); then apply_layout; fi
if (( SYSTEM )); then CURRENT="system"; warn "login screen theme is not written yet; nothing to do"; fi

CURRENT="done"
if (( DRY_RUN )); then ok "dry run: nothing was changed"; else ok "my-kde is installed"; fi

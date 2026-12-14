#!/bin/bash
# my-kde follower: makes the whole desktop follow the global theme.
#
# System Settings' Global Theme page, Plasma's light/dark switch and install.sh all set the
# look-and-feel package, but the page applies only part of a package (it skips our application
# style, and kept the old colour scheme where install.sh had set one), and nothing in a
# look-and-feel package reaches Konsole, Kate or VS Code. This runs whenever kdeglobals changes
# (my-kde-follow.path); when the active package is one of ours and differs from the variant last
# applied, it applies every variant-dependent setting, the same ones install.sh does.
set -u
NAME="{{name}}"
LNF="{{lnf_id}}"
HERE="$(cd "$(dirname "$0")" && pwd)"
STATE="${XDG_STATE_HOME:-$HOME/.local/state}/$NAME"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"

lnf="$(kreadconfig6 --file kdeglobals --group KDE --key LookAndFeelPackage)"
case "$lnf" in
    "$LNF")       variant=dark;  pkg="$NAME" ;;
    "$LNF.light") variant=light; pkg="$NAME-light" ;;
    *)            exit 0 ;;      # another theme: not ours to follow
esac
[[ "$(cat "$STATE/variant" 2>/dev/null)" == "$variant" ]] && exit 0
mkdir -p "$STATE"
echo "$variant" > "$STATE/variant"   # first, so the writes below do not start a second run
sleep 2                              # let the page finish writing its own settings first

w() { kwriteconfig6 --notify --file "$1" --group "$2" --key "$3" "$4"; }
shown="$(awk -F'\t' -v id="$pkg" '$1 == id { print $2 }' "$HERE/names.tsv")"

# application style (Union), when it is the one in use: before the colour scheme, because running
# applications reload their style when the palette changes, and must find the new one then
# Union keeps compiled styles in ~/.cache/union, and the shell kept drawing its menus from the
# other variant's entry: drop it
rm -rf "${XDG_CACHE_HOME:-$HOME/.cache}/union"
w kdeglobals KDE unionStyle "$pkg"
# colour scheme: applying the name already active is a no-op, so step away first
w kdeglobals General ColorScheme "$pkg"
plasma-apply-colorscheme BreezeDark >/dev/null 2>&1
plasma-apply-colorscheme "$pkg" >/dev/null 2>&1
qdbus="$(command -v qdbus6 || command -v qdbus-qt6 || command -v qdbus)"
# icons, Plasma style, window decoration
changer="$(ls /usr/libexec/plasma-changeicons /usr/lib/plasma-changeicons /usr/lib/*/libexec/plasma-changeicons 2>/dev/null | head -1)"
w kdeglobals Icons Theme "$pkg"
[[ -n "$changer" ]] && "$changer" "$pkg" >/dev/null 2>&1
w plasmarc Theme name "$pkg"
plasma-apply-desktoptheme "$pkg" >/dev/null 2>&1
if [[ "$(kreadconfig6 --file kwinrc --group org.kde.kdecoration2 --key library)" == org.kde.kwin.aurorae ]]; then
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme "__aurorae__svg__$pkg"
    [[ -n "$qdbus" ]] && "$qdbus" org.kde.KWin /KWin reconfigure >/dev/null 2>&1
fi
# terminal (new windows), Kate and KWrite
w konsolerc "Desktop Entry" DefaultProfile "$pkg.profile"
w konsolerc TabBar TabBarUserStyleSheetFile "file://$DATA/konsole/$pkg-tabs.css"
# open terminals too, where a session still uses our other variant's profile
if [[ -n "$qdbus" ]]; then
    case "$variant" in dark) old="$NAME-light" ;; light) old="$NAME" ;; esac
    for svc in $("$qdbus" | grep -o 'org\.kde\.konsole-[0-9]*'); do
        for s in $("$qdbus" "$svc" | grep '^/Sessions/'); do
            [[ "$("$qdbus" "$svc" "$s" org.kde.konsole.Session.profile 2>/dev/null)" == "$old" ]] \
                && "$qdbus" "$svc" "$s" org.kde.konsole.Session.setProfile "$pkg" >/dev/null 2>&1
        done
    done
fi
# GTK apps: our layer in the user's gtk.css (they take it when they start)
[[ -f "$DATA/$NAME/gtk/gtk.py" ]] && python3 "$DATA/$NAME/gtk/gtk.py" apply "$DATA/$NAME/gtk/$pkg.css" >/dev/null 2>&1
for rc in katerc kwriterc; do w "$rc" "KTextEditor Renderer" "Color Theme" "$shown"; done
# VS Code and its siblings, where install.sh put our extension
if [[ -s "$STATE/vscode-editors" ]]; then
    while IFS= read -r cli; do
        python3 "$HERE/vscode.py" apply "$STATE" "$cli" "$shown" >/dev/null 2>&1
    done < "$STATE/vscode-editors"
fi
# The shell takes the new style from the notified change; it is not restarted (2026-12-14): each
# restart leaked about 100 MB of graphics memory in the VMware guest driver, and a restart is not
# needed for the switch in Plasma 6.8 (menus and the launcher checked both ways). The cache goes
# again because applications still running on the old style refill it in between,
rm -rf "${XDG_CACHE_HOME:-$HOME/.cache}/union"
# and once more when everything has settled: running applications get the style and the palette
# change one after the other and can still write an entry made of the new style and the old
# palette (a file dialog then opened with black fields and invisible text)
sleep 5
rm -rf "${XDG_CACHE_HOME:-$HOME/.cache}/union"
exit 0

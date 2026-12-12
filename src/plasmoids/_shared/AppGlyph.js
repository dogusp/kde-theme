.pragma library
// One quiet line glyph per kind of app, drawn in the bar's text colour.
// Full-colour app icons are loud next to the bar's monochrome text and tray; the
// bar names the app in words, so the glyph only has to say what kind of thing it is.

// First match wins, so specific names come before the words they contain
// (libreoffice-calc before calc, kjournaldbrowser before browser).
const RULES = [
    ["terminal",   /konsole|terminal|alacritty|kitty|foot|wezterm|yakuake|ptyxis/],
    ["table",      /libreoffice-calc|spreadsheet/],
    ["slides",     /libreoffice-impress|presentation/],
    ["chart",      /systemmonitor|system monitor|ksysguard|filelight|journal|htop|btop|resources/],
    ["phone",      /kdeconnect|kde connect|phone/],
    ["people",     /kaddressbook|contact/],
    ["calendar",   /korganizer|calendar|kclock|merkuro/],
    ["feed",       /akregator|feed|rss|news/],
    ["archive",    /\bark\b|org\.kde\.ark|archiv|file-roller|compress/],
    ["calculator", /kcalc|calculator|qalculate/],
    ["disk",       /partition|k3b|gcdmaster|gparted|disk|burn/],
    ["game",       /kmahjongg|kmines|kpat|patience|game|steam|lutris/],
    ["key",        /kleopatra|kwallet|gnupg|keepass|password|firewall|seahorse/],
    ["help",       /khelpcenter|help|plasma-welcome|welcome center|kinfocenter|info center/],
    ["camera",     /kamoso|camera|qrca|cheese|snapshot/],
    ["remote",     /krdc|krfb|remote|vnc|rdp/],
    ["emoji",      /emojier|emoji|kcharselect|charselect/],
    ["download",   /ktorrent|transmission|qbittorrent|torrent/],
    ["search",     /kfind|search|catfish/],
    ["warning",    /drkonqi|crash|abrt|problem/],
    ["folder",     /dolphin|nautilus|nemo|thunar|files|krusader/],
    ["globe",      /firefox|chrom|brave|vivaldi|falkon|epiphany|browser|zen|librewolf/],
    ["code",       /kate|code|codium|zed|kdevelop|jetbrains|idea|pycharm|sublime|neovim|nvim/],
    ["text",       /kwrite|gedit|text-?editor|notes|marknote|ghostwriter|kmouth/],
    ["settings",   /systemsettings|settings|preferences|control|kmenuedit|menu editor/],
    ["package",    /discover|software|packagekit|flatpak/],
    ["image",      /gwenview|spectacle|krita|gimp|inkscape|image|photo|loupe|digikam|showfoto|kolourpaint|paint/],
    ["document",   /okular|evince|libreoffice|calligra|document|pdf|skanpage|scan/],
    ["chat",       /slack|discord|telegram|signal|element|neochat|teams|chat|sms/],
    ["mail",       /thunderbird|kmail|mail|evolution|geary|kontact|ktnef|sieve|pimdata|akonadi/],
    ["media",      /vlc|mpv|haruna|elisa|spotify|music|video|totem|celluloid|dragon|player/],
];

function glyph(appId, appName) {
    const s = ((appId || "") + " " + (appName || "")).toLowerCase();
    for (let i = 0; i < RULES.length; ++i) {
        if (RULES[i][1].test(s)) return "glyphs/" + RULES[i][0] + ".svg";
    }
    return "glyphs/window.svg";
}

// A window title ends with its app ("install.sh — Kate"); match only that part, so words in a
// document's name ("Welcome", "Calendar") do not pick the glyph.
function glyphForTitle(title) {
    const t = title || "";
    for (const sep of [" \u2014 ", " \u2013 ", " - "]) {
        const i = t.lastIndexOf(sep);
        if (i >= 0) return glyph("", t.slice(i + sep.length));
    }
    return glyph("", t);
}

.pragma library
// One quiet line glyph per kind of app, drawn in the bar's text colour.
// Full-colour app icons are loud next to the bar's monochrome text and tray; the
// bar names the app in words, so the glyph only has to say what kind of thing it is.

const RULES = [
    ["terminal", /konsole|terminal|alacritty|kitty|foot|wezterm|yakuake|ptyxis/],
    ["folder",   /dolphin|nautilus|nemo|thunar|files|krusader/],
    ["globe",    /firefox|chrom|brave|vivaldi|falkon|epiphany|browser|zen|librewolf/],
    ["code",     /kate|code|codium|zed|kdevelop|jetbrains|idea|pycharm|sublime|neovim|nvim/],
    ["text",     /kwrite|gedit|text-?editor|notes|marknote|ghostwriter/],
    ["settings", /systemsettings|settings|kinfocenter|preferences|control/],
    ["package",  /discover|software|packagekit|flatpak/],
    ["image",    /gwenview|spectacle|krita|gimp|inkscape|image|photo|loupe/],
    ["document", /okular|evince|libreoffice|calligra|document|pdf/],
    ["chat",     /slack|discord|telegram|signal|element|neochat|teams|chat/],
    ["mail",     /thunderbird|kmail|mail|evolution|geary/],
    ["media",    /vlc|mpv|haruna|elisa|spotify|music|video|totem|celluloid/],
    ["warning",  /drkonqi|crash/],
];

function glyph(appId, appName) {
    const s = ((appId || "") + " " + (appName || "")).toLowerCase();
    for (let i = 0; i < RULES.length; ++i) {
        if (RULES[i][1].test(s)) return "glyphs/" + RULES[i][0] + ".svg";
    }
    return "glyphs/window.svg";
}

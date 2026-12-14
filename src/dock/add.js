// my-kde dock: a floating, centred panel at the bottom, added next to the panels you have.
//   pinned and open apps (Plasma's task manager) | Downloads and the trash (our tiles)
// It touches no other panel. Marked in its own config, so --no-dock and --uninstall find it and a
// second --dock does not add another. Size, visibility and position change in Plasma's own panel
// settings (right-click the dock, "Show Panel Configuration").

function isDock(p) {
    p.currentConfigGroup = ["General"];
    return p.readConfig("myKdeDock", "") === "true";
}

var have = panels().filter(isDock);
if (have.length) {
    print("present " + have[0].id);
} else {
    var dock = new Panel("org.kde.panel");
    dock.location = "bottom";
    dock.height = {{dock_height}};
    dock.hiding = "dodgewindows";       // hides while a window covers it, comes back at the bottom edge
    try { dock.floating = true; } catch (e) {}
    try { dock.lengthMode = "fit"; } catch (e) {}
    try { dock.alignment = "center"; } catch (e) {}
    dock.currentConfigGroup = ["General"];
    dock.writeConfig("myKdeDock", "true");

    // the apps pinned at first: the first installed name of each row (Fedora and Flathub name some
    // apps differently); a row with none installed is left out
    // (no browser and no text editor since 2026-12-14, the user's pick: files, terminal, code, settings)
    var wanted = [["org.kde.dolphin"], ["org.kde.konsole"], ["code", "com.visualstudio.code"],
                  ["systemsettings", "org.kde.systemsettings"]];
    var launchers = [];
    wanted.forEach(function (names) {
        for (var i = 0; i < names.length; i++) {
            if (applicationExists(names[i] + ".desktop")) { launchers.push("applications:" + names[i] + ".desktop"); break; }
        }
    });
    var tasks = dock.addWidget("org.kde.plasma.icontasks");
    tasks.currentConfigGroup = ["General"];
    tasks.writeConfig("launchers", launchers);   // a list: a joined string reads as one broken launcher
    // below the setting's range: Plasma makes an icon task as wide as tall plus its frame's side
    // margins times this; -1 takes them off, so the icons stand 8 px apart, still 48 px each
    tasks.writeConfig("iconSpacing", -1);

    dock.addWidget("org.mykde.separator");

    // Downloads, newest first, as a grid or a list (the buttons in its popup), and the trash: our own
    // widgets, so they take the same tile as the apps
    dock.addWidget("org.mykde.stack");
    dock.addWidget("org.mykde.trash");
    print("added " + dock.id);
}

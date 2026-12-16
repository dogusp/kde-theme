// my-kde dock: a bar down the left edge, as long as the screen and always there (2026-12-15, the
// user: like Ubuntu's, a sibling of the top bar; on the edge like it, not floating), added next to
// the panels you have.
//   the launcher, pinned and open apps (Plasma's task manager) ... | Downloads and the trash (our
//   tiles), at the foot
// The launcher moves from the top bar to the top of the dock, like Ubuntu's app grid (2026-12-16, the
// user), and the bar's desktop dots move into the corner it leaves. The bar remembers the launcher's
// place (myKdeLauncherAt), so src/dock/remove.js puts it back there.
// It touches no other panel. Marked in its own config, so --no-dock and --uninstall find it and a
// second --dock does not add another. A dock from before (at the bottom) is replaced by this one,
// keeping its pinned apps. Size and visibility change in Plasma's own panel settings (right-click
// the dock, "Show Panel Configuration").

function isDock(p) {
    p.currentConfigGroup = ["General"];
    return p.readConfig("myKdeDock", "") === "true";
}

function tasksOf(p) {
    var w = p.widgets("org.kde.plasma.icontasks");
    return w.length ? w[0] : null;
}

// Plasma's task manager draws a speaker beside an app playing sound; on a narrow bar it overhangs
// the icon (the user asked for none, 2026-12-15)
function quietTasks(tasks) {
    tasks.currentConfigGroup = ["General"];
    tasks.writeConfig("indicateAudioStreams", false);
}

// the launcher on the top bar lines its button up with the dock (its icon over the dock's middle)
function tellLaunchers(width) {
    panels().forEach(function (p) {
        p.widgets("org.mykde.launcher").forEach(function (w) {
            w.currentConfigGroup = ["General"];
            w.writeConfig("dockWidth", width);
        });
    });
}

function setOrder(p, ids) {
    p.currentConfigGroup = ["General"];
    p.writeConfig("myKdeOrder", ids.join(";"));   // src/dock/order.sh makes it the AppletOrder
}

function orderOf(p) {
    p.currentConfigGroup = ["General"];
    var o = String(p.readConfig("AppletOrder", "")).split(";").filter(function (x) { return x !== ""; });
    p.widgets().forEach(function (w) { if (o.indexOf(String(w.id)) < 0) o.push(String(w.id)); });
    return o;
}

// the bar's launcher leaves it; the bar keeps where it stood
function launcherOffBars() {
    panels().forEach(function (p) {
        if (isDock(p)) return;
        p.widgets("org.mykde.launcher").forEach(function (w) {
            var at = orderOf(p).indexOf(String(w.id));
            w.remove();
            p.currentConfigGroup = ["General"];
            p.writeConfig("myKdeLauncherAt", at < 0 ? 0 : at);
        });
    });
}

// the dock's launcher, its first tile
function launcherOnDock(dock) {
    if (dock.widgets("org.mykde.launcher").length) return;
    var l = dock.addWidget("org.mykde.launcher");
    setOrder(dock, [String(l.id)].concat(orderOf(dock).filter(function (x) { return x !== String(l.id); })));
}

var have = panels().filter(isDock);
var keep = null;                        // the pinned apps of a bottom dock being replaced
if (have.length && have[0].location !== "left") {
    var old = tasksOf(have[0]);
    if (old) { old.currentConfigGroup = ["General"]; keep = old.readConfig("launchers", ""); }
    have[0].remove();
    have = [];
}

if (have.length) {
    var t = tasksOf(have[0]);
    if (t) quietTasks(t);
    // the left dock of 2.1.0 floated; once, it moves onto the edge like the bar (after that its
    // floating is the user's to change in the panel settings)
    have[0].currentConfigGroup = ["General"];
    if (have[0].readConfig("myKdeDockOnEdge", "") !== "true") {
        try { have[0].floating = false; } catch (e) {}
        have[0].writeConfig("myKdeDockOnEdge", "true");
    }
    launcherOffBars();
    launcherOnDock(have[0]);
    tellLaunchers(have[0].height);
    print("present " + have[0].id);
} else {
    var dock = new Panel("org.kde.panel");
    dock.location = "left";
    dock.height = {{dock_height}};      // the bar's width: the least that gives the apps 32 px icons
    dock.hiding = "none";               // always there: windows open beside it, not under it
    try { dock.floating = false; } catch (e) {}   // on the edge, like the bar
    dock.currentConfigGroup = ["General"];
    dock.writeConfig("myKdeDockOnEdge", "true");
    try { dock.lengthMode = "fill"; } catch (e) {}
    dock.currentConfigGroup = ["General"];
    dock.writeConfig("myKdeDock", "true");

    // the apps pinned at first: the first installed name of each row (Fedora and Flathub name some
    // apps differently); a row with none installed is left out
    // (no browser and no text editor since 2026-12-14, the user's pick: files, terminal, code, settings)
    var launchers = [];
    if (keep && keep.length) {
        launchers = typeof keep === "string" ? keep.split(",") : keep;
    } else {
        var wanted = [["org.kde.dolphin"], ["org.kde.konsole"], ["code", "com.visualstudio.code"],
                      ["systemsettings", "org.kde.systemsettings"]];
        wanted.forEach(function (names) {
            for (var i = 0; i < names.length; i++) {
                if (applicationExists(names[i] + ".desktop")) { launchers.push("applications:" + names[i] + ".desktop"); break; }
            }
        });
    }
    launcherOffBars();
    dock.addWidget("org.mykde.launcher");     // the first tile, like Ubuntu's app grid
    var tasks = dock.addWidget("org.kde.plasma.icontasks");
    tasks.currentConfigGroup = ["General"];
    tasks.writeConfig("launchers", launchers);   // a list: a joined string reads as one broken launcher
    // below the setting's range: Plasma makes an icon task as wide as tall plus its frame's side
    // margins times this; -1 takes them off, so the icons stand closer
    tasks.writeConfig("iconSpacing", -1);
    quietTasks(tasks);

    // the apps at the top, Downloads and the trash at the foot, as on Ubuntu
    dock.addWidget("org.kde.plasma.panelspacer");
    dock.addWidget("org.mykde.separator");

    // Downloads, newest first, as a grid or a list (the buttons in its popup), and the trash: our own
    // widgets, so they take the same tile as the apps
    dock.addWidget("org.mykde.stack");
    dock.addWidget("org.mykde.trash");
    tellLaunchers(dock.height);
    print("added " + dock.id);
}

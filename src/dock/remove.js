// my-kde dock: remove the panel add.js made (and only it)
var n = 0;
panels().forEach(function (p) {
    p.currentConfigGroup = ["General"];
    if (p.readConfig("myKdeDock", "") === "true") { p.remove(); n++; }
});
// the launcher on the top bar goes back to its own square
panels().forEach(function (p) {
    p.widgets("org.mykde.launcher").forEach(function (w) {
        w.currentConfigGroup = ["General"];
        w.writeConfig("dockWidth", 0);
    });
});
print("removed " + n);

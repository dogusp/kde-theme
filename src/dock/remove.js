// my-kde dock: remove the panel add.js made (and only it)
var n = 0;
panels().forEach(function (p) {
    p.currentConfigGroup = ["General"];
    if (p.readConfig("myKdeDock", "") === "true") { p.remove(); n++; }
});
// the launcher goes back to the top bar, where it stood before the dock took it (add.js)
panels().forEach(function (p) {
    p.currentConfigGroup = ["General"];
    var at = p.readConfig("myKdeLauncherAt", "");
    if (at === "" || p.widgets("org.mykde.launcher").length) return;
    var o = String(p.readConfig("AppletOrder", "")).split(";").filter(function (x) { return x !== ""; });
    var l = p.addWidget("org.mykde.launcher");
    o = o.filter(function (x) { return x !== String(l.id); });
    o.splice(Math.min(parseInt(at, 10) || 0, o.length), 0, String(l.id));
    p.currentConfigGroup = ["General"];
    p.writeConfig("myKdeOrder", o.join(";"));   // src/dock/order.sh makes it the AppletOrder
    p.writeConfig("myKdeLauncherAt", "");
});
// the launcher on the top bar goes back to its own square
panels().forEach(function (p) {
    p.widgets("org.mykde.launcher").forEach(function (w) {
        w.currentConfigGroup = ["General"];
        w.writeConfig("dockWidth", 0);
    });
});
print("removed " + n);

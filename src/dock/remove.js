// my-kde dock: remove the panel add.js made (and only it)
var n = 0;
panels().forEach(function (p) {
    p.currentConfigGroup = ["General"];
    if (p.readConfig("myKdeDock", "") === "true") { p.remove(); n++; }
});
print("removed " + n);

// my-kde panel layout: one top bar.
//   left:   launcher, desktop dots, active app
//   middle: clock drawer (date, time, one mark per open app; shelf on hover)
//   right:  system tray
// The two flexible spacers keep the clock drawer centred on the screen.

panels().forEach(function (p) { p.remove(); });

var panel = new Panel("org.kde.panel");
panel.location = "top";
panel.height = {{panel_height}};
panel.hiding = "none";
try { panel.floating = true; } catch (e) {}   // a gap on the left, right and top
try { panel.lengthMode = "fill"; } catch (e) {}

var kickoff = panel.addWidget("org.kde.plasma.kickoff");
kickoff.currentConfigGroup = ["General"];
kickoff.writeConfig("icon", "my-kde-launcher");

panel.addWidget("org.mykde.desktops");
panel.addWidget("org.mykde.activeapp");
panel.addWidget("org.kde.plasma.panelspacer");

var drawer = panel.addWidget("org.mykde.clockdrawer");
drawer.globalShortcut = "Meta+Space";

panel.addWidget("org.kde.plasma.panelspacer");
panel.addWidget("org.kde.plasma.systemtray");   // install.sh puts the bell in its shown items

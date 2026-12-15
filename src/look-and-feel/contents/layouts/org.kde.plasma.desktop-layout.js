// my-kde panel layout: one top bar.
//   left:   launcher, desktop dots | active app
//   middle: clock (date and time; a month calendar on click)
//   right:  usage (CPU, memory, network) | system tray
// The two flexible spacers keep the clock centred on the screen.

panels().forEach(function (p) { p.remove(); });

var panel = new Panel("org.kde.panel");
panel.location = "top";
panel.height = {{panel_height}};
panel.hiding = "none";
try { panel.floating = false; } catch (e) {}  // on the edge (2026-12-15; it floated before)
try { panel.lengthMode = "fill"; } catch (e) {}

// no separator after it (2026-12-16): with the dock the bar and the dock read as one L, the grid
// at its elbow, and a line there cut the grid off as a box of its own
panel.addWidget("org.mykde.launcher");          // opens on Meta too (it provides the launcher menu)
panel.addWidget("org.mykde.desktops");
panel.addWidget("org.mykde.activeapp");
panel.addWidget("org.kde.plasma.panelspacer");

var drawer = panel.addWidget("org.mykde.clockdrawer");
drawer.globalShortcut = "Meta+Space";

panel.addWidget("org.kde.plasma.panelspacer");
panel.addWidget("org.mykde.sysmon");             // CPU, memory and network
panel.addWidget("org.mykde.separator");
panel.addWidget("org.kde.plasma.systemtray");   // install.sh puts the bell in its shown items

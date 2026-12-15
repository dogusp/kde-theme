// my-kde panel layout: one top bar.
//   left:   launcher | desktop dots, active app
//   middle: clock drawer (date, time, one mark per open app; shelf on hover)
//   right:  usage (CPU, memory, network) | system tray
// The two flexible spacers keep the clock drawer centred on the screen.

panels().forEach(function (p) { p.remove(); });

var panel = new Panel("org.kde.panel");
panel.location = "top";
panel.height = {{panel_height}};
panel.hiding = "none";
try { panel.floating = false; } catch (e) {}  // on the edge (2026-12-15; it floated before)
try { panel.lengthMode = "fill"; } catch (e) {}

panel.addWidget("org.mykde.launcher");          // opens on Meta too (it provides the launcher menu)

panel.addWidget("org.mykde.separator");
panel.addWidget("org.mykde.desktops");
panel.addWidget("org.mykde.activeapp");
panel.addWidget("org.kde.plasma.panelspacer");

var drawer = panel.addWidget("org.mykde.clockdrawer");
drawer.globalShortcut = "Meta+Space";

panel.addWidget("org.kde.plasma.panelspacer");
panel.addWidget("org.mykde.sysmon");             // CPU, memory and network
panel.addWidget("org.mykde.separator");
panel.addWidget("org.kde.plasma.systemtray");   // install.sh puts the bell in its shown items

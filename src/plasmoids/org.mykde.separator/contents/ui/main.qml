/*
 * Separator: a short hairline between groups on the bar (the launcher and the
 * desktops; the usage figures and the tray). 18 px in the border colour, like the
 * line before the active app's name, so it groups without drawing attention.
 */
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami
import "Palette.js" as Pal

PlasmoidItem {
    id: root
    preferredRepresentation: fullRepresentation
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    toolTipMainText: ""

    // on a vertical bar (the dock at the left) the line lies across it
    readonly property bool vertical: Plasmoid.formFactor === PlasmaCore.Types.Vertical

    fullRepresentation: Item {
        readonly property real gap: Kirigami.Units.smallSpacing * 2 + 1
        Layout.minimumWidth: root.vertical ? -1 : gap
        Layout.preferredWidth: root.vertical ? -1 : gap
        Layout.maximumWidth: root.vertical ? -1 : gap
        Layout.fillHeight: !root.vertical
        Layout.fillWidth: root.vertical
        Layout.minimumHeight: root.vertical ? gap : -1
        Layout.preferredHeight: root.vertical ? gap : -1
        Layout.maximumHeight: root.vertical ? gap : -1

        Rectangle {
            anchors.centerIn: parent
            width: root.vertical ? 18 : 1
            height: root.vertical ? 1 : 18     // the same line the active app widget draws before its name
            color: Pal.c("border", Kirigami.Theme.backgroundColor)
        }
    }
}

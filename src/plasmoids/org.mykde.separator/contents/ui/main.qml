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

    fullRepresentation: Item {
        Layout.minimumWidth: Kirigami.Units.smallSpacing * 2 + 1
        Layout.preferredWidth: Layout.minimumWidth
        Layout.maximumWidth: Layout.minimumWidth
        Layout.fillHeight: true

        Rectangle {
            anchors.centerIn: parent
            width: 1
            height: 18     // the same line the active app widget draws before its name
            color: Pal.c("border", Kirigami.Theme.backgroundColor)
        }
    }
}

/*
 * DockTile: one item of the dock drawn as the dock's apps are, from the Plasma style's own
 * widgets/tasks frame (a tile; the one hover fill on top under the pointer), with an icon inside
 * the frame's margins. Square, the dock's thickness, so it sits in step with the apps; on a
 * vertical dock (at the left) the same tile stands on its side.
 */
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.ksvg as KSvg
import org.kde.kirigami as Kirigami

MouseArea {
    id: tile
    property alias source: icon.source
    property bool lit: false            // drawn as hovered while its popup is open
    hoverEnabled: true
    acceptedButtons: Qt.LeftButton | Qt.MiddleButton

    // as wide as Plasma makes an app beside it (its height less the frame's side margins: the dock's
    // task manager runs at iconSpacing -1), less the spacing the panel puts between two widgets,
    // which apps inside one task manager do not get; the icon keeps its size and overhangs evenly
    readonly property bool vertical: Plasmoid.formFactor === PlasmaCore.Types.Vertical
    readonly property real side: vertical ? width : height       // the dock's thickness
    readonly property real slot: vertical
        ? side - frame.margins.top - frame.margins.bottom - Kirigami.Units.smallSpacing
        : side - frame.margins.left - frame.margins.right - Kirigami.Units.smallSpacing
    Layout.fillHeight: !vertical
    Layout.fillWidth: vertical
    Layout.preferredWidth: vertical ? -1 : slot
    Layout.minimumWidth: vertical ? -1 : slot
    Layout.maximumWidth: vertical ? -1 : slot
    Layout.preferredHeight: vertical ? slot : -1
    Layout.minimumHeight: vertical ? slot : -1
    Layout.maximumHeight: vertical ? slot : -1

    KSvg.FrameSvgItem {
        id: frame
        anchors.fill: parent
        imagePath: "widgets/tasks"
        prefix: [""]                  // no box round the icon: the icon stands alone, like the apps'
    }
    Kirigami.Icon {
        id: icon
        anchors.centerIn: parent
        anchors.verticalCenterOffset: tile.vertical ? 0 : (frame.margins.top - frame.margins.bottom) / 2
        anchors.horizontalCenterOffset: tile.vertical ? (frame.margins.left - frame.margins.right) / 2 : 0
        // on a vertical dock Plasma's task manager makes a task its frame plus a medium icon tall,
        // so its icons stop at 32 however wide the dock is; ours stop there too (they were 48)
        width: tile.vertical ? Math.min(Kirigami.Units.iconSizes.medium,
                                        Kirigami.Units.iconSizes.roundedIconSize(tile.side - frame.margins.left - frame.margins.right))
                             : tile.side - frame.margins.top - frame.margins.bottom
        height: width
        active: tile.containsMouse || tile.lit
        roundToIconSize: true         // the standard size, as Plasma rounds the apps beside it
    }
}

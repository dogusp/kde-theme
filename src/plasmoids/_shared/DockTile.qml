/*
 * DockTile: one item of the dock drawn as the dock's apps are, from the Plasma style's own
 * widgets/tasks frame (a tile; the one hover fill on top under the pointer), with an icon inside
 * the frame's margins. Square, the dock's height, so it sits in step with the apps.
 */
import QtQuick
import QtQuick.Layouts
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
    readonly property real slot: height - frame.margins.left - frame.margins.right - Kirigami.Units.smallSpacing
    Layout.fillHeight: true
    Layout.preferredWidth: slot
    Layout.minimumWidth: slot
    Layout.maximumWidth: slot

    KSvg.FrameSvgItem {
        id: frame
        anchors.fill: parent
        imagePath: "widgets/tasks"
        prefix: [""]                  // no box round the icon: the icon stands alone, like the apps'
    }
    Kirigami.Icon {
        id: icon
        anchors.centerIn: parent
        anchors.verticalCenterOffset: (frame.margins.top - frame.margins.bottom) / 2
        width: tile.height - frame.margins.top - frame.margins.bottom
        height: width
        active: tile.containsMouse || tile.lit
        roundToIconSize: true         // the standard size, as Plasma rounds the apps beside it
    }
}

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

    Layout.fillHeight: true
    Layout.preferredWidth: height
    Layout.minimumWidth: height
    Layout.maximumWidth: height

    KSvg.FrameSvgItem {
        id: frame
        anchors.fill: parent
        imagePath: "widgets/tasks"
        prefix: [""]                  // no box round the icon: the tile is the icon (large/apps)
    }
    Kirigami.Icon {
        id: icon
        anchors.fill: parent
        anchors.leftMargin: frame.margins.left
        anchors.rightMargin: frame.margins.right
        anchors.topMargin: frame.margins.top
        anchors.bottomMargin: frame.margins.bottom
        active: tile.containsMouse || tile.lit
        roundToIconSize: true         // the standard size, as Plasma rounds the apps beside it
    }
}

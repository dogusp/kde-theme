/*
    my-kde splash: the launcher mark on the panel colour, and a thin line that fills as the session
    starts. No spinner: the line is the progress, nothing moves for attention.
*/

import QtQuick
import org.kde.kirigami as Kirigami

Rectangle {
    id: root
    color: "{{bg0}}"

    // set by ksplashqml: 1 (shown) ... 6 (desktop ready); the session ends the splash itself
    property int stage

    readonly property real markSize: Kirigami.Units.gridUnit * 6
    readonly property real s: markSize / 24          // the mark is drawn on the icon's 24px grid
    readonly property real stroke: 1.0               // lighter than the icon's 1.75: it is drawn large

    onStageChanged: {
        if (stage == 2) {
            fadeIn.running = true;
        }
    }

    Item {
        id: content
        anchors.fill: parent
        opacity: 0

        // the launcher icon's 2x2 mark: four outlined squares, the diagonal pair tinted
        Item {
            id: mark
            width: root.markSize
            height: root.markSize
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -root.markSize / 4

            Repeater {
                model: [[4, 4, true], [13.5, 4, false], [4, 13.5, false], [13.5, 13.5, true]]
                Rectangle {
                    // centred on the icon's path like an SVG stroke (a QML border is drawn inside)
                    x: (modelData[0] - root.stroke / 2) * root.s
                    y: (modelData[1] - root.stroke / 2) * root.s
                    width: (6.5 + root.stroke) * root.s
                    height: (6.5 + root.stroke) * root.s
                    radius: (0.5 + root.stroke / 2) * root.s
                    color: "transparent"
                    border.color: "{{fg}}"
                    border.width: Math.max(1, Math.round(root.stroke * root.s))
                    antialiasing: true

                    Rectangle {                     // duotone fill, under the outline
                        anchors.fill: parent
                        z: -1
                        visible: modelData[2]
                        radius: parent.radius
                        color: "{{accent}}"
                        opacity: 0.30
                    }
                }
            }
        }

        // progress: a 2px line under the mark, accent over a quiet track
        Rectangle {
            id: track
            width: root.markSize * 2
            height: 2
            radius: 1
            color: "{{border}}"
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: mark.bottom
            anchors.topMargin: root.markSize * 0.6

            Rectangle {
                height: parent.height
                radius: 1
                color: "{{accent}}"
                width: parent.width * Math.min(1, Math.max(0, root.stage - 1) / 5)
                Behavior on width {
                    NumberAnimation { duration: Kirigami.Units.longDuration; easing.type: Easing.OutCubic }
                }
            }
        }
    }

    OpacityAnimator {
        id: fadeIn
        running: false
        target: content
        from: 0
        to: 1
        duration: Kirigami.Units.longDuration * 2
        easing.type: Easing.InOutQuad
    }
}

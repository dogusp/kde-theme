// The cursor set as built, large, on a dark and a light tile each, animated ones running.
// Build first (python3 tools/build.py cursors), then:
//
//   /usr/lib64/qt6/bin/qml tools/preview/cursors.qml

import QtQuick
import QtQuick.Controls as QQC2
import org.kde.kirigami as Kirigami

QQC2.ApplicationWindow {
    id: root
    width: 1500
    height: 600
    visible: true
    title: "my-kde: cursors"

    readonly property url base: Qt.resolvedUrl("../../build/cursors/my-kde-cursors/cursors_scalable/")
    readonly property var names: [
        "default", "pointer", "openhand", "closedhand", "text", "vertical-text", "help", "copy",
        "alias", "context-menu", "no-drop", "not-allowed", "crosshair", "cell", "size_hor",
        "size_ver", "size_fdiag", "size_bdiag", "col-resize", "row-resize", "fleur", "zoom-in",
        "zoom-out", "wait", "progress"
    ]
    readonly property var animated: ({ "wait": 24, "progress": 24 })

    // advances every animated cursor at the delay the build writes (50 ms)
    property int frame: 0
    Timer { interval: 50; running: true; repeat: true; onTriggered: root.frame = (root.frame + 1) % 24 }

    Flow {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 14

        Repeater {
            model: root.names

            Column {
                required property string modelData
                required property int index
                spacing: 4

                Rectangle {
                    width: 96
                    height: 96
                    radius: Kirigami.Units.cornerRadius
                    // alternate tiles: the cursor has to read on dark views and on light documents
                    color: index % 2 ? Kirigami.Theme.backgroundColor : Kirigami.Theme.textColor
                    Image {
                        anchors.centerIn: parent
                        width: 64
                        height: 64
                        sourceSize: Qt.size(64, 64)
                        source: {
                            const n = modelData
                            if (root.animated[n] === undefined)
                                return root.base + n + "/" + n + ".svg"
                            return root.base + n + "/" + n + "-" + String(root.frame + 1).padStart(2, "0") + ".svg"
                        }
                    }
                }
                QQC2.Label {
                    text: modelData
                    width: 96
                    elide: Text.ElideRight
                    opacity: 0.7
                }
            }
        }
    }
}

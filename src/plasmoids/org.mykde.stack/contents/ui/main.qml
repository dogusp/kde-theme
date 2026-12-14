/*
 * Folder Stack: a folder on the dock, Downloads by default, like the macOS dock's stacks.
 *
 * On the dock it is a tile like the apps beside it (DockTile, the Plasma style's own task frame).
 * Click: a popup with the folder's newest files first, as a grid (pictures shown as themselves) or
 * a list with size and date; the two buttons in its header switch, and the choice is remembered.
 * A file opens in its default application; the folder button opens the folder in the file manager.
 * Plasma's Folder View did the same, but on the dock it could not take the tile, and the grid/list
 * switch was buried in its settings.
 */
import QtQuick
import QtQuick.Layouts
import QtCore
import Qt.labs.folderlistmodel
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.plasma.extras as PlasmaExtras
import org.kde.kirigami as Kirigami
import "FileIcon.js" as FileIcon
import "Palette.js" as Pal

PlasmoidItem {
    id: root

    readonly property url folder: Plasmoid.configuration.folder !== ""
        ? Plasmoid.configuration.folder : StandardPaths.writableLocation(StandardPaths.DownloadLocation)
    readonly property string folderName: decodeURIComponent(folder.toString().replace(/\/+$/, "").split("/").pop())
    readonly property bool list: Plasmoid.configuration.listView

    preferredRepresentation: compactRepresentation
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    Plasmoid.constraintHints: Plasmoid.CanFillArea   // the whole height of the dock, as the apps get
    // nothing to set in a dialog (Downloads' grid or list is in its popup): no empty Configure entry
    Component.onCompleted: Plasmoid.removeInternalAction("configure")
    Plasmoid.icon: "folder-download"
    toolTipMainText: folderName
    toolTipSubText: files.count === 0 ? i18n("Empty") : i18np("%1 item", "%1 items", files.count)

    FolderListModel {
        id: files
        folder: root.folder
        sortField: FolderListModel.Time      // newest first
        showDirsFirst: false
        showDotAndDotDot: false
        showHidden: false
    }

    function open(url) { Qt.openUrlExternally(url); root.expanded = false; }
    function when(date) {
        const d = new Date(date), now = new Date();
        return d.toDateString() === now.toDateString() ? Qt.formatTime(d, "HH:mm") : Qt.formatDate(d, "d MMM");
    }
    function size(bytes) {
        const u = ["B", "KB", "MB", "GB"];
        let i = 0, n = bytes;
        while (n >= 1000 && i < u.length - 1) { n /= 1000; i++; }
        return (i === 0 ? n : n.toFixed(n < 10 ? 1 : 0)) + " " + u[i];
    }

    compactRepresentation: DockTile {
        source: "my-kde-dock-downloads"   // the dock's own tile (large/apps); folders stay Breeze's
        lit: root.expanded
        onClicked: mouse => {
            if (mouse.button === Qt.MiddleButton) root.open(root.folder);
            else root.expanded = !root.expanded;
        }
    }

    fullRepresentation: ColumnLayout {
        Layout.preferredWidth: Kirigami.Units.gridUnit * 24
        Layout.preferredHeight: Kirigami.Units.gridUnit * 24
        spacing: Kirigami.Units.smallSpacing

        RowLayout {
            Layout.fillWidth: true
            Layout.leftMargin: Kirigami.Units.smallSpacing
            PlasmaExtras.Heading {
                Layout.fillWidth: true
                level: 4
                text: root.folderName
                elide: Text.ElideRight
            }
            PC3.ToolButton {
                icon.name: "view-list-icons"
                checkable: true
                checked: !root.list
                display: PC3.AbstractButton.IconOnly
                text: i18n("Grid")
                onClicked: Plasmoid.configuration.listView = false
                PC3.ToolTip.text: text
                PC3.ToolTip.visible: hovered
            }
            PC3.ToolButton {
                icon.name: "view-list-details"
                checkable: true
                checked: root.list
                display: PC3.AbstractButton.IconOnly
                text: i18n("List")
                onClicked: Plasmoid.configuration.listView = true
                PC3.ToolTip.text: text
                PC3.ToolTip.visible: hovered
            }
            PC3.ToolButton {
                icon.name: "document-open-folder"
                display: PC3.AbstractButton.IconOnly
                text: i18n("Open in File Manager")
                onClicked: root.open(root.folder)
                PC3.ToolTip.text: text
                PC3.ToolTip.visible: hovered
            }
        }

        // one scroll view each: a ScrollView manages only its first view
        PC3.ScrollView {
            Layout.fillWidth: true
            Layout.fillHeight: true
            visible: !root.list

            GridView {
                id: grid
                model: root.list ? null : files
                clip: true
                cellWidth: Math.floor(width / Math.max(1, Math.floor(width / (Kirigami.Units.gridUnit * 5.5))))
                cellHeight: Kirigami.Units.gridUnit * 6
                delegate: MouseArea {
                    id: cell
                    required property url fileUrl
                    required property string fileName
                    required property string fileSuffix
                    required property bool fileIsDir
                    width: grid.cellWidth
                    height: grid.cellHeight
                    hoverEnabled: true
                    onClicked: root.open(fileUrl)

                    Rectangle {
                        anchors.fill: parent
                        anchors.margins: 2
                        radius: Kirigami.Units.cornerRadius
                        color: Kirigami.Theme.textColor
                        opacity: cell.containsMouse ? Pal.state.hover : 0
                    }
                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: Kirigami.Units.smallSpacing
                        spacing: Kirigami.Units.smallSpacing
                        Item {
                            Layout.alignment: Qt.AlignHCenter
                            Layout.preferredWidth: Kirigami.Units.iconSizes.large
                            Layout.preferredHeight: Kirigami.Units.iconSizes.large
                            Image {
                                id: thumb
                                anchors.fill: parent
                                visible: status === Image.Ready
                                source: FileIcon.isImage(cell.fileSuffix) ? cell.fileUrl : ""
                                sourceSize: Qt.size(width * 2, height * 2)
                                fillMode: Image.PreserveAspectFit
                                asynchronous: true
                            }
                            Kirigami.Icon {
                                anchors.fill: parent
                                visible: !thumb.visible
                                source: FileIcon.forFile(cell.fileName, cell.fileIsDir)
                            }
                        }
                        PC3.Label {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            text: cell.fileName
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignTop
                            wrapMode: Text.Wrap
                            maximumLineCount: 2
                            elide: Text.ElideMiddle
                            font: Kirigami.Theme.smallFont
                        }
                    }
                }
            }
        }

        PC3.ScrollView {
            Layout.fillWidth: true
            Layout.fillHeight: true
            visible: root.list

            ListView {
                id: rows
                model: root.list ? files : null
                clip: true
                delegate: MouseArea {
                    id: row
                    required property url fileUrl
                    required property string fileName
                    required property string fileSuffix
                    required property bool fileIsDir
                    required property var fileModified
                    required property var fileSize
                    width: rows.width
                    height: Kirigami.Units.gridUnit * 1.8
                    hoverEnabled: true
                    onClicked: root.open(fileUrl)

                    Rectangle {
                        anchors.fill: parent
                        radius: Kirigami.Units.cornerRadius
                        color: Kirigami.Theme.textColor
                        opacity: row.containsMouse ? Pal.state.hover : 0
                    }
                    RowLayout {
                        anchors.fill: parent
                        anchors.leftMargin: Kirigami.Units.smallSpacing
                        anchors.rightMargin: Kirigami.Units.smallSpacing
                        spacing: Kirigami.Units.smallSpacing * 2
                        Kirigami.Icon {
                            Layout.preferredWidth: Kirigami.Units.iconSizes.smallMedium
                            Layout.preferredHeight: Kirigami.Units.iconSizes.smallMedium
                            source: FileIcon.forFile(row.fileName, row.fileIsDir)
                        }
                        PC3.Label {
                            Layout.fillWidth: true
                            text: row.fileName
                            elide: Text.ElideMiddle
                        }
                        PC3.Label {
                            text: row.fileIsDir ? "" : root.size(row.fileSize)
                            color: Pal.c("muted", Kirigami.Theme.backgroundColor)
                            font.family: "{{mono_font}}"
                            font.pointSize: Kirigami.Theme.smallFont.pointSize
                        }
                        PC3.Label {
                            Layout.preferredWidth: Kirigami.Units.gridUnit * 3
                            horizontalAlignment: Text.AlignRight
                            text: root.when(row.fileModified)
                            color: Pal.c("muted", Kirigami.Theme.backgroundColor)
                            font.family: "{{mono_font}}"
                            font.pointSize: Kirigami.Theme.smallFont.pointSize
                        }
                    }
                }
            }
        }

        PlasmaExtras.PlaceholderMessage {
            visible: files.count === 0
            Layout.alignment: Qt.AlignCenter
            iconName: "folder-download"
            text: i18n("Nothing here yet")
        }
    }
}

/*
 * Dock Trash: the trash on the dock, a tile like the apps beside it (DockTile).
 *
 * Click opens the trash in the file manager. Its menu (right-click) empties it, after a question in
 * a small popup: emptying cannot be undone. The icon shows whether anything is in it. Plasma's own
 * trash widget does the same, but on the dock it could not take the tile.
 */
import QtQuick
import QtQuick.Layouts
import QtCore
import Qt.labs.folderlistmodel
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.plasma.extras as PlasmaExtras
import org.kde.plasma.plasma5support as P5Support
import org.kde.kirigami as Kirigami

PlasmoidItem {
    id: root

    readonly property int count: trashed.count
    preferredRepresentation: compactRepresentation
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    Plasmoid.constraintHints: Plasmoid.CanFillArea   // the whole height of the dock, as the apps get
    // nothing to set in a dialog (Downloads' grid or list is in its popup): no empty Configure entry
    Component.onCompleted: Plasmoid.removeInternalAction("configure")
    Plasmoid.icon: count > 0 ? "user-trash-full" : "user-trash"
    toolTipMainText: i18n("Trash")
    toolTipSubText: count === 0 ? i18n("Empty") : i18np("%1 item", "%1 items", count)

    // what is in the trash: its files folder (the home trash; other drives keep their own)
    FolderListModel {
        id: trashed
        folder: StandardPaths.writableLocation(StandardPaths.GenericDataLocation) + "/Trash/files"
        showDirs: true
        showHidden: true
        showDotAndDotDot: false
    }

    P5Support.DataSource {
        id: exec
        engine: "executable"
        onNewData: sourceName => disconnectSource(sourceName)
    }
    function openTrash() { exec.connectSource("kioclient exec trash:/"); }

    Plasmoid.contextualActions: [
        PlasmaCore.Action {
            text: i18n("Open")
            icon.name: "document-open"
            onTriggered: root.openTrash()
        },
        PlasmaCore.Action {
            text: i18n("Empty Trash…")
            icon.name: "trash-empty"
            enabled: root.count > 0
            onTriggered: root.expanded = true
        }
    ]

    compactRepresentation: DockTile {
        source: root.count > 0 ? "user-trash-full" : "user-trash"   // Yaru's trash
        lit: root.expanded
        onClicked: root.openTrash()
    }

    fullRepresentation: ColumnLayout {
        Layout.preferredWidth: Kirigami.Units.gridUnit * 16
        spacing: Kirigami.Units.largeSpacing

        // the launcher's content line, smallSpacing in from the popup's edge (docs/DESIGN.md, Alignment)
        PlasmaExtras.Heading {
            Layout.fillWidth: true
            Layout.leftMargin: Kirigami.Units.smallSpacing
            Layout.rightMargin: Kirigami.Units.smallSpacing
            level: 4
            text: i18n("Empty the trash?")
        }
        PC3.Label {
            Layout.fillWidth: true
            Layout.leftMargin: Kirigami.Units.smallSpacing
            Layout.rightMargin: Kirigami.Units.smallSpacing
            wrapMode: Text.Wrap
            text: i18np("%1 item will be deleted for good.", "%1 items will be deleted for good.", root.count)
        }
        RowLayout {
            Layout.alignment: Qt.AlignRight
            Layout.rightMargin: Kirigami.Units.smallSpacing
            PC3.Button {
                text: i18n("Cancel")
                onClicked: root.expanded = false
            }
            PC3.Button {
                text: i18n("Empty Trash")
                icon.name: "trash-empty"
                onClicked: { exec.connectSource("ktrash6 --empty"); root.expanded = false; }
            }
        }
    }
}

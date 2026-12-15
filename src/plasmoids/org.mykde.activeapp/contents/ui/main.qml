/*
 * Active App: the icon and the name of the app you are in, nothing else.
 *
 * The active window is found through one delegate per task reading its own
 * roles. Never hand TasksModel.activeTask (or any stored index) to data():
 * while the panel is being built that index can be stale, and the proxy model
 * dereferences it and crashes plasmashell.
 */
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.kirigami as Kirigami
import "Palette.js" as Pal
import org.kde.taskmanager as TaskManager

PlasmoidItem {
    id: root
    preferredRepresentation: fullRepresentation
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    toolTipMainText: ""

    property string appName: ""
    property string appId: ""
    property var appIcon: null        // the app's own icon, from the icon theme
    property var owner: null          // the delegate currently reporting itself active
    readonly property bool hasActive: owner !== null

    TaskManager.VirtualDesktopInfo { id: vdi }
    TaskManager.ActivityInfo { id: activityInfo }
    TaskManager.TasksModel {
        id: tasksModel
        groupMode: TaskManager.TasksModel.GroupDisabled
        filterByVirtualDesktop: true
        virtualDesktop: vdi.currentDesktop
        filterByActivity: true
        activity: activityInfo.currentActivity
    }

    Instantiator {
        model: tasksModel
        delegate: QtObject {
            required property var model
            readonly property bool isActive: model.IsActive === true && model.IsWindow === true
            readonly property string name: model.AppName || model.display || ""
            readonly property string appId: model.AppId || ""
            readonly property var icon: model.decoration

            // Losing focus does not clear the label: opening a panel popup moves focus to the
            // shell for a moment, and the bar must not jump. The label goes when this window
            // closes or another one becomes active.
            function report() {
                if (isActive) {
                    root.owner = this;
                    root.appName = name;
                    root.appId = appId;
                    root.appIcon = icon;
                }
            }
            onIsActiveChanged: report()
            onNameChanged: if (root.owner === this) root.appName = name
            onAppIdChanged: if (root.owner === this) root.appId = appId
            Component.onCompleted: report()
            Component.onDestruction: if (root.owner === this) root.owner = null
        }
    }

    // A thin rule after the desktop dots, then the app's icon and name.
    fullRepresentation: RowLayout {
        spacing: 0
        Layout.minimumWidth: root.hasActive ? implicitWidth : 0
        Layout.preferredWidth: Layout.minimumWidth
        Layout.maximumWidth: Kirigami.Units.gridUnit * 17
        Layout.fillHeight: true
        visible: root.hasActive

        // as far from the dots as from the icon: the dots' own side room (8 + their 2 px hit
        // margin) and the panel's 4 px spacing make 14 before it, so 4 here; after it 16 and the
        // icon's own inset (2026-12-15: it was 20 before the line and 13 after)
        Hairline {
            Layout.leftMargin: 4
            Layout.rightMargin: 16
            Layout.alignment: Qt.AlignVCenter
            color: Pal.c("border", Kirigami.Theme.backgroundColor)
        }
        Kirigami.Icon {
            Layout.alignment: Qt.AlignVCenter
            Layout.preferredWidth: 18
            Layout.preferredHeight: 18
            source: root.appIcon
        }
        PC3.Label {
            Layout.leftMargin: 8
            Layout.rightMargin: 6
            Layout.maximumWidth: Kirigami.Units.gridUnit * 14
            text: root.appName
            font.weight: Font.DemiBold
            elide: Text.ElideRight
        }
    }
}

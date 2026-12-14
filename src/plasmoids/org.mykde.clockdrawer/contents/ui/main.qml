/*
 * Clock Drawer: the center of the my-kde top bar.
 *
 * At rest: date and time, with one small mark per open app underneath
 * (the long accent one is the app you are in). Rest the pointer on it for
 * hoverDelay ms or press its global shortcut, and a shelf of the apps on
 * this desktop drops down; click it and the shelf comes with a month
 * calendar. The shelf has one tile per window, so two Dolphins are two
 * tiles, each captioned with its title; click one (or use arrows + Enter)
 * to switch to it.
 */
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.kirigami as Kirigami
import "Palette.js" as Pal
import org.kde.taskmanager as TaskManager
import org.kde.plasma.workspace.calendar as PlasmaCalendar

PlasmoidItem {
    id: root

    preferredRepresentation: compactRepresentation
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    toolTipMainText: ""
    toolTipSubText: ""

    property date now: new Date()
    property bool openedByHover: false
    property bool showCalendar: false
    property bool compactHovered: false
    property bool shelfHovered: false
    // The app you were in. Opening the drawer moves focus to the shell for a moment and no
    // window is active then, so the marks and the shelf follow the last active app instead.
    property string lastActiveApp: ""
    property string lastActiveWindow: ""
    function isCurrentApp(m) {
        return m.IsLauncher !== true && (m.IsActive === true || (m.AppId || "") === lastActiveApp && lastActiveApp !== "");
    }
    function windowKey(m) { return JSON.stringify(m.WinIdList || []); }
    function isCurrentWindow(m) {
        return m.IsLauncher !== true && (m.IsActive === true || windowKey(m) === lastActiveWindow && lastActiveWindow !== "[]");
    }

    Timer {
        interval: 1000
        running: true
        repeat: true
        triggeredOnStart: true
        onTriggered: root.now = new Date()
    }

    TaskManager.VirtualDesktopInfo { id: virtualDesktopInfo }
    TaskManager.ActivityInfo { id: activityInfo }

    TaskManager.TasksModel {
        id: tasksModel
        sortMode: TaskManager.TasksModel.SortManual
        groupMode: TaskManager.TasksModel.GroupApplications
        groupInline: false
        separateLaunchers: false
        launchInPlace: true
        hideActivatedLaunchers: true
        filterByVirtualDesktop: true
        virtualDesktop: virtualDesktopInfo.currentDesktop
        filterByActivity: true
        activity: activityInfo.currentActivity
        filterNotMinimized: false
        launcherList: Plasmoid.configuration.launchers
        onLauncherListChanged: Plasmoid.configuration.launchers = launcherList
    }

    // The shelf's own model: the same tasks, one per window. Grouped, an app with several windows was
    // one tile and a click could not say which window (2026-12-14, two Dolphins). The marks under
    // the clock stay one per app (tasksModel). It reads the pinned list; tasksModel writes it.
    TaskManager.TasksModel {
        id: windowsModel
        sortMode: TaskManager.TasksModel.SortManual
        // grouped by app but inline: every window its own row, an app's windows side by side
        groupMode: TaskManager.TasksModel.GroupApplications
        groupInline: true
        separateLaunchers: false
        launchInPlace: true
        hideActivatedLaunchers: true
        filterByVirtualDesktop: true
        virtualDesktop: virtualDesktopInfo.currentDesktop
        filterByActivity: true
        activity: activityInfo.currentActivity
        filterNotMinimized: false
        launcherList: Plasmoid.configuration.launchers
    }

    Instantiator {
        model: windowsModel
        delegate: QtObject {
            required property var model
            readonly property bool active: model.IsActive === true
            function remember() { root.lastActiveApp = model.AppId || ""; root.lastActiveWindow = root.windowKey(model); }
            onActiveChanged: if (active) remember()
            Component.onCompleted: if (active) remember()
        }
    }

    function activate(row, isLauncher) {
        const idx = windowsModel.makeModelIndex(row);
        if (isLauncher) {
            windowsModel.requestNewInstance(idx);
        } else {
            windowsModel.requestActivate(idx);
        }
        root.expanded = false;
    }

    Timer {
        id: openTimer
        interval: Plasmoid.configuration.hoverDelay
        onTriggered: {
            if (root.compactHovered && !root.expanded) {
                root.openedByHover = true;
                root.showCalendar = false;
                root.expanded = true;
            }
        }
    }
    Timer {
        id: closeTimer
        interval: 350
        onTriggered: {
            if (root.openedByHover && !root.compactHovered && !root.shelfHovered) {
                root.expanded = false;
            }
        }
    }
    onExpandedChanged: if (!root.expanded) { root.openedByHover = false; root.showCalendar = false; }
    // the global shortcut toggles expanded directly: shelf only
    Plasmoid.onActivated: showCalendar = false

    // ---------------------------------------------------------------- bar
    compactRepresentation: MouseArea {
        id: compact
        hoverEnabled: true
        acceptedButtons: Qt.LeftButton | Qt.MiddleButton
        Layout.minimumWidth: Math.max(timeLabel.implicitWidth, marks.implicitWidth) + 28
        Layout.preferredWidth: Layout.minimumWidth
        Layout.fillHeight: true

        onContainsMouseChanged: {
            root.compactHovered = containsMouse;
            if (containsMouse) {
                closeTimer.stop();
                openTimer.restart();
            } else {
                openTimer.stop();
                closeTimer.restart();
            }
        }
        // Read the state at press time: by the time of the click the popup may already have
        // closed itself on focus loss, and the click would reopen it.
        property bool wasExpanded: false
        property bool wasCalendar: false
        onPressed: { wasExpanded = root.expanded; wasCalendar = root.showCalendar; }
        onClicked: mouse => {
            openTimer.stop();
            root.openedByHover = false;
            if (wasExpanded && wasCalendar) {
                root.expanded = false;          // full drawer open: close it
            } else {
                root.showCalendar = true;       // closed, or shelf from hovering: show it all
                root.expanded = true;
            }
        }

        // A quiet pill that is always there: the clock reads as one object, not loose text.
        Rectangle {
            anchors.fill: parent
            radius: {{radius_control}}
            color: Kirigami.Theme.textColor
            opacity: compact.containsMouse || root.expanded ? 0.05 + Pal.state.hover : 0.05
            Behavior on opacity { NumberAnimation { duration: Kirigami.Units.shortDuration } }
        }

        // The time always sits in the exact middle of the pill. The window marks do not take
        // part in the layout: they rest on the pill's lower edge, like a status line under it,
        // so opening or closing a window never moves the text.
        PC3.Label {
            id: timeLabel
            anchors.centerIn: parent
            textFormat: Text.StyledText
            text: (Plasmoid.configuration.showDate
                   ? Qt.locale().toString(root.now, "ddd d MMM")
                     + " <font color=\"" + Pal.c("muted", Kirigami.Theme.backgroundColor) + "\">\u00b7</font> " : "")
                  + Qt.locale().toString(root.now, "HH:mm")
            font.weight: Font.Medium
            font.features: { "tnum": 1 }
        }

        Row {
            id: marks
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 3
            spacing: 4
            Repeater {
                model: tasksModel
                delegate: Rectangle {
                    required property var model
                    visible: !model.IsLauncher
                    readonly property bool current: root.isCurrentApp(model)
                    width: current ? 12 : 3
                    height: 2
                    radius: 1
                    color: current ? Kirigami.Theme.focusColor : Pal.c("muted", Kirigami.Theme.backgroundColor)
                    opacity: current ? 1 : 0.7
                    Behavior on width { NumberAnimation { duration: Kirigami.Units.shortDuration } }
                }
            }
        }
    }

    // -------------------------------------------------------------- shelf
    fullRepresentation: FocusScope {
        id: shelf
        Layout.minimumWidth: Math.max(shelfRow.implicitWidth, caption.implicitWidth,
                                      root.showCalendar ? monthView.Layout.preferredWidth : 0)
        Layout.minimumHeight: shelfColumn.implicitHeight
        Layout.preferredWidth: Layout.minimumWidth
        Layout.preferredHeight: Layout.minimumHeight
        Layout.maximumWidth: Layout.minimumWidth
        Layout.maximumHeight: Layout.minimumHeight
        focus: true

        property int current: -1
        property string captionText: ""

        HoverHandler {
            onHoveredChanged: {
                root.shelfHovered = hovered;
                if (hovered) closeTimer.stop(); else closeTimer.restart();
            }
        }

        Connections {
            target: root
            function onExpandedChanged() {
                if (root.expanded) {
                    monthView.resetToToday();       // not the day the popup was first built
                    shelf.current = -1;
                    shelf.captionText = "";
                    shelf.selectActive();
                    shelf.forceActiveFocus();
                }
            }
        }

        signal selectActive()
        signal activateCurrent()

        Keys.onLeftPressed: current = Math.max(0, current - 1)
        Keys.onRightPressed: current = Math.min(windowsModel.count - 1, current + 1)
        Keys.onReturnPressed: shelf.activateCurrent()
        Keys.onEnterPressed: shelf.activateCurrent()
        Keys.onEscapePressed: root.expanded = false

        ColumnLayout {
            id: shelfColumn
            anchors.centerIn: parent
            spacing: 8

            Row {
                id: shelfRow
                Layout.alignment: Qt.AlignHCenter
                spacing: 4

                Repeater {
                    model: windowsModel
                    delegate: MouseArea {
                        id: slot
                        required property var model
                        required property int index
                        readonly property bool isLauncher: model.IsLauncher === true
                        readonly property bool isCurrent: shelf.current === index
                        readonly property bool isApp: root.isCurrentWindow(model)
                        readonly property string caption: {
                            const app = model.AppName || "";
                            let title = model.display || "";
                            for (const sep of [" — ", " - ", " – "]) {
                                if (app && title.endsWith(sep + app)) title = title.slice(0, -(sep + app).length);
                            }
                            const esc = t => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
                            if (!app) return esc(title);
                            if (isLauncher || !title || title === app) return esc(app);
                            return esc(app) + " <font color=\"" + Pal.c("faint", Kirigami.Theme.backgroundColor) + "\">\u00b7 " + esc(title) + "</font>";
                        }
                        function showCaption() { if (isCurrent) shelf.captionText = caption; }
                        onIsCurrentChanged: showCaption()
                        onCaptionChanged: showCaption()
                        width: 44
                        height: 40
                        hoverEnabled: true
                        acceptedButtons: Qt.LeftButton | Qt.MiddleButton
                        onEntered: shelf.current = index
                        Connections {
                            target: shelf
                            function onSelectActive() { if (slot.isApp) shelf.current = slot.index; }
                            function onActivateCurrent() { if (slot.isCurrent) root.activate(slot.index, slot.isLauncher); }
                        }
                        onClicked: mouse => {
                            if (mouse.button === Qt.MiddleButton) {
                                windowsModel.requestNewInstance(windowsModel.makeModelIndex(index));
                                root.expanded = false;
                            } else {
                                root.activate(index, slot.isLauncher);
                            }
                        }

                        // active app: selection tint; pointed at: a faint lift
                        Rectangle {
                            anchors.fill: parent
                            radius: {{radius_control}}
                            color: slot.isApp ? Kirigami.Theme.highlightColor
                                 : Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, Pal.state.hover)
                            opacity: slot.isApp ? 0.55 : (slot.isCurrent ? 1 : 0)
                        }
                        // keyboard focus on a tile that is not the active one
                        Rectangle {
                            anchors.fill: parent
                            radius: {{radius_control}}
                            color: "transparent"
                            visible: slot.isCurrent && shelf.activeFocus && !slot.containsMouse && !slot.isApp
                            border.width: 1
                            border.color: Qt.rgba(Kirigami.Theme.focusColor.r, Kirigami.Theme.focusColor.g, Kirigami.Theme.focusColor.b, 0.5)
                        }

                        Kirigami.Icon {
                            anchors.centerIn: parent
                            width: 20
                            height: 20
                            source: slot.model.decoration   // the app's own icon, from the icon theme
                        }

                        // running: a short faint bar; active: a longer accent one; pinned only: none
                        Rectangle {
                            visible: !slot.isLauncher
                            anchors.horizontalCenter: parent.horizontalCenter
                            anchors.bottom: parent.bottom
                            anchors.bottomMargin: 2
                            width: slot.isApp ? 16 : 6
                            height: 2
                            radius: 1
                            color: slot.isApp ? Kirigami.Theme.focusColor : Pal.c("faint", Kirigami.Theme.backgroundColor)
                        }
                    }
                }
            }

            PC3.Label {
                id: caption
                Layout.alignment: Qt.AlignHCenter
                Layout.maximumWidth: Kirigami.Units.gridUnit * 24
                elide: Text.ElideRight
                textFormat: Text.StyledText
                font: Kirigami.Theme.smallFont
                color: Pal.c("muted", Kirigami.Theme.backgroundColor)
                text: shelf.captionText || " "
            }

            Rectangle {
                visible: root.showCalendar
                Layout.fillWidth: true
                Layout.topMargin: Kirigami.Units.smallSpacing
                implicitHeight: 1
                color: Kirigami.Theme.textColor
                opacity: 0.08
            }

            PlasmaCalendar.MonthView {
                id: monthView
                visible: root.showCalendar
                Layout.preferredWidth: Kirigami.Units.gridUnit * 19
                Layout.preferredHeight: Kirigami.Units.gridUnit * 18
                Layout.alignment: Qt.AlignHCenter
                today: root.now
                showWeekNumbers: false
                borderOpacity: 0.25
            }
        }
    }
}

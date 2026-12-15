/*
 * Clock: the center of the my-kde top bar.
 *
 * Date and time in a quiet pill, nothing else (2026-12-15: open apps live in
 * the dock, so the marks under the time and the shelf of windows went).
 * Click it, or press its global shortcut, for a month calendar.
 * The id stays org.mykde.clockdrawer so existing bars keep their clock.
 */
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.kirigami as Kirigami
import "Palette.js" as Pal
import org.kde.plasma.workspace.calendar as PlasmaCalendar

PlasmoidItem {
    id: root

    preferredRepresentation: compactRepresentation
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    toolTipMainText: ""
    toolTipSubText: ""

    property date now: new Date()

    Timer {
        interval: 1000
        running: true
        repeat: true
        triggeredOnStart: true
        onTriggered: root.now = new Date()
    }

    // ---------------------------------------------------------------- bar
    compactRepresentation: MouseArea {
        id: compact
        hoverEnabled: true
        Layout.minimumWidth: timeLabel.implicitWidth + 28
        Layout.preferredWidth: Layout.minimumWidth
        Layout.fillHeight: true

        // Read the state at press time: by the time of the click the popup may already have
        // closed itself on focus loss, and the click would reopen it.
        property bool wasExpanded: false
        onPressed: wasExpanded = root.expanded
        onClicked: root.expanded = !wasExpanded

        // A quiet pill that is always there: the clock reads as one object, not loose text.
        Rectangle {
            anchors.fill: parent
            radius: {{radius_control}}
            color: Kirigami.Theme.textColor
            opacity: compact.containsMouse || root.expanded ? 0.05 + Pal.state.hover : 0.05
            Behavior on opacity { NumberAnimation { duration: Kirigami.Units.shortDuration } }
        }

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
    }

    // ----------------------------------------------------------- calendar
    fullRepresentation: FocusScope {
        id: drawer
        Layout.minimumWidth: monthView.Layout.preferredWidth
        Layout.minimumHeight: monthView.Layout.preferredHeight
        Layout.preferredWidth: Layout.minimumWidth
        Layout.preferredHeight: Layout.minimumHeight
        Layout.maximumWidth: Layout.minimumWidth
        Layout.maximumHeight: Layout.minimumHeight
        focus: true

        Connections {
            target: root
            function onExpandedChanged() {
                if (root.expanded) {
                    monthView.resetToToday();       // not the day the popup was first built
                    drawer.forceActiveFocus();
                }
            }
        }
        Keys.onEscapePressed: root.expanded = false

        PlasmaCalendar.MonthView {
            id: monthView
            anchors.fill: parent
            Layout.preferredWidth: Kirigami.Units.gridUnit * 19
            Layout.preferredHeight: Kirigami.Units.gridUnit * 18
            today: root.now
            showWeekNumbers: false
            borderOpacity: 0.25
        }
    }
}

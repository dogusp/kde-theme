// Every Qt Quick control the application style draws, in one window, so a change to
// src/union/ can be judged at a glance. Run it with the Union style (see README, "Development"):
//
//   QT_QUICK_CONTROLS_STYLE=org.kde.union /usr/lib64/qt6/bin/qml tools/preview/controls.qml
//
// Union reads its CSS when an application starts: close and reopen this window after an install.

import QtQuick
import QtQuick.Controls as QQC2
import QtQuick.Layouts
import org.kde.kirigami as Kirigami

QQC2.ApplicationWindow {
    width: 1000
    height: 640
    visible: true
    title: "my-kde: controls"

    header: QQC2.ToolBar {
        RowLayout {
            anchors.fill: parent
            QQC2.ToolButton { text: "Tool"; icon.name: "document-open" }
            QQC2.ToolButton { text: "Checked"; checkable: true; checked: true }
            QQC2.ToolSeparator {}
            QQC2.TabBar {
                QQC2.TabButton { text: "One" }
                QQC2.TabButton { text: "Two" }
                QQC2.TabButton { text: "Three" }
            }
            Item { Layout.fillWidth: true }
        }
    }

    RowLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 30

        ColumnLayout {
            Layout.alignment: Qt.AlignTop
            spacing: 12
            QQC2.Switch { text: "Switch off" }
            QQC2.Switch { text: "Switch on"; checked: true }
            QQC2.Switch { text: "Disabled"; enabled: false; checked: true }
            QQC2.CheckBox { text: "Check off" }
            QQC2.CheckBox { text: "Check on"; checked: true }
            QQC2.CheckBox { text: "Partial"; tristate: true; checkState: Qt.PartiallyChecked }
            QQC2.RadioButton { text: "Radio on"; checked: true }
            QQC2.RadioButton { text: "Radio off" }
            QQC2.Button { text: "Button" }
            QQC2.Button { text: "Default"; highlighted: true }
            QQC2.Button { text: "Disabled"; enabled: false }
        }

        ColumnLayout {
            Layout.alignment: Qt.AlignTop
            spacing: 12
            QQC2.TextField { placeholderText: "Text field" }
            QQC2.SpinBox { value: 42 }
            QQC2.ComboBox { model: ["First", "Second", "Third"] }
            QQC2.ComboBox { editable: true; model: ["Editable", "B"] }
            QQC2.Slider { value: 0.4 }
            QQC2.ProgressBar { value: 0.6 }
            QQC2.ProgressBar { indeterminate: true }
            QQC2.BusyIndicator { running: true }
            QQC2.Dial { value: 0.3; Layout.preferredWidth: 80; Layout.preferredHeight: 80 }
        }

        ColumnLayout {
            Layout.alignment: Qt.AlignTop
            Layout.fillWidth: true
            spacing: 12
            Kirigami.InlineMessage { Layout.fillWidth: true; visible: true; text: "Information message" }
            Kirigami.InlineMessage { Layout.fillWidth: true; visible: true; type: Kirigami.MessageType.Positive; text: "Positive message" }
            Kirigami.InlineMessage { Layout.fillWidth: true; visible: true; type: Kirigami.MessageType.Warning; text: "Warning message" }
            Kirigami.InlineMessage { Layout.fillWidth: true; visible: true; type: Kirigami.MessageType.Error; text: "Error message" }
            Kirigami.Chip { text: "Chip" }
            Kirigami.Card { Layout.fillWidth: true; contentItem: QQC2.Label { text: "A card" } }
            QQC2.Frame { Layout.fillWidth: true; QQC2.Label { text: "Frame" } }
            QQC2.ItemDelegate { text: "Item delegate"; Layout.fillWidth: true }
            QQC2.CheckDelegate { text: "Check delegate"; checked: true; Layout.fillWidth: true }
            QQC2.SwitchDelegate { text: "Switch delegate"; checked: true; Layout.fillWidth: true }
        }
    }
}

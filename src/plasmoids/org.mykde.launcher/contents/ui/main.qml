/*
 * Launcher: the grid button at the left of the my-kde top bar (also on Meta).
 *
 * Search first: the field has focus the moment it opens, and typing searches
 * apps, files and settings through Plasma's runners. With the field empty it
 * shows the pinned apps and recent files; "All apps" lists everything. User
 * and power sit at the foot. Arrows move, Enter opens, Escape closes.
 *
 * The data comes from Plasma's own launcher models (the ones Kickoff uses),
 * so search results, pins and recent files are the same everywhere.
 */
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.kirigami as Kirigami
import "Palette.js" as Pal
import org.kde.coreaddons as KCoreAddons
import org.kde.plasma.private.kicker as Kicker
import org.kde.plasma.private.sessions as Sessions

PlasmoidItem {
    id: root

    preferredRepresentation: compactRepresentation
    toolTipMainText: ""
    toolTipSubText: ""

    // Shorter names for the pinned tiles, where a long name is cut off; lists keep the full name.
    // a list row's inner side padding: the row's drawing sits this far in from its hover box, and
    // lists reach out by as much, so the drawing is on the content line (docs/DESIGN.md, Alignment);
    // on the right by their scroll bar's width too, which then sits past the line
    readonly property int rowPad: Kirigami.Units.smallSpacing * 2
    readonly property var tileNames: ({ "systemsettings.desktop": "Settings" })
    function tileName(id, name) {
        // the id comes as "systemsettings.desktop", "applications:systemsettings.desktop" or a path
        const base = (id || "").toString().split(/[\/:]/).pop()
        return tileNames[base] || name
    }

    Kicker.RootModel {
        id: rootModel
        autoPopulate: false
        appletInterface: root
        flat: true
        sorted: true
        showSeparators: false
        showAllApps: true
        showAllAppsCategorized: false
        showTopLevelItems: false
        showRecentApps: false
        showRecentDocs: false
        showPowerSession: false
        showFavoritesPlaceholder: false
        Component.onCompleted: {
            favoritesModel.initForClient("org.mykde.launcher.favorites");
            refresh();
            seedTimer.start();
        }
    }
    // pins start from a sensible set once; after that they are the user's
    Timer {
        id: seedTimer
        interval: 1500
        onTriggered: {
            if (!Plasmoid.configuration.pinsSeeded) {
                if (rootModel.favoritesModel.count < 1) {
                    rootModel.favoritesModel.portOldFavorites(Plasmoid.configuration.defaultPins);
                }
                Plasmoid.configuration.pinsSeeded = true;
            }
        }
    }
    readonly property var pins: rootModel.favoritesModel
    property var allApps: null
    function findAllApps() { allApps = rootModel.count > 0 ? rootModel.modelForRow(0) : null; }
    Connections {
        target: rootModel
        function onCountChanged() { root.findAllApps(); }
        function onRefreshed() { root.findAllApps(); }
    }

    Kicker.RunnerModel {
        id: runnerModel
        appletInterface: root
        mergeResults: true
        favoritesModel: rootModel.favoritesModel
    }
    readonly property var results: runnerModel.count > 0 ? runnerModel.modelForRow(0) : null

    Kicker.RecentUsageModel {
        id: recentModel
        shownItems: Kicker.RecentUsageModel.OnlyDocs
        ordering: Kicker.RecentUsageModel.Recent
    }

    Sessions.SessionManagement { id: session }
    KCoreAddons.KUser { id: user }

    function open(model, row) {
        if (!model || row < 0) return;
        model.trigger(row, "", null);
        root.expanded = false;
    }

    // ---------------------------------------------------------------- bar
    compactRepresentation: MouseArea {
        id: compact
        hoverEnabled: true
        Layout.minimumWidth: height
        Layout.preferredWidth: height
        Layout.fillHeight: true
        property bool wasExpanded: false
        onPressed: wasExpanded = root.expanded
        onClicked: root.expanded = !wasExpanded

        Rectangle {
            anchors.fill: parent
            anchors.margins: 3
            radius: {{radius_control}}
            color: Kirigami.Theme.textColor
            opacity: root.expanded ? Pal.state.press : (compact.containsMouse ? Pal.state.hover : 0)
            Behavior on opacity { NumberAnimation { duration: Kirigami.Units.shortDuration } }
        }
        Kirigami.Icon {
            anchors.centerIn: parent
            width: Kirigami.Units.iconSizes.small
            height: width
            source: "view-app-grid-symbolic"   // the icon theme's own app grid
            active: compact.containsMouse
        }
    }

    // -------------------------------------------------------------- panel
    fullRepresentation: FocusScope {
        id: panel
        Layout.preferredWidth: Kirigami.Units.gridUnit * 22
        Layout.preferredHeight: Kirigami.Units.gridUnit * 27
        Layout.minimumWidth: Layout.preferredWidth
        Layout.minimumHeight: Layout.preferredHeight
        Layout.maximumWidth: Layout.preferredWidth
        Layout.maximumHeight: Layout.preferredHeight
        focus: true

        property bool showAll: false
        readonly property bool searching: search.text.length > 0
        // the list the arrows and Enter work on
        readonly property var activeView: searching ? resultList : (showAll ? allList : pinGrid)

        Connections {
            target: root
            function onExpandedChanged() {
                if (root.expanded) {
                    search.text = "";
                    panel.showAll = false;
                    pinGrid.currentIndex = -1;
                    search.forceActiveFocus();
                }
            }
        }

        function move(step) {
            const v = activeView;
            if (!v || v.count === 0) return;
            v.currentIndex = Math.max(0, Math.min(v.count - 1, v.currentIndex + step));
            if (v.positionViewAtIndex) v.positionViewAtIndex(v.currentIndex, ListView.Contain);
        }
        function openCurrent() {
            const v = activeView;
            if (!v) return;
            const row = v.currentIndex >= 0 ? v.currentIndex : (v.count > 0 ? 0 : -1);
            root.open(v.model, row);
        }

        ColumnLayout {
            anchors.fill: parent
            anchors.margins: Kirigami.Units.smallSpacing
            spacing: Kirigami.Units.largeSpacing

            PC3.TextField {
                id: search
                Layout.fillWidth: true
                placeholderText: i18n("Search apps, files, settings")
                focus: true
                onTextChanged: {
                    runnerModel.query = text;
                    resultList.currentIndex = 0;
                }
                Keys.onDownPressed: panel.move(1)
                Keys.onUpPressed: panel.move(-1)
                Keys.onReturnPressed: panel.openCurrent()
                Keys.onEnterPressed: panel.openCurrent()
                Keys.onEscapePressed: {
                    if (text.length > 0) text = "";
                    else if (panel.showAll) panel.showAll = false;
                    else root.expanded = false;
                }
            }

            // ------------------------------------------------ home: pins + recent
            ColumnLayout {
                visible: !panel.searching && !panel.showAll
                Layout.fillWidth: true
                Layout.fillHeight: true
                spacing: Kirigami.Units.smallSpacing

                RowLayout {
                    Layout.fillWidth: true
                    SectionLabel { text: i18n("Pinned") }
                    Item { Layout.fillWidth: true }
                    PC3.ToolButton {
                        text: i18n("All apps")
                        font: Kirigami.Theme.smallFont
                        Layout.rightMargin: -rightPadding
                        onClicked: { panel.showAll = true; allList.currentIndex = 0; search.forceActiveFocus(); }
                    }
                }

                GridView {
                    id: pinGrid
                    Layout.fillWidth: true
                    Layout.preferredHeight: cellHeight * Math.min(2, Math.ceil(count / 5))
                    interactive: false
                    cellWidth: Math.floor(width / 5)
                    cellHeight: Kirigami.Units.gridUnit * 4
                    currentIndex: -1
                    model: root.pins
                    delegate: AppTile {
                        width: pinGrid.cellWidth
                        height: pinGrid.cellHeight
                        current: GridView.isCurrentItem
                        sourceModel: root.pins
                        onHoveredChanged: if (hovered) pinGrid.currentIndex = index
                    }
                }

                SectionLabel {
                    Layout.topMargin: Kirigami.Units.smallSpacing
                    text: i18n("Recent")
                    visible: recentList.count > 0
                }
                // scrolls like the other lists: more recent files than fit were cut off at the
                // bottom and could not be reached (the user's report, 2026-12-14)
                PC3.ScrollView {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    Layout.leftMargin: -root.rowPad
                    Layout.rightMargin: -root.rowPad - (PC3.ScrollBar.vertical && PC3.ScrollBar.vertical.visible ? PC3.ScrollBar.vertical.width : 0)
                    ListView {
                        id: recentList
                        clip: true
                        model: recentModel
                        boundsBehavior: Flickable.StopAtBounds
                        delegate: Row2 {
                            width: recentList.width
                            current: false
                            sourceModel: recentModel
                        }
                    }
                }
            }

            // ------------------------------------------------ all apps
            RowLayout {
                visible: !panel.searching && panel.showAll
                Layout.fillWidth: true
                SectionLabel { text: i18n("All apps") }
                Item { Layout.fillWidth: true }
                PC3.ToolButton {
                    text: i18n("Pinned")
                    font: Kirigami.Theme.smallFont
                    Layout.rightMargin: -rightPadding
                    onClicked: { panel.showAll = false; search.forceActiveFocus(); }
                }
            }
            PC3.ScrollView {
                visible: !panel.searching && panel.showAll
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.leftMargin: -root.rowPad
                Layout.rightMargin: -root.rowPad - (PC3.ScrollBar.vertical && PC3.ScrollBar.vertical.visible ? PC3.ScrollBar.vertical.width : 0)
                ListView {
                    id: allList
                    model: root.allApps
                    clip: true
                    highlightMoveDuration: 0
                    delegate: Row2 {
                        width: allList.width
                        current: ListView.isCurrentItem
                        sourceModel: root.allApps
                        onHoveredChanged: if (hovered) allList.currentIndex = index
                    }
                }
            }

            // ------------------------------------------------ search results
            PC3.ScrollView {
                visible: panel.searching
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.leftMargin: -root.rowPad
                Layout.rightMargin: -root.rowPad - (PC3.ScrollBar.vertical && PC3.ScrollBar.vertical.visible ? PC3.ScrollBar.vertical.width : 0)
                ListView {
                    id: resultList
                    model: root.results
                    clip: true
                    highlightMoveDuration: 0
                    delegate: Row2 {
                        width: resultList.width
                        current: ListView.isCurrentItem
                        sourceModel: root.results
                        onHoveredChanged: if (hovered) resultList.currentIndex = index
                    }
                }
            }
            PC3.Label {
                visible: panel.searching && resultList.count === 0 && !runnerModel.querying
                Layout.alignment: Qt.AlignHCenter
                color: Pal.c("muted", Kirigami.Theme.backgroundColor)
                text: i18n("Nothing found")
            }

            // ------------------------------------------------ foot: user + power
            Rectangle {
                Layout.fillWidth: true
                implicitHeight: 1
                color: Kirigami.Theme.textColor
                opacity: 0.08
            }
            RowLayout {
                Layout.fillWidth: true
                spacing: Kirigami.Units.smallSpacing
                // the user's picture if they set one, else their initial
                Rectangle {
                    Layout.preferredWidth: Kirigami.Units.iconSizes.medium
                    Layout.preferredHeight: Layout.preferredWidth
                    radius: width / 2
                    color: Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, 0.08)
                    PC3.Label {
                        anchors.centerIn: parent
                        visible: face.status !== Image.Ready
                        font.weight: Font.DemiBold
                        text: (user.fullName || user.loginName || "?").charAt(0).toUpperCase()
                    }
                    Image {
                        id: face
                        anchors.fill: parent
                        source: user.faceIconUrl
                        sourceSize: Qt.size(width * 2, height * 2)
                        fillMode: Image.PreserveAspectCrop
                        visible: false
                    }
                    Kirigami.ShadowedTexture {
                        anchors.fill: parent
                        visible: face.status === Image.Ready
                        source: face
                        radius: width / 2
                    }
                }
                PC3.Label {
                    Layout.fillWidth: true
                    elide: Text.ElideRight
                    text: user.fullName || user.loginName
                }
                FootButton { glyph: "lock"; tip: i18n("Lock"); onClicked: { root.expanded = false; session.lock(); } }
                FootButton { glyph: "sleep"; tip: i18n("Sleep"); onClicked: { root.expanded = false; session.suspend(); } }
                FootButton {
                    glyph: "power"; tip: i18n("Shut down, restart or log out")
                    // the glyph ends on the line, its hover square past it
                    Layout.rightMargin: -(implicitWidth - Kirigami.Units.iconSizes.small) / 2
                    onClicked: { root.expanded = false; session.requestLogoutPrompt(); }
                }
            }
        }
    }

    // ------------------------------------------------------------ parts
    component SectionLabel: PC3.Label {
        font.pixelSize: Kirigami.Theme.smallFont.pixelSize
        font.weight: Font.DemiBold
        font.capitalization: Font.AllUppercase
        font.letterSpacing: 0.4
        color: Pal.c("muted", Kirigami.Theme.backgroundColor)
    }

    // pointed at: the theme's neutral lift; chosen with the keyboard: the selection tint. Hovering
    // also makes an item current (Enter opens it), so the pointer wins and the tint stays for keys.
    component Highlight: Rectangle {
        property bool current: false
        property bool hovered: false
        radius: {{radius_control}}
        color: hovered ? Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b, Pal.state.hover)
             : Kirigami.Theme.highlightColor
        opacity: hovered ? 1 : (current ? 0.55 : 0)
    }

    component AppTile: MouseArea {
        id: tile
        required property var model
        required property int index
        property var sourceModel
        property bool current: false
        readonly property bool hovered: containsMouse
        hoverEnabled: true
        acceptedButtons: Qt.LeftButton | Qt.RightButton
        onClicked: mouse => {
            if (mouse.button === Qt.RightButton) {
                root.pins.removeFavorite(tile.model.favoriteId);
            } else {
                root.open(tile.sourceModel, tile.index);
            }
        }
        Highlight { anchors.fill: parent; anchors.margins: 2; current: tile.current; hovered: tile.hovered }
        Column {
            anchors.centerIn: parent
            spacing: Kirigami.Units.smallSpacing
            Kirigami.Icon {
                anchors.horizontalCenter: parent.horizontalCenter
                width: Kirigami.Units.iconSizes.large
                height: width
                source: tile.model.decoration   // the app's own icon, from the icon theme
            }
            PC3.Label {
                anchors.horizontalCenter: parent.horizontalCenter
                width: tile.width - 8
                horizontalAlignment: Text.AlignHCenter
                elide: Text.ElideRight
                font: Kirigami.Theme.smallFont
                text: root.tileName(tile.model.favoriteId, tile.model.display)
            }
        }
    }

    component Row2: MouseArea {
        id: row
        required property var model
        required property int index
        property var sourceModel
        property bool current: false
        readonly property bool hovered: containsMouse
        readonly property bool pinned: root.pins && (row.model.favoriteId || "") !== "" && root.pins.isFavorite(row.model.favoriteId)
        height: Kirigami.Units.gridUnit * 2
        hoverEnabled: true
        acceptedButtons: Qt.LeftButton | Qt.RightButton
        onClicked: mouse => {
            if (mouse.button === Qt.RightButton) {
                const id = row.model.favoriteId || "";
                if (!id) return;
                if (root.pins.isFavorite(id)) root.pins.removeFavorite(id);
                else root.pins.addFavorite(id, -1);
            } else {
                root.open(row.sourceModel, row.index);
            }
        }
        Highlight { anchors.fill: parent; current: row.current; hovered: row.hovered }
        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: root.rowPad
            anchors.rightMargin: root.rowPad
            spacing: Kirigami.Units.smallSpacing * 2
            Kirigami.Icon {
                Layout.preferredWidth: 22
                Layout.preferredHeight: 22
                source: row.model.decoration
            }
            PC3.Label {
                Layout.fillWidth: true
                elide: Text.ElideRight
                text: row.model.display || ""
            }
            PC3.Label {
                Layout.maximumWidth: row.width * 0.45
                elide: Text.ElideMiddle
                font: Kirigami.Theme.smallFont
                color: Pal.c("muted", Kirigami.Theme.backgroundColor)
                text: row.model.description || ""
                visible: text.length > 0 && text !== row.model.display
            }
        }
    }

    component FootButton: PC3.ToolButton {
        id: foot
        property string glyph
        property string tip
        readonly property bool lit: hovered || down || visualFocus
        // the window buttons' look (option B, 2026-12-13): a muted glyph, on hover the theme's one
        // hover fill in a rounded square and the glyph in the text colour. Drawn here: the Plasma
        // button ignores icon.color.
        contentItem: Item {
            Kirigami.Icon {
                anchors.centerIn: parent
                width: Kirigami.Units.iconSizes.small
                height: width
                // the icon theme's own session icons
                source: ({lock: "system-lock-screen-symbolic", sleep: "system-suspend-symbolic",
                          power: "system-shutdown-symbolic"})[foot.glyph]
            }
        }
        display: PC3.AbstractButton.IconOnly
        text: tip
        Accessible.name: tip
        PC3.ToolTip.text: tip
        PC3.ToolTip.visible: hovered
        PC3.ToolTip.delay: Kirigami.Units.toolTipDelay
        implicitWidth: Kirigami.Units.gridUnit * 2
        implicitHeight: implicitWidth
        background: Item {
            Rectangle {
                anchors.centerIn: parent
                width: Kirigami.Units.gridUnit * 1.6
                height: width
                radius: {{radius_control}}
                color: Qt.rgba(Kirigami.Theme.textColor.r, Kirigami.Theme.textColor.g, Kirigami.Theme.textColor.b,
                               foot.down ? Pal.state.press : Pal.state.hover)
                visible: foot.lit
            }
        }
    }
}

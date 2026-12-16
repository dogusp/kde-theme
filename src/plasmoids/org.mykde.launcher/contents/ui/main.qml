/*
 * Launcher: the app grid tile at the top of the my-kde dock, or at the left of the top bar
 * when there is no dock (also on Meta).
 *
 * Search first: the field has focus the moment it opens, and typing searches
 * apps, files and settings through Plasma's runners. With the field empty it
 * shows the pinned apps and recent files; "All apps" lists everything. User
 * and power sit at the foot. Arrows move, Enter opens, Escape closes.
 *
 * Pinning: right-click (or the Menu key on) an app anywhere in the launcher
 * opens a menu with "Pin to launcher" / "Unpin", and on a pinned app "Move
 * left" / "Move right".
 *
 * The data comes from Plasma's own launcher models (the ones Kickoff uses),
 * so search results, pins and recent files are the same everywhere.
 */
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.plasma.extras as PlasmaExtras
import org.kde.kirigami as Kirigami
import "Palette.js" as Pal
import org.kde.coreaddons as KCoreAddons
import org.kde.plasma.private.kicker as Kicker
import org.kde.kitemmodels as KItemModels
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
    // Short names on the pinned tiles, which hold about 15 characters on one line (2026-12-15, the
    // user: names on one line, short names for long ones). Lists and search keep the full name.
    readonly property var tileNames: ({
        "systemsettings.desktop": "Settings",
        "kdesystemsettings.desktop": "Settings",
        "code.desktop": "VS Code",
        "com.visualstudio.code.desktop": "VS Code",
        "com.microsoft.VSCode.desktop": "VS Code",
        "libreoffice-writer.desktop": "Writer",
        "libreoffice-calc.desktop": "Calc",
        "libreoffice-impress.desktop": "Impress",
        "libreoffice-draw.desktop": "Draw",
        "libreoffice-math.desktop": "Math",
        "com.devolutions.remotedesktopmanager.desktop": "Remote Desktop",
        "com.github.IsmaelMartinez.teams_for_linux.desktop": "Teams",
        "virt-manager.desktop": "Virt Manager",
        "org.kde.partitionmanager.desktop": "Partitions",
        "org.fedoraproject.MediaWriter.desktop": "Media Writer",
        "nvidia-settings.desktop": "NVIDIA Settings",
        "org.kde.kdeconnect.nonplasma.desktop": "KDE Connect",
        "org.kde.drkonqi.coredump.gui.desktop": "Crash Viewer"
    })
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
    // What Recent leaves out (2026-12-15, the user agreed): files whose name should not be on a
    // screen someone else may see (password databases, keys, certificates' private halves), and
    // installers, which are opened once and pushed the documents down (three of five rows were
    // .rpm). Matched on the file name's extension.
    KItemModels.KSortFilterProxyModel {
        id: recentShown
        sourceModel: recentModel
        filterRoleName: "display"
        filterRegularExpression: /^(?!.*\.(kdbx|kdb|keyx|key|pem|p12|pfx|jks|keystore|gpg|pgp|asc|ovpn|rpm|deb|flatpak|flatpakref|flatpakrepo|appimage|snap|run|msi|exe|dmg|pkg)$).*$/i
    }

    Sessions.SessionManagement { id: session }
    KCoreAddons.KUser { id: user }

    function open(model, row) {
        if (!model || row < 0) return;
        model.trigger(row, "", null);
        root.expanded = false;
    }

    // One menu for every app item: pin or unpin it, and move a pinned one along the row. A plain
    // right-click used to pin or unpin at once with nothing on screen to say so, and on a pinned
    // tile it removed the pin (the user could not find how to pin, 2026-12-15).
    function showAppMenu(item, favoriteId, pinRow, x, y) {
        const id = favoriteId || "";
        if (id === "") return;
        appMenu.favId = id;
        appMenu.pinRow = pinRow;
        appMenu.pinned = root.pins.isFavorite(id);
        appMenu.visualParent = item;
        if (x === undefined) appMenu.openRelative();
        else appMenu.open(x, y);
    }
    PlasmaExtras.Menu {
        id: appMenu
        property string favId: ""
        property int pinRow: -1     // the row among the pins, when opened on a pinned tile
        property bool pinned: false
        placement: PlasmaExtras.Menu.BottomPosedLeftAlignedPopup
        PlasmaExtras.MenuItem {
            text: appMenu.pinned ? i18n("Unpin from launcher") : i18n("Pin to launcher")
            icon: "view-pin-symbolic"
            onClicked: {
                if (appMenu.pinned) root.pins.removeFavorite(appMenu.favId);
                else root.pins.addFavorite(appMenu.favId, -1);
            }
        }
        PlasmaExtras.MenuItem {
            text: i18n("Move left")
            icon: "go-previous-symbolic"
            visible: appMenu.pinRow > 0
            onClicked: root.pins.moveRow(appMenu.pinRow, appMenu.pinRow - 1)
        }
        PlasmaExtras.MenuItem {
            text: i18n("Move right")
            icon: "go-next-symbolic"
            visible: appMenu.pinRow >= 0 && root.pins && appMenu.pinRow < root.pins.count - 1
            onClicked: root.pins.moveRow(appMenu.pinRow, appMenu.pinRow + 1)
        }
    }

    // ---------------------------------------------------------------- bar
    // With the dock at the left (2026-12-15, the user: "very important") the button lines up with
    // it: the icon over the dock's middle, the button reaching just past the dock's edge (the bar
    // and the dock read as one L with the grid at its elbow, 2026-12-16). Plasma keeps a bar's contents still when the bar floats, but moves a left
    // dock in by the floating gap, so both follow the bar's floating state (the panel tells its
    // widgets through PrefersFloatingApplets; a maximised window docks both bars at once).
    compactRepresentation: MouseArea {
        id: compact
        hoverEnabled: true
        // in the dock (2026-12-16, the user: at the top of the dock, like Ubuntu): one of the dock's
        // tiles, its slot as tall as the dock is wide, nothing drawn behind it, as the apps
        readonly property bool inDock: Plasmoid.formFactor === PlasmaCore.Types.Vertical
        // The dock's width as it is now: the screen's free area starts where the left panel ends, so a
        // dock made wider or narrower in its panel settings moves the button with it. dockWidth (what
        // install wrote) says our dock is there, and stands in while the panels float, where that
        // edge also holds the gap.
        readonly property real freeLeft: Plasmoid.containment && Plasmoid.containment.availableScreenRect
            ? Plasmoid.containment.availableScreenRect.x : 0
        readonly property real dock: Plasmoid.configuration.dockWidth <= 0 ? 0
            : (floats ? Plasmoid.configuration.dockWidth : freeLeft)
        readonly property bool floats: (Plasmoid.containmentDisplayHints & PlasmaCore.Types.ContainmentPrefersFloatingApplets) !== 0
        // the panel's containment holder: the bar window keeps the floating gap at its sides and
        // puts the holder after it (0 when the bar does not float), so it moves when that changes
        property Item holder: null
        // our left edge in the window. mapToItem is not a binding that updates, so it is measured
        // again whenever we or any item above us moves: the bar moved to another screen, where the
        // panel's own margin was 7 px instead of 0, kept the old value and drew the grid and its
        // separator 7 px right of the dock (2026-12-15, a 4K screen plugged in)
        property real origin: 0
        function measure() { origin = holder ? holder.x + compact.mapToItem(holder, 0, 0).x : 0 }
        property var watched: []
        function findHolder() {
            var it = compact
            while (it.parent && it.parent.parent && it.parent.parent.parent) it = it.parent
            holder = it
            for (it = compact; it; it = it.parent) {
                if (watched.indexOf(it) >= 0) continue
                watched.push(it)
                it.xChanged.connect(measure)
                it.parentChanged.connect(findHolder)
            }
            measure()
        }
        Component.onCompleted: Qt.callLater(findHolder)
        Connections {
            target: Plasmoid.containment
            ignoreUnknownSignals: true
            function onScreenGeometryChanged() { Qt.callLater(compact.measure) }
            function onAvailableScreenRectChanged() { Qt.callLater(compact.measure) }
        }
        readonly property real gap: holder ? holder.x : 0
        // where the dock is, in the bar window's coordinates (both windows start at the screen edge)
        readonly property real dockLeft: floats ? gap : 0
        // With the dock the button reaches one spacing past the dock's edge, so the desktop dots
        // start where they did when a separator stood on that edge (2026-12-15 to 2026-12-16; the
        // user wanted the bar and the dock as one, and the line cut the grid off as a box)
        property real slot: inDock ? width : dock > 0 ? Math.max(height, dockLeft + dock + Kirigami.Units.smallSpacing - origin) : height
        property real iconX: inDock ? width / 2 : dock > 0 ? dockLeft + dock / 2 - origin : slot / 2
        Layout.minimumWidth: inDock ? -1 : slot
        Layout.preferredWidth: inDock ? -1 : slot
        Layout.maximumWidth: inDock ? -1 : slot
        Layout.fillHeight: !inDock
        Layout.fillWidth: inDock
        // Plasma gives a dock widget a square slot (52) and the task manager's apps stand 44 apart
        // (a 32 px icon at iconSpacing -1, measured 2026-12-16): the icon sits 4 px low in its slot,
        // so it is as far from the first app as the apps are from each other
        readonly property real dockDrop: 4
        Layout.minimumHeight: inDock ? width : -1
        Layout.preferredHeight: inDock ? width : -1
        Layout.maximumHeight: inDock ? width : -1
        // in step with the dock, which Plasma slides in and out over the same time
        Behavior on slot { NumberAnimation { duration: Kirigami.Units.longDuration; easing.type: Easing.OutCubic } }
        Behavior on iconX { NumberAnimation { duration: Kirigami.Units.longDuration; easing.type: Easing.OutCubic } }
        property bool wasExpanded: false
        onPressed: wasExpanded = root.expanded
        onClicked: root.expanded = !wasExpanded

        Rectangle {
            // a square round the icon, wherever the icon sits
            width: compact.height - 6
            height: width
            x: Math.max(0, compact.iconX - width / 2)
            anchors.verticalCenter: parent.verticalCenter
            radius: {{radius_control}}
            color: Kirigami.Theme.textColor
            visible: !compact.inDock
            opacity: root.expanded ? Pal.state.press : (compact.containsMouse ? Pal.state.hover : 0)
            Behavior on opacity { NumberAnimation { duration: Kirigami.Units.shortDuration } }
        }
        // in the dock: while the launcher is open, a rounded square just round the icon, as the
        // dock's other widgets show theirs (2026-12-16, the user: Plasma's marker spanned the dock)
        Rectangle {
            anchors.centerIn: dockIcon
            width: dockIcon.width + 8
            height: width
            radius: {{radius_control}}
            color: Kirigami.Theme.textColor
            visible: compact.inDock
            opacity: root.expanded ? Pal.state.press : 0
            Behavior on opacity { NumberAnimation { duration: Kirigami.Units.shortDuration } }
        }
        Kirigami.Icon {
            id: dockIcon
            anchors.verticalCenter: parent.verticalCenter
            anchors.verticalCenterOffset: compact.inDock ? compact.dockDrop : 0
            x: Math.round(compact.iconX - width / 2)
            // Ion's own launcher icon, in the frame of the dock's icons and at their size, so the
            // corner of the L is one of them (2026-12-16, the user: the plain grid did not sit with
            // the framed dock icons); another icon theme gives its app grid
            width: 32
            height: width
            roundToIconSize: false
            source: "org.mykde.launcher"
            fallback: "view-app-grid-symbolic"
            active: compact.containsMouse
        }
    }

    // -------------------------------------------------------------- panel
    fullRepresentation: FocusScope {
        id: panel
        // "Ferah" (2026-12-15, option B of the launcher canvas): wide enough for five tiles of about
        // 105 px, three rows of pins, so a name of about 15 characters fits on one line
        Layout.preferredWidth: Kirigami.Units.gridUnit * 30
        Layout.preferredHeight: Kirigami.Units.gridUnit * 32   // one row of pins more than before (27)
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
        // the Menu key: the pin menu of the item the arrows are on
        function menuCurrent() {
            const v = activeView;
            if (!v || v.currentIndex < 0 || !v.currentItem) return;
            root.showAppMenu(v.currentItem, v.currentItem.model.favoriteId, v === pinGrid ? v.currentIndex : -1);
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
                Keys.onMenuPressed: panel.menuCurrent()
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

                // nothing pinned yet: say how, where the pins would be
                PC3.Label {
                    visible: pinGrid.count === 0
                    Layout.fillWidth: true
                    Layout.topMargin: Kirigami.Units.smallSpacing
                    Layout.bottomMargin: Kirigami.Units.smallSpacing
                    wrapMode: Text.WordWrap
                    font: Kirigami.Theme.smallFont
                    color: Pal.c("muted", Kirigami.Theme.backgroundColor)
                    text: i18n("Right-click an app in All apps or in search results and choose Pin to launcher.")
                }
                // three rows show at once (with five to a row, fifteen pins), more scroll; before, pins past
                // the second row were there but could not be seen or reached
                GridView {
                    id: pinGrid
                    Layout.fillWidth: true
                    Layout.preferredHeight: cellHeight * Math.min(3, Math.ceil(count / 5))
                    interactive: count > 15
                    clip: true
                    boundsBehavior: Flickable.StopAtBounds
                    cellWidth: Math.floor(width / 5)
                    // room between the rows (2026-12-16, the user: the icon of the row below stood
                    // right under the name above); at 4 grid units the tile filled the cell
                    cellHeight: Kirigami.Units.gridUnit * 5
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
                        model: recentShown
                        boundsBehavior: Flickable.StopAtBounds
                        delegate: Row2 {
                            width: recentList.width
                            current: false
                            sourceModel: recentModel
                            sourceRow: recentShown.mapToSource(recentShown.index(index, 0)).row
                            // Yaru draws a file as a page 2 px in from each side of its box: the page,
                            // not the box, starts on the content line with the text above it
                            iconInset: 2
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
            // no line above it (2026-12-16, the user: no lines anywhere); the room it stood in stays
            Item {
                Layout.fillWidth: true
                implicitHeight: 1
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
                root.showAppMenu(tile, tile.model.favoriteId, tile.index, mouse.x, mouse.y);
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
                // 9 pt, between the small font and the body: the name reads, and still fits
                font.pointSize: Kirigami.Theme.defaultFont.pointSize * 0.9
                text: root.tileName(tile.model.favoriteId, tile.model.display)
            }
        }
    }

    component Row2: MouseArea {
        id: row
        required property var model
        required property int index
        property var sourceModel
        property int sourceRow: index       // the row in sourceModel, when the list shows a filtered view
        property int iconInset: 0
        property bool current: false
        readonly property bool hovered: containsMouse
        // reads the list as well, so the mark follows a pin or unpin while the launcher is open
        readonly property bool pinned: !!root.pins && !!root.pins.favorites && (row.model.favoriteId || "") !== ""
                                       && root.pins.isFavorite(row.model.favoriteId)
        height: Kirigami.Units.gridUnit * 2
        hoverEnabled: true
        acceptedButtons: Qt.LeftButton | Qt.RightButton
        onClicked: mouse => {
            if (mouse.button === Qt.RightButton) {
                root.showAppMenu(row, row.model.favoriteId, -1, mouse.x, mouse.y);
            } else {
                root.open(row.sourceModel, row.sourceRow);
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
                Layout.leftMargin: -row.iconInset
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
            // pinned apps carry a small pin in the lists, so a pin is seen where it is made
            Kirigami.Icon {
                visible: row.pinned
                Layout.preferredWidth: Kirigami.Units.iconSizes.small
                Layout.preferredHeight: Layout.preferredWidth
                source: "view-pin-symbolic"
                opacity: 0.6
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

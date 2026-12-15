/*
 * Hairline: the bar's 1 px rule, landed on whole screen pixels.
 *
 * At a fractional scale (1.8) a 1 px line covers 1.8 screen pixels and Qt rounds it to one
 * or two depending on where it falls, so the same separator drew 1 px in one place and 2 px
 * in another (2026-12-15). This one is always round(scale) screen pixels thick, the same as
 * the panel's own edge, and its position is snapped to the screen pixel grid around its
 * centre, wherever the layout puts it.
 */
import QtQuick
import QtQuick.Window

Item {
    id: rule
    property bool across: false        // true: a level line (on a vertical bar); false: upright
    property real length: 18
    property color color

    implicitWidth: across ? length : 1
    implicitHeight: across ? 1 : length

    // The window's own scale: under Wayland's fractional scaling Screen.devicePixelRatio says 2
    // where the window is drawn at 1.8, and snapping to the wrong grid is what drew 1 px lines.
    property real dpr: 1
    readonly property real thick: Math.max(1, Math.round(dpr)) / dpr
    property real offset: 0

    function snap() {
        const w = rule.Window.window;
        if (!w) return;
        dpr = w.devicePixelRatio > 0 ? w.devicePixelRatio : 1;
        const g = rule.mapToItem(null, 0, 0);
        const from = across ? g.y + height / 2 : g.x + width / 2;   // the centre, across the line
        const start = Math.round((from - thick / 2) * dpr) / dpr;
        offset = start - (across ? g.y : g.x);
    }

    // follow the line wherever the layout moves any of its ancestors
    property var watched: []
    function watch() {
        for (let it = rule; it; it = it.parent) {
            if (watched.indexOf(it) >= 0) continue;
            watched.push(it);
            it.xChanged.connect(snap);
            it.yChanged.connect(snap);
            it.parentChanged.connect(watch);
        }
        Qt.callLater(snap);
    }
    Component.onCompleted: watch()
    onWidthChanged: snap()
    onHeightChanged: snap()
    Window.onWindowChanged: Qt.callLater(snap)

    Rectangle {
        color: rule.color
        x: rule.across ? (rule.width - rule.length) / 2 : rule.offset
        y: rule.across ? rule.offset : (rule.height - rule.length) / 2
        width: rule.across ? rule.length : rule.thick
        height: rule.across ? rule.thick : rule.length
    }
}

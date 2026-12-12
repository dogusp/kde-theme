/*
 * A small line graph of recent samples: a line over a low fill, newest on the right.
 * Up to two series (network down and up); values are scaled to `maximum`.
 */
import QtQuick

Canvas {
    id: spark
    property var series: []          // arrays of numbers, oldest first
    property var colors: []          // one colour per series
    property real maximum: 100
    property int samples: 30
    property real lineWidth: 1.5
    property real fillAlpha: 0.18

    onSeriesChanged: requestPaint()
    onColorsChanged: requestPaint()
    onMaximumChanged: requestPaint()

    onPaint: {
        const ctx = getContext("2d");
        ctx.reset();
        const w = width, h = height, top = lineWidth, span = h - 2 * lineWidth;
        const step = w / Math.max(1, samples - 1);
        for (let s = 0; s < series.length; ++s) {
            const data = series[s] || [];
            if (data.length < 2) continue;
            const x0 = w - (data.length - 1) * step;
            const y = v => top + span - span * Math.max(0, Math.min(1, v / Math.max(maximum, 1e-9)));
            ctx.beginPath();
            ctx.moveTo(x0, y(data[0]));
            for (let i = 1; i < data.length; ++i) ctx.lineTo(x0 + i * step, y(data[i]));
            const c = Qt.color(colors[s]);
            ctx.lineWidth = lineWidth;
            ctx.lineJoin = "round";
            ctx.strokeStyle = c;
            ctx.stroke();
            ctx.lineTo(w, h);
            ctx.lineTo(x0, h);
            ctx.closePath();
            ctx.fillStyle = Qt.rgba(c.r, c.g, c.b, fillAlpha);
            ctx.fill();
        }
    }
}

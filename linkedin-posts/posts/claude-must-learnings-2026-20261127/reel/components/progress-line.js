/*
 * progress-line.js - a reusable, continuous progress line for a vertical reel (HyperFrames / any WAAPI clock).
 *
 * One thin line fills from 0 to 100 % linearly over the reel's whole duration, with a dot riding the
 * leading end, so the reel always reads as moving and the viewer sees how much is left. Optional markers
 * sit on the line at each item's start and light up as the head passes them, so the line also counts
 * the items (5 + a bonus diamond); the same markers can lift into a recap strip at the end.
 *
 * Default placement (v3, 1080x1920, scaled to any canvas): HORIZONTAL, centre y 1400, x 72 -> 924,
 * filling left to right. It is the key visual's floor: under the visual band (y 470-1384), over the
 * caption box (y 1424-1512), clear of the right rail (x 940+), the top UI and the logo (y 292-356),
 * and inside the 4:5 and 3:4 crops. The v2 left-gutter line is still available: orientation "vertical".
 *
 * Usage:
 *   <link rel="stylesheet" href="components/progress-line.css" />
 *   <script src="components/progress-line.js"></script>
 *   var pl = ProgressLine.mount(root, { total: 95.22,
 *     markers: ProgressLine.markersFrom(timeline, { icons: [svg1, svg2, svg3, svg4, svg5, "diamond"] }) });
 *
 * markersFrom(timeline, { icons, ids }): one marker per label beat (an item's first beat), or per id in ids.
 *
 * Options (all optional except total; lengths are in canvas px at the given canvas size):
 *   total        reel length in seconds (required)
 *   canvas       { w, h }, default 1080x1920; the default geometry scales with it
 *   orientation  "horizontal" (default) or "vertical"
 *   y, x0, x1    horizontal line: centre y and the span (default 1400, 72, 924)
 *   recap.until  seconds at which the strip leaves and the line markers return; recap.own its data-own
 *   x, y0, y1    vertical line: centre x and the span (default 40, 300, 1460)
 *   thickness    line width, default 8 (2.7 px on a 360 px phone)
 *   head         dot diameter, default 22; 0 for none
 *   start        seconds at which the fill begins, default 0 (the fill ends at total)
 *   colors       { track, fill, head } override the CSS custom properties
 *   z            z-index, default 60 (above every scene and the captions)
 *   markers      [{ t, icon, id }]: t in seconds (where on the line, and when it lights), icon an SVG
 *                string drawn in currentColor, or "diamond" for the bonus. Horizontal lines only.
 *   markerSize   32 (the band is y 1384-1416 at the default geometry)
 *   recap        { at, y, size, gap, hold }: at `at` seconds every marker lifts from the line into one
 *                centred strip at centre y, `size` px each (default 1250, 88, 28); the line's own markers
 *                hide while the strip shows; hold = how long the lift takes (default 0.45)
 * Returns { el, animations, markers: [el], strip: el|null }. Animations are created paused with absolute
 * delays: a seeking clock (HyperFrames' WAAPI adapter seeks document.getAnimations()) renders any frame
 * from its time alone. In a live browser preview call animations.forEach(a => a.play()).
 * The line carries data-band="line"; the recap strip data-band="visual" (it is part of the end card).
 */
(function (g) {
  var DIAMOND = '<svg aria-hidden="true" viewBox="0 0 32 32" width="100%" height="100%"><path d="M16 3 L29 16 L16 29 L3 16 Z" fill="currentColor"/></svg>';
  function markersFrom(tl, o) {
    o = o || {};
    // the label beats (each item's first beat), or exactly o.ids; with icons, one marker per icon
    var labels = tl.beats.filter(function (b) { return o.ids ? o.ids.indexOf(b.id) >= 0 : b.label; });
    if (o.icons) labels = labels.slice(0, o.icons.length);
    return labels.map(function (b, i) { return { t: b.start, id: b.id, icon: (o.icons || [])[i] || "" }; });
  }
  function mount(root, o) {
    o = o || {};
    if (!(o.total > 0)) throw new Error("ProgressLine: total (seconds) is required");
    var cw = (o.canvas && o.canvas.w) || 1080, ch = (o.canvas && o.canvas.h) || 1920;
    var sx = cw / 1080, sy = ch / 1920;
    var vert = (o.orientation || "horizontal") === "vertical";
    var th = o.thickness != null ? o.thickness : 8 * sx;
    var hd = o.head != null ? o.head : 22 * sx;
    var start = o.start || 0, dur = Math.max(0.001, o.total - start);
    var anims = [];
    function run(el, kf, t, d, ease, fill) {
      var a = el.animate(kf, { duration: Math.max(1, d * 1000), delay: t * 1000, easing: ease || "linear", fill: fill || "both", iterations: 1 });
      a.pause(); anims.push(a); return a;
    }
    var len, el = document.createElement("div"), x0, y;
    el.className = "pl";
    el.setAttribute("aria-hidden", "true");
    el.setAttribute("data-band", "line");
    if (vert) {
      var x = o.x != null ? o.x : 40 * sx, y0 = o.y0 != null ? o.y0 : 300 * sy, y1 = o.y1 != null ? o.y1 : 1460 * sy;
      len = y1 - y0;
      el.style.cssText = "left:" + (x - th / 2) + "px;top:" + y0 + "px;width:" + th + "px;height:" + len + "px";
    } else {
      y = o.y != null ? o.y : 1400 * sy; x0 = o.x0 != null ? o.x0 : 72 * sx;
      var x1 = o.x1 != null ? o.x1 : 924 * sx;
      len = x1 - x0;
      el.style.cssText = "left:" + x0 + "px;top:" + (y - th / 2) + "px;width:" + len + "px;height:" + th + "px";
    }
    if (o.z != null) el.style.zIndex = o.z;
    if (o.colors) {
      if (o.colors.track) el.style.setProperty("--pl-track", o.colors.track);
      if (o.colors.fill) el.style.setProperty("--pl-fill", o.colors.fill);
      if (o.colors.head) el.style.setProperty("--pl-head", o.colors.head);
    }
    var track = document.createElement("div"); track.className = "pl-track";
    var fill = document.createElement("div"); fill.className = "pl-fill";
    fill.style.transformOrigin = vert ? "50% 0" : "0 50%";
    track.appendChild(fill); el.appendChild(track);
    run(fill, vert ? [{ transform: "scaleY(0)" }, { transform: "scaleY(1)" }] : [{ transform: "scaleX(0)" }, { transform: "scaleX(1)" }], start, dur);

    // markers: dim on the track until the head reaches them, then lit (white disc, purple icon) with one pop
    var mks = [], ms = o.markerSize != null ? o.markerSize : 32 * sx;
    if (!vert && o.markers && o.markers.length) {
      o.markers.forEach(function (m, i) {
        var at = Math.max(start, Math.min(o.total, m.t)), px = (at - start) / dur * len;
        var k = document.createElement("div");
        k.className = "pl-mk" + (m.icon === "diamond" ? " pl-mk-dia" : "");
        k.setAttribute("data-marker", m.id || String(i + 1));
        k.style.cssText = "left:" + (px - ms / 2) + "px;top:" + (th / 2 - ms / 2) + "px;width:" + ms + "px;height:" + ms + "px";
        var ic = document.createElement("div"); ic.className = "pl-ic";
        ic.innerHTML = m.icon === "diamond" ? DIAMOND : (m.icon || "");
        k.appendChild(ic); el.appendChild(k); mks.push(k);
        if (m.icon === "diamond") run(k, [{ color: "var(--pl-mk)" }, { color: "var(--pl-fill)" }], at, 0.12, "ease-out");
        else run(k, [{ backgroundColor: "var(--pl-mk)", color: "var(--pl-mk-ic)" }, { backgroundColor: "var(--pl-fill)", color: "var(--pl-mk-lit)" }], at, 0.12, "ease-out");
        var pop = k.animate([{ transform: "scale(1)" }, { transform: "scale(1.3)", offset: 0.35 }, { transform: "scale(1)" }],
          { duration: 360, delay: at * 1000, fill: "none", easing: "ease-out", iterations: 1 });
        pop.pause(); anims.push(pop);
      });
    }
    if (hd > 0) {
      var head = document.createElement("div"); head.className = "pl-head";
      head.style.width = head.style.height = hd + "px";
      if (vert) { head.style.left = (th / 2 - hd / 2) + "px"; head.style.top = (-hd / 2) + "px"; }
      else { head.style.top = (th / 2 - hd / 2) + "px"; head.style.left = (-hd / 2) + "px"; }
      el.appendChild(head);
      run(head, vert ? [{ transform: "translateY(0)" }, { transform: "translateY(" + len + "px)" }]
                     : [{ transform: "translateX(0)" }, { transform: "translateX(" + len + "px)" }], start, dur);
    }

    // recap: the markers lift off the line into one centred strip of bigger tiles
    var strip = null;
    if (!vert && o.recap && mks.length) {
      var r = Object.assign({ y: 1250 * sy, size: 88 * sx, gap: 28 * sx, hold: 0.45 }, o.recap);
      strip = document.createElement("div");
      strip.className = "pl-strip";
      strip.setAttribute("aria-hidden", "true");
      strip.setAttribute("data-band", "visual");
      strip.setAttribute("data-own", r.own || "");
      var n = mks.length, wAll = n * r.size + (n - 1) * r.gap, sx0 = cw / 2 - wAll / 2;
      strip.style.cssText = "position:absolute;left:0;top:0;width:" + cw + "px;height:" + ch + "px;z-index:" + ((o.z != null ? o.z : 60) + 1) + ";pointer-events:none;opacity:0";
      root.appendChild(strip);
      run(strip, [{ opacity: 0 }, { opacity: 1 }], r.at, 0.001, "linear");
      if (r.until != null) run(strip, [{ opacity: 1 }, { opacity: 0 }], r.until - 0.18, 0.18, "ease-in", "forwards");
      o.markers.forEach(function (m, i) {
        var at = Math.max(start, Math.min(o.total, m.t)), lx = x0 + (at - start) / dur * len, ly = y;
        var tx = sx0 + i * (r.size + r.gap) + r.size / 2;
        var t = document.createElement("div");
        t.className = "pl-mk pl-tile" + (m.icon === "diamond" ? " pl-mk-dia" : "");
        t.style.cssText = "left:" + (tx - r.size / 2) + "px;top:" + (r.y - r.size / 2) + "px;width:" + r.size + "px;height:" + r.size + "px;" +
          "background:var(--pl-fill);color:var(--pl-mk-lit)";
        var ic = document.createElement("div"); ic.className = "pl-ic";
        ic.innerHTML = m.icon === "diamond" ? DIAMOND : (m.icon || "");
        t.appendChild(ic); strip.appendChild(t);
        var s0 = ms / r.size, dx = lx - tx, dy = ly - r.y;
        run(t, [{ transform: "translate(" + dx + "px," + dy + "px) scale(" + s0 + ")" }, { transform: "none" }], r.at + i * 0.06, r.hold, "cubic-bezier(.2,.8,.2,1)");
      });
      // the line's own markers step aside while the strip shows
      mks.forEach(function (k) { run(k, [{ opacity: 1 }, { opacity: 0 }], r.at, 0.001, "linear", "forwards"); });
      if (r.until != null) mks.forEach(function (k) { run(k, [{ opacity: 0 }, { opacity: 1 }], r.until, 0.001, "linear", "forwards"); });
    }

    anims.forEach(function (a) { a.pause(); });
    root.appendChild(el);
    return { el: el, animations: anims, markers: mks, strip: strip };
  }
  g.ProgressLine = { mount: mount, markersFrom: markersFrom };
})(window);

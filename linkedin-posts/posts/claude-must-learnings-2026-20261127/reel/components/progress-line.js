/*
 * progress-line.js - a reusable, continuous progress line for a vertical reel (HyperFrames / any WAAPI clock).
 *
 * One thin line fills from 0 to 100 % linearly over the reel's whole duration, with a dot riding the
 * leading end, so the reel always reads as moving and the viewer sees how much is left.
 *
 * Default placement (1080x1920, scaled to any canvas): the LEFT GUTTER, x 40, y 300 -> 1460, vertical,
 * filling top to bottom. Why there: Instagram covers the top (status bar, Reels header, y 0-250), the
 * right rail (like/comment/send/save, x 940+ from y 900) and the bottom (handle, caption, audio line,
 * scrubber, y 1500+). The left gutter is the only full-height strip nothing covers, and y 300-1460
 * stays inside the 4:5 feed crop (y 285-1635) and the 3:4 grid crop.
 *
 * Usage:
 *   <link rel="stylesheet" href="components/progress-line.css" />
 *   <script src="components/progress-line.js"></script>
 *   ProgressLine.mount(document.getElementById("root"), { total: 95.859, canvas: { w: 1080, h: 1920 } });
 *
 * Options (all optional except total; lengths are in canvas px at the given canvas size):
 *   total        reel length in seconds (required)
 *   canvas       { w, h }, default 1080x1920; the default geometry scales with it
 *   orientation  "vertical" (default) or "horizontal"
 *   x, y0, y1    vertical line: centre x and the span (default 40, 300, 1460 at 1080x1920)
 *   y, x0, x1    horizontal line: centre y and the span (no default placement; pass all three)
 *   thickness    line width, default 8 (2.7 px on a 360 px phone)
 *   head         dot diameter, default 22; 0 for none
 *   start        seconds at which the fill begins, default 0 (the fill ends at total)
 *   colors       { track, fill, head } override the CSS custom properties
 *   z            z-index, default 60 (above every scene and the captions)
 * Returns { el, animations }. Animations are created paused with absolute delays: a seeking clock
 * (HyperFrames' WAAPI adapter seeks document.getAnimations()) renders any frame from its time alone.
 * In a live browser preview call animations.forEach(a => a.play()).
 */
(function (g) {
  function mount(root, o) {
    o = o || {};
    if (!(o.total > 0)) throw new Error("ProgressLine: total (seconds) is required");
    var cw = (o.canvas && o.canvas.w) || 1080, ch = (o.canvas && o.canvas.h) || 1920;
    var sx = cw / 1080, sy = ch / 1920;
    var vert = (o.orientation || "vertical") === "vertical";
    var th = o.thickness != null ? o.thickness : 8 * sx;
    var hd = o.head != null ? o.head : 22 * sx;
    var start = o.start || 0, dur = Math.max(0.001, o.total - start);
    var len, el = document.createElement("div");
    el.className = "pl";
    el.setAttribute("aria-hidden", "true");
    if (vert) {
      var x = o.x != null ? o.x : 40 * sx, y0 = o.y0 != null ? o.y0 : 300 * sy, y1 = o.y1 != null ? o.y1 : 1460 * sy;
      len = y1 - y0;
      el.style.cssText = "left:" + (x - th / 2) + "px;top:" + y0 + "px;width:" + th + "px;height:" + len + "px";
    } else {
      if (o.y == null || o.x0 == null || o.x1 == null) throw new Error("ProgressLine: horizontal needs y, x0, x1");
      len = o.x1 - o.x0;
      el.style.cssText = "left:" + o.x0 + "px;top:" + (o.y - th / 2) + "px;width:" + len + "px;height:" + th + "px";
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
    var anims = [];
    var opt = { duration: dur * 1000, delay: start * 1000, easing: "linear", fill: "both", iterations: 1 };
    anims.push(fill.animate(vert ? [{ transform: "scaleY(0)" }, { transform: "scaleY(1)" }]
                                 : [{ transform: "scaleX(0)" }, { transform: "scaleX(1)" }], opt));
    if (hd > 0) {
      var head = document.createElement("div"); head.className = "pl-head";
      head.style.width = head.style.height = hd + "px";
      if (vert) { head.style.left = (th / 2 - hd / 2) + "px"; head.style.top = (-hd / 2) + "px"; }
      else { head.style.top = (th / 2 - hd / 2) + "px"; head.style.left = (-hd / 2) + "px"; }
      el.appendChild(head);
      anims.push(head.animate(vert ? [{ transform: "translateY(0)" }, { transform: "translateY(" + len + "px)" }]
                                   : [{ transform: "translateX(0)" }, { transform: "translateX(" + len + "px)" }], opt));
    }
    anims.forEach(function (a) { a.pause(); });
    root.appendChild(el);
    return { el: el, animations: anims };
  }
  g.ProgressLine = { mount: mount };
})(window);

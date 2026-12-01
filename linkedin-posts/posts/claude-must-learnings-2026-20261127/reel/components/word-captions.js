/*
 * word-captions.js - burned-in, word-synced captions for a vertical reel (HyperFrames / any WAAPI clock).
 *
 * Reads a voice timeline ({ beats: [{ id, start, vo_end, end, words: [{ w, start, end }] }] }, the shape
 * vo/build-vo.py writes) and pages it into one-line phrases. The words are the timeline's, verbatim and
 * in order; nothing is rewritten, only held out.
 *
 * Default look (v3, measured from the reference reel in inspiration-r3.md, Must fix 1): one line in a
 * solid box that hugs it, centred on the frame, box y 1424-1512 at 1080x1920. Phrase karaoke: a word
 * turns from the coming colour to white as it is spoken. The box exists only while a phrase is spoken;
 * between phrases there is no box at all.
 *
 * Usage:
 *   <script src="components/word-captions.js"></script>
 *   WordCaptions.mount(root, timeline, { skip: ["h1"], holdOut: { "1a": ["One:", "Claude", "Code"] } });
 *
 * Options (all optional):
 *   band       { cx, y, maxW, h } box centre x, box top, widest box, box height (540, 1424, 760, 88)
 *   size       56 font px; a page wider than maxW is set smaller, down to minSize 48
 *   font       "TAvD" (Avenir Next Demi Bold in the reel's @font-face)
 *   pad        [12, 24] box padding (y, x); radius 8
 *   maxChars   24, maxWords 5, minWords 2: one line, never wraps (a 24-character page sets at 53 px)
 *   gapBreak   0.5 s: a pause longer than this starts a new page
 *   lead       0.06 s: a page shows this early; hold 0.3 s: the last page stays after the voice
 *   gapClose   0.35 s: a page followed by a longer silence closes 0.15 s after its last word
 *   highlight  "phrase" (default; spoken white, coming dim) or "marker" (the spoken word on a white
 *              marker, the v2 look; kept for comparison)
 *   box        "hug" (default; the box hugs the line) or "bar" (a fixed full-width bar, maxW wide)
 *   colors     { box: "#2E1065", text: "#FFFFFF", coming: "#A27CF3", marker: "#FFFFFF", markerText: "#7C3AED" }
 *   skip       [beat ids with no caption at all]
 *   holdOut    { beatId: [words] }: words the scene already shows as a title or label. Each listed word
 *              removes its first remaining match in that beat (case and punctuation ignored); the page
 *              closes around the gap. A word on screen as a title is not captioned again.
 *   z          40
 * Returns { pages: [{ beat, text, t0, t1, words }], animations, layer }. All animations are paused with
 * fill "none" over an absolute interval, so a seek to any time shows exactly one page or none.
 * Each page carries data-band="caption" and data-own="<beat id>" for probe.mjs.
 */
(function (g) {
  var PUNCT = /[,.;:?!]$/;
  function norm(s) { return String(s).toLowerCase().replace(/[^a-z0-9@']/g, ""); }
  function chars(ws) { return ws.map(function (x) { return x.w; }).join(" ").length; }
  // phrases first (a comma, full stop, colon or a pause ends one), a one-word phrase joins the next, then
  // each phrase splits into the fewest pages of minWords-maxWords that fit maxChars, as even as possible
  function split(ph, o) {
    var n = ph.length, best = null;
    for (var lo = Math.min(o.minWords, n); lo >= 1 && !best; lo--) {
      for (var k = Math.ceil(n / o.maxWords); k <= n && !best; k++) {
        var dp = [], cut = [];
        for (var i = 0; i <= n; i++) { dp.push([]); cut.push([]); for (var j = 0; j <= k; j++) { dp[i].push(Infinity); cut[i].push(-1); } }
        dp[0][0] = 0;
        for (i = 1; i <= n; i++) for (j = 1; j <= k; j++) for (var m = Math.max(0, i - o.maxWords); m <= i - lo; m++) {
          if (dp[m][j - 1] === Infinity) continue;
          var c = chars(ph.slice(m, i)); if (c > o.maxChars && i - m > 1) continue;
          var v = Math.max(dp[m][j - 1], c);
          if (v < dp[i][j]) { dp[i][j] = v; cut[i][j] = m; }
        }
        if (dp[n][k] !== Infinity) {
          best = []; for (var a = n, b = k; b > 0; b--) { var mm = cut[a][b]; best.unshift(ph.slice(mm, a)); a = mm; }
        }
      }
    }
    return best || [ph];
  }
  function paginate(words, o) {
    var phrases = [], cur = [];
    words.forEach(function (w) {
      var prev = cur[cur.length - 1];
      if (prev && w.start - prev.end > o.gapBreak) { phrases.push(cur); cur = []; }
      cur.push(w);
      if (PUNCT.test(w.w)) { phrases.push(cur); cur = []; }
    });
    if (cur.length) phrases.push(cur);
    for (var k = 0; k < phrases.length - 1; k++) {
      if (phrases[k].length === 1) { phrases[k + 1] = phrases[k].concat(phrases[k + 1]); phrases.splice(k, 1); k--; }
    }
    if (phrases.length > 1 && phrases[phrases.length - 1].length === 1) {
      var last = phrases.pop(); phrases[phrases.length - 1] = phrases[phrases.length - 1].concat(last);
    }
    var pages = [];
    phrases.forEach(function (ph) { pages = pages.concat(split(ph, o)); });
    return pages;
  }
  function holdOut(words, list) {
    if (!list || !list.length) return words;
    var drop = {};
    list.forEach(function (h) {
      for (var i = 0; i < words.length; i++) if (!drop[i] && norm(words[i].w) === norm(h)) { drop[i] = 1; return; }
    });
    return words.filter(function (w, i) { return !drop[i]; });
  }
  function mount(root, tl, o) {
    o = Object.assign({ size: 56, minSize: 48, font: "TAvD", pad: [12, 24], radius: 8,
      maxChars: 24, maxWords: 5, minWords: 2, gapBreak: 0.5, lead: 0.06, hold: 0.3, gapClose: 0.35, z: 40,
      skip: [], holdOut: {}, highlight: "phrase", box: "hug" }, o || {});
    o.band = Object.assign({ cx: 540, y: 1424, maxW: 760, h: 88 }, o.band || {});
    o.colors = Object.assign({ box: "#2E1065", text: "#FFFFFF", coming: "#A27CF3", marker: "#FFFFFF", markerText: "#7C3AED" }, o.colors || {});
    var lh = o.band.h - 2 * o.pad[0];
    var layer = document.createElement("div");
    layer.className = "wc";
    layer.style.cssText = "position:absolute;left:0;top:" + o.band.y + "px;width:100%;height:" + o.band.h + "px;z-index:" + o.z + ";pointer-events:none";
    root.appendChild(layer);
    var out = [], anims = [];
    function run(el, kf, t0, t1) {
      var a = el.animate(kf, { duration: Math.max(1, (t1 - t0) * 1000), delay: t0 * 1000, fill: "none", easing: "linear", iterations: 1 });
      a.pause(); anims.push(a);
    }
    // the widest line this size holds inside the box: Avenir Next Demi Bold averages about 0.55 em a character
    var perChar = 0.55;
    tl.beats.forEach(function (b, bi) {
      if (o.skip.indexOf(b.id) >= 0 || !b.words || !b.words.length) return;
      var words = holdOut(b.words, o.holdOut[b.id]);
      if (!words.length) return;
      var next = tl.beats[bi + 1];
      var pages = paginate(words, o);
      pages.forEach(function (ws, pi) {
        var t0 = Math.max(b.start, ws[0].start - o.lead);
        var lastW = ws[ws.length - 1];
        var t1;
        if (pi + 1 < pages.length) {
          var nx = pages[pi + 1][0].start - o.lead;
          t1 = nx - lastW.end > o.gapClose ? lastW.end + 0.15 : nx;
        } else t1 = Math.min(b.vo_end + o.hold, b.end, next ? next.start : Infinity);
        t1 = Math.max(t1, t0 + 0.2);
        var n = chars(ws), inner = o.band.maxW - 2 * o.pad[1];
        var size = Math.max(o.minSize, Math.min(o.size, Math.floor(inner / (n * perChar))));
        var page = document.createElement("div");
        page.className = "wc-page";
        page.setAttribute("data-band", "caption");
        page.setAttribute("data-own", b.id);
        var boxCss = o.box === "bar"
          ? "left:" + (o.band.cx - o.band.maxW / 2) + "px;width:" + o.band.maxW + "px;box-sizing:border-box;text-align:center;"
          : "left:" + o.band.cx + "px;";
        page.style.cssText = "position:absolute;top:0;" + boxCss + "white-space:nowrap;opacity:0;padding:" + o.pad[0] + "px " + o.pad[1] + "px;" +
          "border-radius:" + o.radius + "px;background:" + o.colors.box + ";font-family:" + o.font + ";font-size:" + size + "px;line-height:" + lh + "px;" +
          "color:" + (o.highlight === "phrase" ? o.colors.coming : o.colors.text);
        ws.forEach(function (w, wi) {
          if (wi) page.appendChild(document.createTextNode(" "));
          var s = document.createElement("span");
          s.textContent = w.w;
          page.appendChild(s);
          var a0 = Math.max(t0, w.start);
          if (o.highlight === "phrase") {
            // spoken: the word turns white on its start and stays white for the rest of the page
            if (t1 > a0) run(s, [{ color: o.colors.text }, { color: o.colors.text }], a0, t1);
          } else {
            s.style.cssText = "display:inline-block;padding:0 10px;margin:0 -10px;border-radius:8px;line-height:" + (lh - 4) + "px";
            var a1 = wi + 1 < ws.length ? ws[wi + 1].start : t1;
            if (a1 > a0) run(s, [{ backgroundColor: o.colors.marker, color: o.colors.markerText }, { backgroundColor: o.colors.marker, color: o.colors.markerText }], a0, a1);
          }
        });
        layer.appendChild(page);
        var pd = Math.max(0.001, t1 - t0), fin = Math.min(0.4, 0.08 / pd), fo = Math.min(0.3, 0.06 / pd);
        var x = o.box === "bar" ? "" : "translateX(-50%) ";
        // the page settles from 94 % in place (a rise would dip the box below its band for the entry frames)
        run(page, [{ opacity: 0, transform: x + "scale(.94)" }, { opacity: 1, transform: x + "scale(1)", offset: fin },
                   { opacity: 1, transform: x + "scale(1)", offset: 1 - fo }, { opacity: 0, transform: x + "scale(1)" }], t0, t1);
        out.push({ beat: b.id, text: ws.map(function (x) { return x.w; }).join(" "), t0: t0, t1: t1, words: ws });
      });
    });
    return { pages: out, animations: anims, layer: layer };
  }
  g.WordCaptions = { mount: mount, paginate: paginate, holdOut: holdOut };
})(window);

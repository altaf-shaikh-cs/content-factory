/*
 * word-captions.js - burned-in, word-synced captions for a vertical reel (HyperFrames / any WAAPI clock).
 *
 * Reads a voice timeline ({ beats: [{ id, vo_end, end, words: [{ w, start, end }] }] }, the shape
 * vo/build-vo.py writes) and pages it: 2-4 words a page, at most maxChars characters so a page never
 * wraps, a page closes on a comma or full stop once it holds two words, and a pause over gapBreak
 * seconds starts a new page. The active word sits on a marker box from its start to the next word.
 * The words are the timeline's, verbatim and in order; nothing is rewritten.
 *
 * Usage:
 *   <script src="components/word-captions.js"></script>
 *   WordCaptions.mount(root, timeline, { band: { x0: 72, x1: 940, y: 1316 }, skip: ["h1"] });
 * Options: band {x0, x1, y} (y = top of the caption line), size 64, minSize 52 (a page that would
 *   otherwise leave one word alone is set smaller, down to this), lineHeight 88, font "TAvB",
 *   maxChars 24, maxWords 4, minWords 2, gapBreak 0.5, lead 0.06 (page shows this early),
 *   hold 0.35 (last page of a beat stays after the voice), colors {text, active, activeText}, z 40,
 *   skip [beat ids with no band caption].
 * Returns { pages: [{ beat, text, t0, t1 }], animations }. All animations are paused and use fill
 * "none" over an absolute interval, so a seek to any time shows exactly one page or none.
 */
(function (g) {
  var PUNCT = /[,.;:?!]$/;
  // phrases first (a comma, full stop, colon or a pause ends one), a one-word phrase ("One:") joins the
  // next, then each phrase splits into the fewest pages of minWords-maxWords that fit maxChars, as even
  // as possible (the longest page as short as it can be).
  function chars(ws) { return ws.map(function (x) { return x.w; }).join(" ").length; }
  function split(ph, o) {
    var n = ph.length, best = null;
    for (var lo = Math.min(o.minWords, n); lo >= 1 && !best; lo--) {
      for (var k = Math.ceil(n / o.maxWords); k <= n && !best; k++) {
        // dp[i][j]: best (smallest max chars) split of the first i words into j pages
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
  // a phrase that only splits into a one-word page stays whole and is set smaller (to minSize) instead
  function splitPhrase(ph, o) {
    var pages = split(ph, o);
    if (pages.length > 1 && pages.some(function (p) { return p.length < o.minWords; })) {
      var wide = Object.assign({}, o, { maxChars: Math.floor(o.maxChars * o.size / o.minSize) });
      var alt = split(ph, wide);
      if (!alt.some(function (p) { return p.length < o.minWords; })) return alt;
    }
    return pages;
  }
  function paginate(words, o) {
    var phrases = [], cur = [];
    words.forEach(function (w, i) {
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
    phrases.forEach(function (ph) { pages = pages.concat(splitPhrase(ph, o)); });
    return pages;
  }
  function mount(root, tl, o) {
    o = Object.assign({ band: { x0: 72, x1: 940, y: 1316 }, size: 64, lineHeight: 88, font: "TAvB",
      maxChars: 24, minSize: 52, maxWords: 4, minWords: 2, gapBreak: 0.5, lead: 0.06, hold: 0.35, z: 40, skip: [],
      colors: { text: "#FFFFFF", active: "#FFFFFF", activeText: "#7C3AED" } }, o || {});
    var layer = document.createElement("div");
    layer.className = "wc";
    layer.style.cssText = "position:absolute;left:" + o.band.x0 + "px;top:" + o.band.y + "px;width:" +
      (o.band.x1 - o.band.x0) + "px;height:" + o.lineHeight + "px;z-index:" + o.z + ";pointer-events:none";
    root.appendChild(layer);
    var out = [], anims = [];
    function run(el, kf, t0, t1) {
      var a = el.animate(kf, { duration: Math.max(1, (t1 - t0) * 1000), delay: t0 * 1000, fill: "none", easing: "linear", iterations: 1 });
      a.pause(); anims.push(a);
    }
    tl.beats.forEach(function (b, bi) {
      if (o.skip.indexOf(b.id) >= 0 || !b.words || !b.words.length) return;
      var next = tl.beats[bi + 1];
      var pages = paginate(b.words, o);
      pages.forEach(function (ws, pi) {
        var t0 = Math.max(b.start, ws[0].start - o.lead);
        var t1 = pi + 1 < pages.length ? Math.max(b.start, pages[pi + 1][0].start - o.lead)
                                       : Math.min(b.vo_end + o.hold, b.end, next ? next.start : Infinity);
        var page = document.createElement("div");
        page.className = "wc-page";
        page.style.cssText = "position:absolute;left:0;top:0;width:100%;text-align:center;white-space:nowrap;opacity:0;" +
          "font-family:" + o.font + ";font-size:" + Math.min(o.size, Math.floor(o.size * o.maxChars / chars(ws))) + "px;line-height:" + o.lineHeight + "px;color:" + o.colors.text;
        ws.forEach(function (w, wi) {
          if (wi) page.appendChild(document.createTextNode(" "));
          var s = document.createElement("span");
          s.textContent = w.w;
          s.style.cssText = "display:inline-block;padding:0 12px;margin:0 -12px;border-radius:12px;line-height:" + (o.lineHeight - 8) + "px";
          page.appendChild(s);
          var a0 = w.start, a1 = wi + 1 < ws.length ? ws[wi + 1].start : t1;
          var d = Math.max(0.001, a1 - a0), pop = Math.min(1, 0.1 / d);
          run(s, [{ backgroundColor: o.colors.active, color: o.colors.activeText, transform: "scale(1.06)" },
                  { backgroundColor: o.colors.active, color: o.colors.activeText, transform: "scale(1)", offset: pop },
                  { backgroundColor: o.colors.active, color: o.colors.activeText, transform: "scale(1)" }], a0, a1);
        });
        layer.appendChild(page);
        var pd = Math.max(0.001, t1 - t0), fin = Math.min(0.5, 0.08 / pd);
        run(page, [{ opacity: 0, transform: "translateY(10px)" }, { opacity: 1, transform: "none", offset: fin }, { opacity: 1, transform: "none" }], t0, t1);
        out.push({ beat: b.id, text: ws.map(function (x) { return x.w; }).join(" "), t0: t0, t1: t1 });
      });
    });
    return { pages: out, animations: anims, layer: layer };
  }
  g.WordCaptions = { mount: mount, paginate: paginate };
})(window);

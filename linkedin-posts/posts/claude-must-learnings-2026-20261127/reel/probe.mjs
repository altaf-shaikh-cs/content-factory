// Safe-zone probe for the reel and its cover. Seeks every WAAPI animation to each time (as HyperFrames'
// WAAPI adapter does) and checks, on what is actually painted:
//   safe     every word and painted box inside x 72-940, y 292-1512 (Instagram's top UI, right rail and
//            bottom overlay; the cover uses the same box, which is also inside the 3:4 grid crop)
//   floor    no word under 36 px on the 1080 canvas, transforms included (12 px on a 360 px phone);
//            a real screen ([data-probe=footage]) is footage and is exempt from the floor, not from the box
//   bands    each painted element stays inside its own band (data-band on an ancestor): logo 292-356,
//            header 380-444, visual 470-1384, line 1384-1416, caption 1424-1512 (x 160-920); "transit"
//            is a piece moving between bands and only has to stay in the safe box; an unbanded painted
//            element is a failure
//   overlap  no two words overlap (their ink cores, the middle 60 % of each line box)
//   caption  a visible caption page belongs to the beat being spoken
//   exits    one frame after each beat ends, nothing owned by it (data-own) is above 1 % opacity
// usage: [SHOT=out.png] node probe.mjs <html> <reel|cover> [--beats | t1 t2 ...]
//   --beats  probes every beat once it has settled (vo_start + 0.3 s, at least 0.9 s in), at its key hit
//            + 0.5 s (window.REEL_CUES), its voice midpoint and 0.2 s before its end, then runs the exit check
import { createRequire } from "node:module";
import path from "node:path";
const require = createRequire("/Users/altaf.shaikh/Code-Space/AI/content-factory/agents/video-gen/renderer/package.json");
const { chromium } = require("playwright-core");

const [html, kind, ...args] = process.argv.slice(2);
const SAFE = { x0: 72, x1: 940, y0: 292, y1: 1512 };
const BANDS = { logo: [292, 356], header: [380, 444], visual: [470, 1384], line: [1384, 1416], caption: [1424, 1512] };
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
const errors = [];
page.on("pageerror", (e) => errors.push(e.message));
await page.goto("file://" + path.resolve(html));
await page.evaluate(() => document.fonts.ready);
const fonts = await page.evaluate(() =>
  [["TFut", "CLAUDE"], ["TAvB", "Claude"], ["TAvD", "Claude"], ["TMono", "npm"], ["TMonoB", "npm"]].map(([f, s]) => {
    const c = document.createElement("canvas").getContext("2d");
    c.font = `100px ${f}, monospace`; const a = c.measureText(s + "iiiWWW").width;
    c.font = "100px monospace"; const b = c.measureText(s + "iiiWWW").width;
    return `${f}:${a !== b ? "applied" : "FALLBACK"}`;
  }));
console.log("fonts", fonts.join(" "));
if (errors.length) console.log("PAGEERROR", errors.join(" | "));

const tl = await page.evaluate(() => window.REEL_TIMELINE || null);
const cues = await page.evaluate(() => window.REEL_CUES || []);
const beatAt = (t) => (tl ? tl.beats.find((b) => t >= b.start && t < b.end) : null);
let times = [];
if (args[0] === "--beats" && tl) {
  for (const b of tl.beats) {
    const k = cues.find((c) => c.beat === b.id && c.kind === "key");
    const ts = [Math.max(b.vo_start + 0.3, b.start + 0.9), (b.vo_start + b.vo_end) / 2, b.end - 0.2];
    if (k) ts.push(k.t + 0.5);
    for (const t of ts) if (t < b.end - 0.05) times.push({ t: Math.round(t * 1000) / 1000, beat: b.id });
  }
  times.sort((a, b) => a.t - b.t);
} else times = (args.length ? args : ["0"]).map((x) => ({ t: Number(x), beat: beatAt(Number(x))?.id || "-" }));

let bad = 0;
for (const { t, beat } of times) {
  const r = await page.evaluate(({ t, SAFE, BANDS, kind }) => {
    document.getAnimations().forEach((a) => { a.pause(); a.currentTime = t * 1000; });
    const eff = (el) => {
      let op = 1;
      for (let e = el; e && e !== document.documentElement; e = e.parentElement) {
        const cs = getComputedStyle(e);
        op *= parseFloat(cs.opacity);
        if (cs.display === "none" || cs.visibility === "hidden") return 0;
        if (cs.clipPath && cs.clipPath.includes("100%")) return 0;
        const m = /opacity\(([\d.]+)\)/.exec(cs.filter || ""); if (m) op *= parseFloat(m[1]);
      }
      return op;
    };
    const clip = (el, rc) => {
      let x0 = rc.left, y0 = rc.top, x1 = rc.right, y1 = rc.bottom;
      for (let e = el.parentElement; e && e.id !== "root"; e = e.parentElement) {
        const cs = getComputedStyle(e);
        if (cs.overflow !== "visible" || e.classList.contains("dg")) {
          const p = e.getBoundingClientRect();
          x0 = Math.max(x0, p.left); y0 = Math.max(y0, p.top); x1 = Math.min(x1, p.right); y1 = Math.min(y1, p.bottom);
        }
      }
      return x1 - x0 < 1 || y1 - y0 < 1 ? null : { x0: Math.round(x0), y0: Math.round(y0), x1: Math.round(x1), y1: Math.round(y1) };
    };
    const painted = (el, cs) => {
      if (/^(IMG|svg|CANVAS)$/i.test(el.tagName)) return true;
      if ([...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) return true;
      if (el.id === "root") return false;
      if (cs.backgroundImage !== "none") return true;
      const bg = cs.backgroundColor; if (bg && !/rgba\(.*,\s*0\)$/.test(bg) && bg !== "transparent") return true;
      if (parseFloat(cs.borderTopWidth) > 0 && !/rgba\(.*,\s*0\)$/.test(cs.borderTopColor)) return true;
      return false;
    };
    const out = [], small = [], band = [], words = [], cap = [];
    const all = document.querySelectorAll("#root *, body > *:not(script)");
    for (const el of all) {
      if (el.closest("script,style,title") || (el.ownerSVGElement)) continue;
      const cs = getComputedStyle(el);
      if (!painted(el, cs)) continue;
      const op = eff(el); if (op < 0.05) continue;
      const rc0 = el.getBoundingClientRect(); if (rc0.width < 1 || rc0.height < 1) continue;
      if (rc0.right <= 0 || rc0.left >= 1080 || rc0.bottom <= 0 || rc0.top >= 1920) continue;
      const rc = clip(el, rc0); if (!rc) continue;
      const name = (el.id ? "#" + el.id : el.tagName.toLowerCase() + (el.className && typeof el.className === "string" ? "." + el.className.split(" ")[0] : "")) +
        (el.textContent.trim() ? ' "' + el.textContent.trim().slice(0, 24) + '"' : "");
      const it = { el: name, x0: rc.x0, x1: rc.x1, y0: rc.y0, y1: rc.y1 };
      // the progress line's head dot may overhang the left margin (x 60-72): no Instagram UI sits there
      const sx0 = el.closest("[data-band=line]") ? 60 : SAFE.x0;
      if (rc.x0 < sx0 - 1 || rc.x1 > SAFE.x1 + 1 || rc.y0 < SAFE.y0 - 1 || rc.y1 > SAFE.y1 + 1) out.push(it);
      if (kind === "reel") {
        const host = el.closest("[data-band]"), b = host && host.getAttribute("data-band");
        if (!b) band.push(Object.assign({ band: "none" }, it));
        else if (BANDS[b]) {
          const [y0, y1] = BANDS[b];
          const xs = b === "caption" ? [160, 920] : b === "line" ? [60, SAFE.x1] : [SAFE.x0, SAFE.x1];
          if (rc.y0 < y0 - 1 || rc.y1 > y1 + 1 || rc.x0 < xs[0] - 1 || rc.x1 > xs[1] + 1) band.push(Object.assign({ band: b }, it));
        }
        if (el.classList.contains("wc-page")) cap.push(el.getAttribute("data-own"));
      }
      // words: each text node's own boxes, with the size it is actually drawn at
      if (el.closest("[data-probe=footage]")) continue;
      for (const n of el.childNodes) {
        if (n.nodeType !== 3 || !n.textContent.trim()) continue;
        const sc = el.offsetWidth > 0 ? rc0.width / el.offsetWidth : 1;
        const px = parseFloat(cs.fontSize) * sc;
        const rg = document.createRange(); rg.selectNodeContents(n);
        for (const q of rg.getClientRects()) {
          if (q.width < 1) continue;
          // clipped to what its overflow-hidden ancestors (and an odometer's window) let through
          const w = { t: n.textContent.trim().slice(0, 24), x0: Math.max(q.left, rc.x0), x1: Math.min(q.right, rc.x1), y0: Math.max(q.top, rc.y0), y1: Math.min(q.bottom, rc.y1), px: Math.round(px), op };
          if (w.x1 - w.x0 < 1 || w.y1 - w.y0 < 1) continue;
          words.push(w);
          if (px < 35.5) small.push({ t: w.t, px: w.px });
        }
      }
    }
    const overlap = [];
    for (let i = 0; i < words.length; i++) for (let j = i + 1; j < words.length; j++) {
      const a = words[i], b = words[j];
      if (a.t === b.t) continue; // a lit copy laid over its own word (chain badges, tool tags)
      if (a.op < 0.5 || b.op < 0.5) continue; // one of them is fading out or still a ghost
      // compare the ink core (the middle 60 % of each line box), not the font's full ascent and descent
      const core = (w) => { const h = w.y1 - w.y0; return [w.y0 + 0.2 * h, w.y1 - 0.2 * h]; };
      const [ay0, ay1] = core(a), [by0, by1] = core(b);
      const ix = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0), iy = Math.min(ay1, by1) - Math.max(ay0, by0);
      if (ix > 3 && iy > 2) overlap.push(a.t + " x " + b.t);
    }
    return { n: words.length, out, small, band, overlap, cap };
  }, { t, SAFE, BANDS, kind });
  const capBad = kind === "reel" && tl ? r.cap.filter((c) => c !== beatAt(t)?.id) : [];
  const n = r.out.length + r.small.length + r.band.length + r.overlap.length + capBad.length;
  bad += n;
  console.log(`t=${t.toFixed(2)} beat=${beat} words=${r.n} outside=${r.out.length} under36=${r.small.length} band=${r.band.length} overlap=${r.overlap.length}` +
    (capBad.length ? ` caption-leak=${capBad.join(",")}` : "") +
    (r.out.length ? " out:" + JSON.stringify(r.out.slice(0, 4)) : "") + (r.small.length ? " small:" + JSON.stringify(r.small.slice(0, 4)) : "") +
    (r.band.length ? " band:" + JSON.stringify(r.band.slice(0, 4)) : "") + (r.overlap.length ? " overlap:" + JSON.stringify(r.overlap.slice(0, 4)) : ""));
}

// exits: one frame after each beat's end, everything it owns is gone
if (kind === "reel" && tl && args[0] === "--beats") {
  const order = tl.beats.map((b) => b.id);
  let lingering = 0;
  for (const b of tl.beats.slice(0, -1)) {
    const t = b.end + 1 / 30 + 0.001;
    const left = await page.evaluate(({ t, id, order }) => {
      document.getAnimations().forEach((a) => { a.pause(); a.currentTime = t * 1000; });
      const last = (own) => { const p = own.split("-"); const e = p[p.length - 1]; return e === "h2" ? "h3" : e; };
      const res = [];
      for (const el of document.querySelectorAll("[data-own]")) {
        const own = el.getAttribute("data-own"); if (!own || last(own) !== id) continue;
        let op = 1;
        for (let e = el; e && e !== document.documentElement; e = e.parentElement) op *= parseFloat(getComputedStyle(e).opacity);
        if (op > 0.01) res.push((el.id ? "#" + el.id : el.className) + "@" + op.toFixed(2));
      }
      return res;
    }, { t, id: b.id, order });
    lingering += left.length;
    console.log(`exit ${b.id} t=${t.toFixed(3)} ${left.length ? "LINGERS " + left.join(" ") : "clean"}`);
  }
  bad += lingering;
}
if (process.env.SHOT) { await page.screenshot({ path: process.env.SHOT }); console.log("shot", process.env.SHOT); }
await browser.close();
if (errors.length) bad++;
console.log(bad ? `FAIL ${bad}` : "PASS");
process.exit(bad ? 1 : 0);

// Safe-zone probe: seeks every WAAPI animation to each time and lists the words whose box leaves the
// storyboard's content box (x 72-940, y 260-1480; the cover uses x 72-1008, y 300-1620).
// usage: [SHOT=out.png] node probe.mjs <html> <box: reel|cover> <t1> <t2> ...  (SHOT screenshots the last time)
import { createRequire } from "node:module";
import path from "node:path";
const require = createRequire("/Users/altaf.shaikh/Code-Space/AI/content-factory/agents/video-gen/renderer/package.json");
const { chromium } = require("playwright-core");

const [html, kind, ...ts] = process.argv.slice(2);
const box = kind === "cover" ? { x0: 72, x1: 1008, y0: 300, y1: 1620 } : { x0: 72, x1: 940, y0: 260, y1: 1480 };
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto("file://" + path.resolve(html));
await page.evaluate(() => document.fonts.ready);
const fonts = await page.evaluate(() =>
  [["TFut", "CLAUDE"], ["TAvB", "Claude"], ["TAvD", "Claude"], ["TMono", "npm"], ["TMonoB", "npm"]].map(([f, s]) => {
    const c = document.createElement("canvas").getContext("2d");
    c.font = `100px ${f}, monospace`; const a = c.measureText(s + "iiiWWW").width;
    c.font = "100px monospace"; const b = c.measureText(s + "iiiWWW").width;
    return `${f}:${[...document.fonts].find((x) => x.family.replace(/"/g, "") === f)?.status}:${a !== b ? "applied" : "FALLBACK"}`;
  }));
console.log("fonts", fonts.join(" "));
let bad = 0;
for (const t of ts.length ? ts.map(Number) : [0]) {
  const r = await page.evaluate(({ t, box }) => {
    document.getAnimations().forEach((a) => { a.pause(); a.currentTime = t * 1000; });
    const words = [], out = [];
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = w.nextNode())) {
      if (!n.textContent.trim() || n.parentElement.closest("script,style,title")) continue;
      const el = n.parentElement;
      let op = 1;
      for (let e = el; e && e !== document.documentElement; e = e.parentElement) {
        const cs = getComputedStyle(e);
        op *= parseFloat(cs.opacity);
        if (cs.display === "none" || cs.visibility === "hidden") op = 0;
        if (cs.clipPath && cs.clipPath.includes("100%")) op = 0;
      }
      if (op < 0.05) continue;
      const dg = el.closest(".dg"), clip = dg ? dg.getBoundingClientRect() : null;
      const rg = document.createRange(); rg.selectNodeContents(n);
      for (const rc of rg.getClientRects()) {
        if (rc.width < 1) continue;
        if (clip && (rc.bottom <= clip.top + 1 || rc.top >= clip.bottom - 1)) continue;
        if (rc.right <= 0 || rc.left >= 1080 || rc.bottom <= 0 || rc.top >= 1920) continue; // parked off canvas, not on screen
        const it = { t: n.textContent.trim().slice(0, 28), x0: Math.round(rc.left), x1: Math.round(rc.right), y0: Math.round(rc.top), y1: Math.round(rc.bottom), size: getComputedStyle(el).fontSize };
        words.push(it);
        if (it.x0 < box.x0 || it.x1 > box.x1 || it.y0 < box.y0 || it.y1 > box.y1) out.push(it);
      }
    }
    const small = words.filter((x) => parseFloat(x.size) < 36);
    return { n: words.length, out, small };
  }, { t, box });
  bad += r.out.length + r.small.length;
  console.log(`t=${t} words=${r.n} outside=${r.out.length} under36=${r.small.length}` +
    (r.out.length ? " " + JSON.stringify(r.out) : "") + (r.small.length ? " small:" + JSON.stringify(r.small) : ""));
}
if (process.env.SHOT) { await page.screenshot({ path: process.env.SHOT }); console.log("shot", process.env.SHOT); }
await browser.close();
console.log(bad ? `FAIL ${bad}` : "PASS");
process.exit(bad ? 1 : 0);

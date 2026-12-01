// Key-frame stills straight from the composition (no render): seeks every WAAPI animation to each time
// and screenshots it, then the caller downsizes to 360 px. Prints page errors.
// usage: node shots.mjs <html> <out-dir> <t1> <t2> ...
import { createRequire } from "node:module";
import path from "node:path";
import fs from "node:fs";
const require = createRequire("/Users/altaf.shaikh/Code-Space/AI/content-factory/agents/video-gen/renderer/package.json");
const { chromium } = require("playwright-core");
const [html, out, ...ts] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
page.on("pageerror", (e) => console.log("PAGEERROR", e.message));
page.on("console", (m) => { if (m.type() === "error") console.log("CONSOLE", m.text()); });
await page.goto("file://" + path.resolve(html));
await page.evaluate(() => document.fonts.ready);
for (const t of ts.map(Number)) {
  await page.evaluate((t) => document.getAnimations().forEach((a) => { a.pause(); a.currentTime = t * 1000; }), t);
  await page.screenshot({ path: path.join(out, `t${t.toFixed(2).padStart(6, "0")}.png`) });
}
await browser.close();
console.log("shots", ts.length);

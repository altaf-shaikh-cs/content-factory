// Export the composition's sound cues for the mix: every REEL_CUES entry of kind "sfx", with its time on
// the reel clock, read from index.html itself so the mix never drifts from the key hits.
// usage: node audio/cues.mjs  -> audio/cues.json   (audio/mix.py reads it; content-lead owns both)
import { createRequire } from "node:module";
import fs from "node:fs";
import path from "node:path";
const require = createRequire("/Users/altaf.shaikh/Code-Space/AI/content-factory/agents/video-gen/renderer/package.json");
const { chromium } = require("playwright-core");
const here = path.dirname(new URL(import.meta.url).pathname);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto("file://" + path.resolve(here, "..", "index.html"));
const cues = await page.evaluate(() => (window.REEL_CUES || []).filter((c) => c.kind === "sfx"));
await browser.close();
fs.writeFileSync(path.join(here, "cues.json"), JSON.stringify(cues, null, 1));
console.log(`cues: ${cues.length} sfx -> audio/cues.json`);

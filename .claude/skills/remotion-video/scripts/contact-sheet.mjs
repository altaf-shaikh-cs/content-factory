#!/usr/bin/env node
// contact-sheet.mjs — render sample frames of a composition and tile them into one image
// so a whole video can be reviewed with a single look.
//
//   node <SKILL_DIR>/scripts/contact-sheet.mjs [--comp Main] [--per-scene 2]
//        [--frames 0,45,90] [--count 12 --duration 600] [--cols 4] [--scale 0.5]
//        [--out out/contact-sheet.jpg]
//
// Frame choice, first match wins: --frames; --count (evenly spaced, needs --duration
// unless timeline.json exists); else from src/generated/timeline.json, `--per-scene N`
// samples per scene (default 2: at 45% and 92% of each scene — the "settled" moment and
// the exit, which catch both layout and transition bugs).
// Prints a frame → scene map so a broken cell can be traced to its scene.

import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync } from "node:fs";
import { join, resolve } from "node:path";

const args = {};
const argv = process.argv.slice(2);
for (let i = 0; i < argv.length; i++) {
  if (!argv[i].startsWith("--")) continue;
  const n = argv[i + 1];
  args[argv[i].slice(2)] = n && !n.startsWith("--") ? (i++, n) : true;
}
const root = process.cwd();
const tlPath = join(root, "src/generated/timeline.json");
const tl = existsSync(tlPath) ? JSON.parse(readFileSync(tlPath, "utf8")) : null;
const comp = args.comp ?? tl?.id ?? "Main";
const cols = Number(args.cols ?? 4);
const scale = Number(args.scale ?? 0.5);
const out = resolve(root, args.out ?? "out/contact-sheet.jpg");

let picks; // [{frame, label}]
if (args.frames) {
  picks = String(args.frames).split(",").map((f) => ({ frame: Number(f), label: `f${f}` }));
} else if (args.count) {
  const total = Number(args.duration ?? tl?.durationInFrames);
  if (!total) die("--count needs --duration <frames> when there is no timeline.json");
  const n = Number(args.count);
  picks = Array.from({ length: n }, (_, k) => Math.round(((k + 0.5) / n) * (total - 1))).map((f) => ({ frame: f, label: `f${f}` }));
} else if (tl) {
  const per = Number(args["per-scene"] ?? 2);
  const marks = per === 1 ? [0.55] : per === 2 ? [0.45, 0.92] : Array.from({ length: per }, (_, k) => (k + 0.5) / per);
  picks = tl.order.flatMap((id) => {
    const s = tl.scenes[id];
    return marks.map((m) => ({ frame: s.from + Math.min(s.durationInFrames - 1, Math.round(s.durationInFrames * m)), label: `${id}@${Math.round(m * 100)}%` }));
  });
} else {
  die("no timeline.json — pass --frames or --count/--duration");
}
picks = picks.filter((p, i, all) => all.findIndex((q) => q.frame === p.frame) === i).sort((a, b) => a.frame - b.frame);

const dir = join(root, "out/contact-frames");
rmSync(dir, { recursive: true, force: true });
mkdirSync(dir, { recursive: true });
const r = spawnSync(
  "npx",
  ["remotion", "render", comp, dir, `--frames=${picks.map((p) => p.frame).join(",")}`, "--image-format=jpeg", `--scale=${scale}`, "--log=error"],
  { cwd: root, stdio: ["ignore", "inherit", "inherit"] },
);
if (r.status !== 0) die("remotion render failed — fix the error above (often a runtime exception in one scene)");

const files = readdirSync(dir).filter((f) => /\.(jpe?g|png)$/.test(f)).sort((a, b) => num(a) - num(b));
if (!files.length) die("no frames were rendered");
const rows = Math.ceil(files.length / cols);
const blanks = rows * cols - files.length;
// Label each cell (frame + scene) when a font is available, then tile in frame order.
// (drawtext needs an ffmpeg built with libfreetype — Homebrew's default build lacks it.)
const hasDrawtext = spawnSync("ffmpeg", ["-hide_banner", "-filters"], { encoding: "utf8" }).stdout?.includes(" drawtext ");
const font = hasDrawtext
  ? ["/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"].find(existsSync)
  : null;
files.forEach((f, i) => {
  const src = join(dir, f);
  const dst = join(dir, `cell-${String(i).padStart(3, "0")}.jpg`);
  const label = `${picks[i]?.frame ?? ""}  ${picks[i]?.label ?? ""}`.replace(/\\/g, "").replace(/'/g, "").replace(/:/g, "\\:").replace(/%/g, "\\%");
  const vf = font ? `drawtext=fontfile=${font}:text='${label}':x=12:y=12:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.65:boxborderw=6` : "null";
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", src, "-vf", vf, "-q:v", "3", dst]);
});
mkdirSync(resolve(out, ".."), { recursive: true });
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", "1", "-pattern_type", "glob", "-i", join(dir, "cell-*.jpg"),
  "-vf", `tile=${cols}x${rows}:padding=6:color=0x111111`, "-frames:v", "1", "-q:v", "3", out]);
rmSync(dir, { recursive: true, force: true });

console.log(`contact sheet → ${out} (${files.length} frames, ${cols}x${rows}${blanks ? `, ${blanks} empty` : ""})`);
picks.forEach((p, i) => console.log(`  cell ${String(i + 1).padStart(2)}  frame ${String(p.frame).padStart(5)}  ${p.label}`));

function num(f) { return Number((f.match(/(\d+)\.\w+$/) ?? [0, 0])[1]); }
function die(m) { console.error(`contact-sheet: ${m}`); process.exit(1); }

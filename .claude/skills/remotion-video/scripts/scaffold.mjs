#!/usr/bin/env node
// scaffold.mjs — install the remotion-video kit into a Remotion project.
//
//   node <SKILL_DIR>/scripts/scaffold.mjs [--force] [--no-install]
//
// Run from the project root, after `npx create-video@latest --yes --blank --no-tailwind`.
//   • adds @remotion/media, @remotion/transitions, @remotion/google-fonts (npx remotion add)
//   • copies templates/src/** (theme, motion, components, Video, Root) — existing files
//     are kept unless --force; the untouched blank scaffold (MyComp) is replaced
//   • writes an example plan.json if none exists, creates public/audio/{vo,sfx}
//   • runs timeline.mjs so the project typechecks and Studio opens immediately

import { execFileSync, spawnSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { dirname, join, relative } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const TPL = join(HERE, "../templates");
const root = process.cwd();
const force = process.argv.includes("--force");
const pkgPath = join(root, "package.json");
if (!existsSync(pkgPath)) die("no package.json — run from a Remotion project root");
const pkg = JSON.parse(readFileSync(pkgPath, "utf8"));
const deps = { ...pkg.dependencies, ...pkg.devDependencies };
if (!deps.remotion) die("this is not a Remotion project (no `remotion` dependency)");

if (!process.argv.includes("--no-install")) {
  const need = ["@remotion/media", "@remotion/transitions", "@remotion/google-fonts"].filter((d) => !deps[d]);
  if (need.length) {
    console.log(`scaffold: adding ${need.join(", ")}`);
    const r = spawnSync("npx", ["remotion", "add", ...need], { cwd: root, stdio: "inherit" });
    if (r.status !== 0) die("npx remotion add failed");
  }
}

// Replace the untouched blank scaffold.
const blank = join(root, "src/Composition.tsx");
if (existsSync(blank) && readFileSync(blank, "utf8").includes('id="MyComp"')) {
  rmSync(blank);
  rmSync(join(root, "src/Root.tsx"), { force: true });
  console.log("scaffold: removed the blank MyComp scaffold");
}

const copied = [];
const kept = [];
walk(join(TPL, "src")).forEach((src) => {
  const rel = relative(TPL, src);
  const dst = join(root, rel);
  if (existsSync(dst) && !force) return kept.push(rel);
  mkdirSync(dirname(dst), { recursive: true });
  cpSync(src, dst);
  copied.push(rel);
});
console.log(`scaffold: copied ${copied.length} file(s)${kept.length ? `, kept ${kept.length} existing (use --force to overwrite)` : ""}`);

mkdirSync(join(root, "public/audio/vo"), { recursive: true });
mkdirSync(join(root, "public/audio/sfx"), { recursive: true });

const planPath = join(root, "plan.json");
if (!existsSync(planPath)) {
  writeFileSync(planPath, JSON.stringify(EXAMPLE_PLAN(), null, 2) + "\n");
  console.log("scaffold: wrote example plan.json — replace it with the storyboard's scenes");
}

const gi = join(root, ".gitignore");
const ignore = existsSync(gi) ? readFileSync(gi, "utf8") : "";
const add = ["out/", ".media-tts/"].filter((l) => !ignore.split("\n").includes(l));
if (add.length) writeFileSync(gi, ignore.replace(/\n?$/, "\n") + add.join("\n") + "\n");

execFileSync("node", [join(HERE, "timeline.mjs")], { cwd: root, stdio: "inherit" });
console.log("scaffold: done — open Studio with `npx remotion studio`");

function walk(dir) {
  return readdirSync(dir).flatMap((f) => {
    const p = join(dir, f);
    return statSync(p).isDirectory() ? walk(p) : [p];
  });
}

function EXAMPLE_PLAN() {
  return {
    id: "Main",
    title: "Example",
    fps: 30,
    width: 1920,
    height: 1080,
    targetSeconds: 12,
    transition: { type: "fade", frames: 12 },
    voice: { provider: "auto", voice: null },
    music: { source: "synth", mood: "tech", bpm: 112, file: "audio/bgm.wav", volume: 0.22, duckTo: 0.09 },
    voLead: 0.35,
    voTail: 0.45,
    scenes: [
      { id: "s01-hook", seconds: 3.5, title: "Make something worth watching" },
      { id: "s02-proof", seconds: 5, title: "Proof goes here", transitionIn: { type: "slide", frames: 14, direction: "from-right" } },
      { id: "s03-close", seconds: 3.5, title: "Close on one idea" },
    ],
  };
}

function die(m) {
  console.error(`scaffold: ${m}`);
  process.exit(1);
}

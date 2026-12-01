#!/usr/bin/env node
// tts.mjs — per-scene voiceover for a Remotion project, driven by plan.json.
//
//   node <SKILL_DIR>/scripts/tts.mjs [--plan plan.json] [--provider auto|media-use|elevenlabs|say]
//                                    [--voice <id>] [--only s01-hook,s03-proof] [--force]
//
// Reads plan.json `scenes[].vo` (scenes without `vo` are skipped) and writes
//   public/audio/vo/<scene-id>.(mp3|wav)
//   public/audio/vo/vo.json   { provider, voice, lines: { <id>: { file, seconds, words? } } }
//
// Provider order for `auto`:
//   1. media-use     — the shared HyperFrames audio engine (HeyGen → ElevenLabs → Kokoro),
//                      used when the skill is installed; gives word timings for captions.
//   2. elevenlabs    — direct REST call when $ELEVENLABS_API_KEY is set.
//   3. say           — macOS built-in voices (offline; always available on a Mac).
// Voice: --voice, else plan.voice.voice, else the provider's default.

import { execFileSync, spawnSync } from "node:child_process";
import { copyFileSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { fileURLToPath } from "node:url";
import { extname, join, resolve } from "node:path";

const args = parseArgs(process.argv.slice(2));
const root = process.cwd();
const planPath = resolve(root, args.plan ?? "plan.json");
if (!existsSync(planPath)) die(`no plan at ${planPath} — run from the project root`);
const plan = JSON.parse(readFileSync(planPath, "utf8"));
const only = args.only ? new Set(String(args.only).split(",")) : null;
const lines = (plan.scenes ?? [])
  .filter((s) => typeof s.vo === "string" && s.vo.trim())
  .filter((s) => !only || only.has(s.id))
  .map((s) => ({ id: s.id, text: s.vo.trim() }));
if (!lines.length) {
  console.log("tts: no scene has `vo` text — nothing to voice (silent or music-only video)");
  process.exit(0);
}

const outDir = join(root, "public/audio/vo");
mkdirSync(outDir, { recursive: true });
const manifestPath = join(outDir, "vo.json");
const manifest = existsSync(manifestPath) ? JSON.parse(readFileSync(manifestPath, "utf8")) : { lines: {} };
const todo = args.force ? lines : lines.filter((l) => !manifest.lines?.[l.id] || manifest.lines[l.id].text !== l.text);
if (!todo.length) {
  console.log("tts: every line is already voiced with the current text (use --force to redo)");
  process.exit(0);
}

// ───────────────────────────────────────────────────────────── providers
function available(p) {
  if (p === "media-use") return existsSync(mediaUseEngine());
  if (p === "elevenlabs") return !!process.env.ELEVENLABS_API_KEY;
  if (p === "say") return process.platform === "darwin" && has("say") && has("ffmpeg");
  return false;
}

function mediaUseEngine() {
  return process.env.MEDIA_USE_DIR
    ? join(process.env.MEDIA_USE_DIR, "audio/scripts/audio.mjs")
    : fileURLToPath(new URL("../../media-use/audio/scripts/audio.mjs", import.meta.url)); // sibling skill
}

const PROVIDERS = {
  async "media-use"(todo, voice) {
    const work = join(root, ".media-tts");
    rmSync(join(work, "audio_meta.json"), { force: true }); // --only merges into an existing --out
    mkdirSync(work, { recursive: true });
    const req = { provider: "auto", lines: todo.map(({ id, text }) => ({ id, text })), bgm: { mode: "none" } };
    if (voice) req.voice = voice;
    writeFileSync(join(work, "audio_request.json"), JSON.stringify(req, null, 2));
    const r = spawnSync(
      "node",
      // The engine treats --hyperframes as its project root (assets/, .media/), so point it
      // at the scratch dir and copy the finished files into public/.
      [mediaUseEngine(), "--request", join(work, "audio_request.json"), "--hyperframes", work, "--out", join(work, "audio_meta.json"), "--only", "tts", "--no-bgm"],
      { cwd: work, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] },
    );
    if (r.status !== 0) throw new Error((r.stderr || r.stdout || "engine exited non-zero").trim());
    const meta = JSON.parse(readFileSync(join(work, "audio_meta.json"), "utf8"));
    const results = [];
    for (const { id, text } of todo) {
      const v = (meta.voices ?? []).find((x) => x.id === id);
      if (!v?.path) throw new Error(`engine returned no voice for ${id}: ${(r.stdout || "").trim().split("\n").slice(-3).join(" | ")}`);
      const src = resolve(work, v.path);
      const file = `${id}${extname(src) || ".wav"}`;
      copyFileSync(src, join(outDir, file));
      results.push({ id, text, file, seconds: v.duration_s ?? probe(join(outDir, file)), words: v.words });
    }
    return { results, voice: meta.voice_id };
  },

  async elevenlabs(todo, voice) {
    const voiceId = voice ?? "21m00Tcm4TlvDq8ikWAM"; // "Rachel", ElevenLabs' stock default
    const results = [];
    for (const { id, text } of todo) {
      const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}`, {
        method: "POST",
        headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY, "Content-Type": "application/json", Accept: "audio/mpeg" },
        body: JSON.stringify({ text, model_id: "eleven_multilingual_v2", voice_settings: { stability: 0.5, similarity_boost: 0.75, style: 0.3 } }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status} ${await res.text()}`);
      const file = `${id}.mp3`;
      writeFileSync(join(outDir, file), Buffer.from(await res.arrayBuffer()));
      results.push({ id, text, file, seconds: probe(join(outDir, file)) });
    }
    return { results, voice: voiceId };
  },

  async say(todo, voice) {
    const v = voice ?? "Samantha";
    const rate = args.rate ?? plan.voice?.rate ?? 185; // words per minute
    const results = [];
    for (const { id, text } of todo) {
      const aiff = join(tmpdir(), `rv-${process.pid}-${id}.aiff`);
      execFileSync("say", ["-v", v, "-r", String(rate), "-o", aiff, text]);
      const file = `${id}.wav`;
      // Trim leading/trailing silence so scene timing reflects speech, then 48k stereo.
      execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", aiff,
        "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "48000", "-ac", "2", join(outDir, file)]);
      rmSync(aiff, { force: true });
      results.push({ id, text, file, seconds: probe(join(outDir, file)) });
    }
    return { results, voice: v };
  },
};

// ───────────────────────────────────────────────────────────── helpers
function probe(file) {
  const out = execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", file], { encoding: "utf8" });
  return Number.parseFloat(out.trim());
}

function has(bin) {
  return spawnSync("which", [bin], { stdio: "ignore" }).status === 0;
}

function parseArgs(argv) {
  const out = {};
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (!a.startsWith("--")) continue;
    const key = a.slice(2);
    const next = argv[i + 1];
    if (next === undefined || next.startsWith("--")) out[key] = true;
    else { out[key] = next; i++; }
  }
  return out;
}

function die(msg) {
  console.error(`tts: ${msg}`);
  process.exit(1);
}

// Run last: PROVIDERS and helpers above must be initialized first.
await run();

async function run() {
  const requested = args.provider ?? plan.voice?.provider ?? "auto";
  const voice = args.voice ?? plan.voice?.voice ?? null;
  const order = requested === "auto" ? ["media-use", "elevenlabs", "say"] : [requested];

  let done = null;
  for (const provider of order) {
    if (!available(provider)) continue;
    try {
      done = await PROVIDERS[provider](todo, voice);
      manifest.provider = provider;
      manifest.voice = voice ?? done.voice ?? "default";
      break;
    } catch (err) {
      console.error(`tts: ${provider} failed — ${err.message.split("\n")[0]}`);
      if (requested !== "auto") process.exit(1);
    }
  }
  if (!done) die(`no TTS provider worked (tried ${order.join(", ")})`);

  for (const r of done.results) {
    manifest.lines[r.id] = { file: `audio/vo/${r.file}`, seconds: r.seconds, text: r.text, ...(r.words ? { words: r.words } : {}) };
    console.log(`voiced ${r.id} → public/audio/vo/${r.file} (${r.seconds.toFixed(2)}s, ${manifest.provider})`);
  }
  writeFileSync(manifestPath, JSON.stringify(manifest, null, 2) + "\n");
  console.log(`tts: wrote ${done.results.length} line(s); manifest public/audio/vo/vo.json`);
}

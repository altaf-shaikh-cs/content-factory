---
name: remotion-video
description: >
  Creative-director workflow for motion graphics and videos built with Remotion (React): brief →
  storyboard → voiceover, music and SFX → scene-by-scene build → contact-sheet review → MP4. Use when
  the user explicitly asks for Remotion ("make this in Remotion", "Remotion motion graphic", "Remotion
  explainer / promo / benchmark video"), when the working project is already a Remotion project
  (`remotion.config.ts`, `@remotion/*` deps), or to replicate a reference video's style in Remotion.
  Orchestrates TTS (media-use/HeyGen/Kokoro, ElevenLabs, macOS say), synthesized or sourced music
  and SFX, generated images and other MCP tools. Without an explicit Remotion choice, video requests
  go to /hyperframes, the default framework.
---

# Remotion video — creative-director workflow

Remotion renders video from React: every frame is a pure function of `useCurrentFrame()`. This skill
is the **orchestration layer** on top of it. It turns an idea into a finished, sound-designed MP4 the
way the HyperFrames workflows do: brief, storyboard, audio, frames, review, render. Remotion API
detail belongs to Remotion's official skill (see § API knowledge). This skill owns the process, the
creative doctrine and the tooling under `scripts/` and `templates/`.

`<SKILL_DIR>` is this skill's directory. `<PROJECT>` is the Remotion project root. Run every script
from `<PROJECT>`.

## 0. Route by project state (first match wins)

| State | Action |
| --- | --- |
| A specific edit to an existing Remotion project ("make the title bigger", "swap scene 3's color") | Make the edit. If it touches timing or voice, re-run `tts.mjs`, then `timeline.mjs`. No intake. |
| A specific operation: preview, render, still, contact sheet, upgrade | Do only that (§ 7 and `references/review-and-render.md`). |
| `BRIEF.md` + `plan.json` exist | Resume at the first step whose gate isn't met. Ask no brief questions. |
| A Remotion project exists, no `BRIEF.md` | New video inside it: run intake (§ 1), then scaffold into the same project. |
| Fresh request | Run the full workflow from § 1. |
| The user wants HyperFrames, or named no framework | Hand off to `/hyperframes`. To port Remotion source to HyperFrames, use `/hyperframes`, which owns that route. |

## The workflow

Steps 1, 3 and 6 are user gates: wait for an answer in collaborative mode. In autonomous mode
("just build it", "surprise me"), post the same summary as a heads-up and keep going. Every other
step runs without asking.

### 1. Intake → `BRIEF.md` (user gate)

Read `references/brief-and-storyboard.md` § Intake. Ask only what the request leaves open, one
question per field, with the recommended option first: the **message** (the one thing the viewer
must leave with), **audience and destination** (which sets the aspect ratio: 16:9 for YouTube and
B-roll, 9:16 for Shorts and Reels, 1:1 for feeds), **length**, **brand** (hex codes, fonts, logo),
**voice** (narrated or not, and which voice), **music** (mood, or none), and a **reference video**
(strongly recommended, since the model composes far better from a reference than from adjectives).
Lazy prompts produce lazy videos, so push for specifics. Confirm one summary, then write `BRIEF.md`.

**Gate:** `BRIEF.md` exists and was confirmed (autonomous mode: the heads-up was posted).

### 2. Setup and design system

1. **Project.** If no Remotion project exists, scaffold one in `videos/<kebab-topic>/` (or in the
   current folder when it is empty):
   `npx create-video@latest --yes --blank --no-tailwind <dir> && cd <dir> && npm i`
2. **Kit.** `node <SKILL_DIR>/scripts/scaffold.mjs` adds `@remotion/media`,
   `@remotion/transitions` and `@remotion/google-fonts`. It copies the theme, the motion presets
   and the components (`SceneShell`, `KineticTitle`, `CountUp`, `BarCompare`, `Captions`, `Sfx`,
   `Music`, `Background`), writes an example `plan.json`, and generates the timeline. It never
   overwrites existing files without `--force`.
3. **Preview.** Start Studio now and keep it open, so the user watches the video take shape:
   `npx remotion studio --no-open`. Open the printed URL in the in-app browser
   (`mcp__Claude_Browser__preview_start` with that URL).
4. **Reference.** If the user gave a reference video, run
   `bash <SKILL_DIR>/scripts/analyze-reference.sh <file>` and follow
   `references/reference-video.md` to write `STYLE.md`: pacing, type treatment, layout grammar,
   palette and motion signature.
5. **Design system.** Rewrite `src/theme.ts` from the brief: brand hex codes mapped to roles (`bg`,
   `surface`, `ink`, `muted`, `accent`, `accent2`), and display/body/mono fonts loaded through
   `@remotion/google-fonts`. With no brand, choose a palette that fits the topic. Scenes read
   `THEME` only and never hard-code a color or font.

**Gate:** Studio is running, `src/theme.ts` reflects the brief, and `STYLE.md` exists when a
reference was given.

### 3. Storyboard → `STORYBOARD.md` + `plan.json` (user gate)

Read `references/brief-and-storyboard.md` § Storyboard and `references/motion-design.md`. Write
`STORYBOARD.md`, one block per scene: purpose, VO line, on-screen text, focal element, layout,
shot sequence, motion, transition in, and SFX cues. Mirror it in `plan.json`, the machine copy with
scene ids, planned seconds, `vo`, `transitionIn`, music, and voice. The story order comes from
narrative design, not from the order of the source text: lead with the hook, give value before
evidence, and land one idea per scene. Present the plan as a proposal (scene list, VO, one-line
visual per scene) and loop until it is approved.

**Gate:** the user approved the scene plan, and `plan.json` matches `STORYBOARD.md`.

### 4. Audio: voice → timing → music → SFX

Read `references/audio.md`. In order:

1. `node <SKILL_DIR>/scripts/tts.mjs` voices every scene that has a `vo` line. In `auto` mode the
   provider order is media-use (HeyGen, then ElevenLabs, then local Kokoro, with word timings), then
   ElevenLabs direct, then macOS `say`. Pass `--voice` when the user named a voice or tone.
2. `node <SKILL_DIR>/scripts/timeline.mjs --music` syncs timing, and real voice duration always
   wins. It writes `src/generated/timeline.ts`, `SceneSeries.tsx`, `Compositions.tsx` and stubs for
   any new scenes, and when `music.source` is `synth` it renders `public/audio/bgm.wav` at the exact
   total length. Re-run it after every change to `plan.json` or any re-voiced line, and never
   hand-edit generated files.
3. Music: synthesized (`synth_audio.py bgm`), resolved from a catalog (`/media-use`
   `resolve --type bgm`), or generated by a connected music MCP. `Music.tsx` ducks the bed under
   every VO line automatically.
4. SFX: run `python3 <SKILL_DIR>/scripts/synth_audio.py kit --dir public/audio/sfx` for the
   synthesized set (whoosh, swish, pop, click, tick, riser, impact, ding, glitch, sparkle, typing,
   bass-drop), or use `/media-use` or the `remotion.media` library. Place cues with
   `<Sfx name at />` inside scenes, 1–2 frames before the visual hit.

A silent video (no `vo` and `music.source: "none"`) skips this step except for `timeline.mjs`.

**Gate:** `timeline.mjs` exits 0, its table shows every voiced scene, and `npx tsc --noEmit` passes.

### 5. Build the scenes

Each scene lives in `src/scenes/<Component>.tsx` and renders inside `<SceneShell id>`, which paints
the ground, places the VO at its synced offset, and applies the safe area. Build each scene from its
storyboard block, and pace every reveal against `scene(id).vo.from` and the scene's length so the
frame develops across its full duration instead of front-loading and then freezing. Use the patterns
in `references/scene-recipes.md` and the rules in `references/motion-design.md`.

- **Five or more scenes:** dispatch one sub-agent per scene in parallel, using the worker brief in
  `references/scene-worker.md`. Each worker writes only its own scene file.
- **Generated assets** (images, icons, logos, 3D renders, footage): read
  `references/orchestration.md`. Detect the connected tools, generate into `public/`, and reference
  the files with `staticFile()`.
- **Non-negotiables:** all motion comes from `useCurrentFrame()` (CSS transitions and animations
  don't render). Randomness uses `random(seed)`, never `Math.random`. Every timed component gets
  `premountFor={fps}`. Fonts load only through `@remotion/google-fonts` or `loadFont`.

**Gate:** every scene file has replaced its stub, and `npx tsc --noEmit` and `npx eslint src` pass.

### 6. Review (user gate)

Read `references/review-and-render.md`. Run `node <SKILL_DIR>/scripts/contact-sheet.mjs`. It renders
two frames per scene (the settled moment and the exit) and tiles them, and you Read the image. Fix
anything broken first: overflow, collisions, empty frames, unreadable text, off-brand color. Then run
the self-critique pass in that reference. Present the contact sheet and the Studio link, and ask one
question: render now, or what should change? Revisions target scenes by id.

**Gate:** the contact sheet is clean, and the user approved (autonomous mode: the sheet ships with
the delivery).

### 7. Render

Run `npx remotion render <plan.id> out/<name>.mp4` (add `--crf 18` for a master, or `--codec prores`
for an edit handoff). Normalize loudness for the web, since the raw mix lands around −20 LUFS:
`ffmpeg -i out/<name>.mp4 -c:v copy -af loudnorm=I=-14:TP=-1:LRA=11 -ar 48000 out/<name>-final.mp4`.
Check the result with
`ffprobe -v error -show_entries format=duration out/<name>.mp4`. Deliver the path, the duration and
the contact sheet.

**Gate:** the MP4 exists and its duration matches the timeline.

## API knowledge

For any Remotion API question (transitions, `calculateMetadata`, captions, Lottie, Three.js, maps,
light leaks, `HtmlInCanvas` effects, Lambda rendering), use Remotion's official skill when it is
installed (`/remotion-best-practices`, from `npx skills add remotion-dev/skills`). Otherwise fetch the
docs directly: every page has a Markdown twin, such as `https://www.remotion.dev/docs/transitions.md`.
Install packages with `npx remotion add <pkg>` so versions match the project. Never guess an API
signature; check it.

## Files

| Path | Role |
| --- | --- |
| `scripts/scaffold.mjs` | Install the kit into a Remotion project (idempotent). |
| `scripts/tts.mjs` | Voice each scene's `vo` into `public/audio/vo/` and write `vo.json`. |
| `scripts/timeline.mjs` | `plan.json` + VO durations → `src/generated/*` + stubs; `--music` synthesizes the bed. |
| `scripts/synth_audio.py` | numpy-only BGM (6 moods) and 12 SFX, as 48 kHz WAV. |
| `scripts/contact-sheet.mjs` | Render sample frames and tile them for one-look review. |
| `scripts/analyze-reference.sh` | Specs, cuts, shot lengths and frame grids from a reference video. |
| `templates/src/**` | Theme, motion presets, components, `Video.tsx`, `Root.tsx`. |
| `references/brief-and-storyboard.md` | Intake questions, `BRIEF.md`, `STORYBOARD.md`, `plan.json` schema. |
| `references/motion-design.md` | Motion doctrine: easing, pacing, typography, composition. |
| `references/scene-recipes.md` | Copyable scene patterns (stat hit, list cascade, mask reveal, camera push…). |
| `references/audio.md` | Voice, music, SFX and captions: providers, timing, mixing levels. |
| `references/orchestration.md` | Level-2 production: image, music and voice generators, Blender, MCP detection. |
| `references/reference-video.md` | Turning a reference video into `STYLE.md`. |
| `references/scene-worker.md` | The brief for a per-scene sub-agent. |
| `references/review-and-render.md` | Contact-sheet review, self-critique checklist, render options. |

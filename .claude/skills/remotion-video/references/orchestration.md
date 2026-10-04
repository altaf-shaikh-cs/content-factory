# Level 2: Claude as orchestrator

Remotion plus code gives level-1 motion graphics: typography, shapes, data, synth audio. Level 2
connects external generators so the video carries assets code can't draw:

- illustrations and photography
- professional narration
- composed music
- 3D renders
- generated footage

You direct each tool, freeze its output into `public/`, and composite everything in Remotion.

## 1. Detect what's connected (once per project)

Check the available tools and skills before planning assets. Don't promise a capability that isn't
there.

| Capability | Look for | Fallback |
| --- | --- | --- |
| Images, icons, logos | `/media-use` (`resolve --type image\|icon\|logo`); an image-generation MCP (for example Figma Weave: `weave_find_model` / `weave_run_model`); `/figma` for design assets | SVG and CSS drawn in code |
| Voice | `/media-use` (HeyGen/Kokoro); an ElevenLabs MCP or `$ELEVENLABS_API_KEY` | macOS `say` |
| Music | a music-generation MCP; `/media-use resolve --type bgm` | `synth_audio.py bgm` |
| SFX | `/media-use resolve --type sfx`; remotion.media | `synth_audio.py kit` |
| 3D | a Blender MCP (scene building + render); `@remotion/three` for real-time 3D | CSS 3D transforms |
| Footage | a video-generation MCP; the user's clips | motion graphics only |
| Brand | `/figma` (tokens, logo); the user's brand guide; for Contentstack, the `contentstack-brand-guidelines` skill | ask the user for hex codes |

Use `ToolSearch` to find deferred MCP tools by keyword (`image generate`, `blender`, `music`,
`elevenlabs`). If a capability would clearly lift the brief and isn't connected, say what it would
add once, and keep building with the fallback.

## 2. Plan assets in the storyboard

For every generated asset, the scene block names its file path, its purpose, and the prompt or
intent:

```markdown
- asset: public/img/sun-cutaway.png — "flat editorial illustration of the Sun with Earth for
  scale, Vox explainer style, cream paper background, no text" (16:9, 2048px)
```

Prompt rules for generated images:

- Write the art direction into every prompt, not just the subject: style, palette hexes from
  `theme.ts`, lighting, composition, and empty space where text will go.
- Never ask a generator for text inside the image. Remotion sets all type.
- Ask for transparent PNGs for cut-outs (or remove the background with `/media-use`), and plain
  backgrounds for plates.
- Generate every asset in one style pass, so the set looks like one artist made it.

## 3. Freeze, then composite

- Save every output under `public/` (`img/`, `audio/`, `video/`, `3d/`) and reference it with
  `staticFile()`. Never point a scene at a remote, expiring URL.
- Images use `<Img>` (or `<CanvasImage>`) and get motion in Remotion: Ken Burns
  (`scale` 1→1.08 on `EASE.sine`), parallax layers, mask reveals, depth-of-field via `filter: blur`
  on background layers.
- Footage uses `<Video>` from `@remotion/media`, muted unless its sound matters. Trim it with
  `trimBefore` / `trimAfter`.
- Blender renders come in as an image sequence or an MP4, played with `<Video>`, or as a PNG
  sequence via `<Img src={staticFile(`3d/frame-${String(frame).padStart(4, "0")}.png`)} />`.
  Render at the composition fps and size. Composite type and data on top in Remotion, never baked
  into the render.
- Record each asset's provenance (tool, prompt, date) in `BRIEF.md` → `## Assets` so it can be
  regenerated.

## 4. Typical level-2 pipelines

- **Explainer (Vox-style):** script, then TTS, then `timeline.mjs`. Generated editorial
  illustrations per scene, each animated with parallax and mask reveals, plus labels and callouts
  in code, plus a generated music bed.
- **Product promo:** a capture of the site or app (screenshots via the browser tools or
  `/media-use`), placed in device frames drawn in code, with kinetic type over a punchy music track
  whose beats set the cuts.
- **3D hero:** Blender MCP builds and renders the hero object turntable to `public/3d/`, Remotion
  composites the title, specs and transitions, and SFX hits land on the camera moves.

The script carries the video. Weak VO is the most common flaw in orchestrated videos, so draft it,
critique it against the brief's message, and tighten it before voicing. Re-voicing after the scenes
are built costs a timeline re-sync, and every reveal timed to a word moves with it.

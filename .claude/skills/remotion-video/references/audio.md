# Audio: voice, music, SFX, captions

A motion graphic without sound reads as a draft. Plan audio in the storyboard (a `vo` line, a music
mood, SFX cues per scene) and build it before the scenes, because real voice timing drives scene
length.

## Voice: `scripts/tts.mjs`

```bash
node <SKILL_DIR>/scripts/tts.mjs                      # voice every scene with a `vo` line
node <SKILL_DIR>/scripts/tts.mjs --voice am_michael   # pick a voice (provider-specific id)
node <SKILL_DIR>/scripts/tts.mjs --only s03-close --force   # re-voice one line
node <SKILL_DIR>/scripts/tts.mjs --provider say --voice "Daniel" --rate 175
```

| Provider | When | Voice ids | Word timings |
| --- | --- | --- | --- |
| `media-use` (auto, first) | The `/media-use` skill is installed. Internally HeyGen (signed in), then ElevenLabs (key), then Kokoro (local) | HeyGen ids; Kokoro `af_heart`, `af_bella`, `am_michael`, `am_adam`, `bf_emma`, `bm_george`… | yes |
| `elevenlabs` | `$ELEVENLABS_API_KEY` is set | ElevenLabs voice id | no |
| `say` | macOS fallback, always available | `say -v '?'` (Samantha, Daniel, Flo, Eddy…) | no |

- Without a stated preference, use the remembered voice (`/media-use` prefs) or the provider default,
  and name the voice you used in the summary.
- Files land in `public/audio/vo/<scene-id>.(wav|mp3)`, indexed by `public/audio/vo/vo.json`. A line
  whose text has not changed is skipped, so re-runs are cheap.
- Never put an API key in a file in the repo. Keys come from the environment (or `/secure-env`).
- A connected voice MCP (for example an ElevenLabs MCP) also works. Write each file to
  `public/audio/vo/<id>.mp3` and add the line to `vo.json` by hand (`file`, `seconds` from
  `ffprobe`, `text`). `timeline.mjs` only needs that manifest.

Script-writing for the ear: short sentences, one idea each, and numbers written the way they are
spoken ("eighty-two percent" reads better than "82.4%" for some engines). Keep each scene's VO under
about 2.6 words per second of scene length.

## Timing: `scripts/timeline.mjs`

The scene length is the larger of:

- the planned `seconds`
- `voLead` + VO length + max(`voTail`, the outgoing transition)

The total length subtracts the transition overlaps. The output is `src/generated/timeline.ts`:

```ts
scene("s02-proof")
// → { from, durationInFrames, transitionIn, vo: { src, from, durationInFrames, words } }
```

Inside a scene, `vo.from` is the frame where speech starts, and
`vo.from + word.start * fps` is the frame a given word is spoken. Use that to land a reveal on its
word. `SceneShell` places the VO for you.

## Music

| Option | How |
| --- | --- |
| Synth (default, offline) | `"music": { "source": "synth", "mood": "tech", "bpm": 112 }`, then `timeline.mjs --music`. Moods: tech, calm, epic, playful, dark, corporate. Change `seed` for a different arrangement. |
| Catalog | `npx hyperframes media-use resolve --type bgm --intent "<mood>" --project .`, then copy the file to `public/audio/bgm.mp3` and set `"source": "file", "file": "audio/bgm.mp3"` |
| Music-generation MCP | Generate at least the total length + 1 s, save it to `public/audio/`, and set `source: "file"` |
| User's track | Put it in `public/audio/` and set `source: "file"`. Consider cutting scenes on its beats: `npx hyperframes beats <file>`, or find onsets with ffmpeg |

`Music.tsx` plays the bed at `volume` (0.22), ducks to `duckTo` (0.09) under every VO line with
0.25 s ramps, and fades out over the last second. With no VO, raise `volume` to 0.5–0.7.

## SFX

- **Synth kit:** `python3 <SKILL_DIR>/scripts/synth_audio.py kit --dir public/audio/sfx` writes
  whoosh, swish, pop, click, tick, riser, impact, ding, glitch, sparkle, typing and bass-drop.
- **Catalog:** `npx hyperframes media-use resolve --type sfx --intent "soft ui click" --project .`,
  then copy the result to `public/audio/sfx/<name>.wav`.
- **Hosted:** `<Sfx name="https://remotion.media/whoosh.wav" at={…} />`. The remotion.media library
  also has whip, page-turn, switch, mouse-click, shutter-modern, ding and others.

Place cues inside the scene: `<Sfx name="whoosh" at={start - 2} volume={0.4} />`.

| Visual | Cue |
| --- | --- |
| Slide or wipe transition | whoosh or swish, starting 2–4 frames before |
| Text or number lands | pop or tick |
| Big reveal | riser into impact |
| Hero number settles | ding |
| Typing | typing |
| Error or glitch frame | glitch |
| Logo | impact or sparkle |

Levels: VO is the reference. SFX sits at 0.3–0.6 and music at 0.2 ducked to 0.09. Fewer cues hit
harder than more.

## Captions

Captions come from the word timings (media-use or Kokoro):

```tsx
<Captions id="s02-proof" />
```

Render it inside the scene. It shows 4-word pages with the active word in the accent color. With the
`say` or ElevenLabs providers there are no word timings. In that case, transcribe the VO with
`/media-use` (`references/audio.md` → transcribe), or use `@remotion/captions` with the official
captions rule. Burned-in captions are recommended for 9:16 destinations, where most viewing is
muted.

## Loudness

The mix comes out quiet: around −20 LUFS integrated. After rendering, normalize for the web:

```bash
ffmpeg -i out/video.mp4 -c:v copy -af loudnorm=I=-14:TP=-1:LRA=11 -ar 48000 out/video-final.mp4
```

Use −14 LUFS for YouTube and social, and −16 for podcasts or presentations.

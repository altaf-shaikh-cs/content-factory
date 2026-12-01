# Brief, storyboard and plan.json

## Intake

Check first what the request already answers. An answer the user gave is locked. An inference is
not an answer: propose it as the recommended option. Ask one question per open field, recommended
option first, with a one-clause reason. Prefer the AskUserQuestion tool and group up to four
questions per call.

| Field | Why it matters | Default when the user says "you pick" |
| --- | --- | --- |
| **Message**: the one sentence the viewer leaves with | Every scene must serve it | Derive it from the subject and state it back |
| **Audience + destination** | Sets the aspect ratio, pacing and text density | YouTube B-roll: 1920×1080 @30 |
| **Length** | Sets the scene count (about 1 scene per 3–5 s) | 15–20 s for motion graphics, 45–90 s for explainers |
| **Brand**: hex codes, fonts, logo | Sets `theme.ts` | A topic-fit palette, Space Grotesk + Inter |
| **Voice**: none, or which voice and tone | Narration drives timing | Narrated, neutral and warm (Kokoro `af_heart` / `am_michael`, or HeyGen default) |
| **Music**: mood, or none | Sets energy and BPM | Synth bed matched to tone |
| **Reference video** | The biggest lever on quality | Ask once, and recommend supplying one |
| **Data and facts** | Benchmarks and numbers must be correct | Research them and cite sources in `BRIEF.md` |

Push back on vague creative direction ("make it premium", "the best video you can"). Translate it
into decisions: which reference, what pace, which palette, what typography. Then confirm one summary
that keeps what the user stated separate from what you inferred, before writing anything.

Facts in the video (benchmarks, prices, dates) need a source. Research them, and record each source
and its date under `## Sources` in `BRIEF.md`. A wrong number on screen is the worst possible bug.

## BRIEF.md

```markdown
---
title: Opus vs Sonnet benchmarks
format: 1920x1080@30
length_s: 20
voice: none            # or: "kokoro:am_michael", "heygen:<id>", "say:Samantha", "elevenlabs:<id>"
music: synth:tech@112  # or: none | media-use:"<query>" | file:public/audio/x.mp3 | mcp:<tool>
reference: reference/ref.mp4
mode: collaborative    # or autonomous
---
## Message
## Audience & destination
## Brand            (hex codes with roles, fonts, logo path)
## Must include     (facts, lines, assets the user insisted on)
## Avoid
## Sources
## Stated vs inferred
```

## Storyboard

`STORYBOARD.md` is the human document, and the proposal the user approves.

```markdown
---
duration_s: 20
format: 1920x1080@30
music: synth tech 112bpm, builds at s03
---
## Video direction
One paragraph on the whole film: the arc (setup → tension → payoff), the palette usage (accent
only on the winning number), the motion signature (fast masked text reveals, slow camera
drift), and the transition grammar (slides forward in act 1, a single iris at the reveal).

## s01-hook · 3.0s
- purpose: stop the scroll; pose the question
- vo: "Two models. One question."
- on-screen: "Opus vs Sonnet" (hero), "Which one wins?" (sub)
- focal: the "vs", which splits the frame
- layout: centered hero; names on either side of a vertical rule
- shot: 0.0 rule draws top→bottom · 0.3 names mask-rise from the rule outward · 1.2 "vs" pops (back ease) + pop sfx · 2.2 subline fades up
- motion: EASE.out on names, EASE.back on "vs", ambient 2% push-in
- transition_in: —
- sfx: riser under 0–1.2s, pop at 1.2s
```

Rules:

- **One idea per scene.** If a scene has two focal elements, split it into two scenes.
- **Write the shot sequence with times.** Reveals land on the VO words they illustrate. A scene must
  develop across its full length: no front-loading, then freezing for three seconds.
- **The hook comes in the first 1.5 s.** Open on a question, a striking number, or motion. Never open
  on a logo.
- **The ending lands.** Close on one line plus a hold of at least 1 s. Add a CTA or logo only if the
  brief asks for one.
- **Pacing.** Match the reference's average shot length (`shots.txt`). Without a reference, aim for
  2.5–4 s per scene in promos and 4–7 s in explainers, and vary it: the slowest scene should be about
  2× the fastest.

## plan.json

`plan.json` is the machine copy of the storyboard. `timeline.mjs` reads it.

```jsonc
{
  "id": "Main",                       // composition id of the full video
  "title": "Opus vs Sonnet",
  "fps": 30, "width": 1920, "height": 1080,
  "targetSeconds": 20,                // timeline warns if the cut lands >15% off
  "transition": { "type": "fade", "frames": 12 },   // default between scenes
  "voice": { "provider": "auto", "voice": null, "rate": 185 },   // rate: macOS say only
  "music": { "source": "synth", "mood": "tech", "bpm": 112, "key": "A", "seed": 7,
             "file": "audio/bgm.wav", "volume": 0.22, "duckTo": 0.09 },
  "voLead": 0.35,                     // s of silence before VO starts in a scene
  "voTail": 0.45,                     // s after VO ends (raised to cover the next transition)
  "scenes": [
    { "id": "s01-hook", "seconds": 3, "title": "Opus vs Sonnet",
      "vo": "Two models. One question." },
    { "id": "s02-coding", "seconds": 4, "component": "CodingBars",
      "transitionIn": { "type": "slide", "frames": 14, "direction": "from-right" } },
    { "id": "s03-close", "seconds": 3, "transitionIn": { "type": "cut" } }
  ]
}
```

- `id` is kebab-case and unique, and is also the scene's composition id. `component` defaults to the
  PascalCase of the id (`s01-hook` → `S01Hook`).
- `transitionIn.type` is one of `fade`, `slide`, `wipe`, `flip`, `clock-wipe`, `iris` or `cut`.
  `direction` (for slide, wipe and flip) is `from-left`, `from-right`, `from-top` or `from-bottom`.
  A transition must be shorter than both neighbouring scenes.
- `seconds` is a floor. A longer VO stretches the scene, which the table marks with `*`.
- `music.source` is `synth`, `file` or `none`. With `file`, put the track at `public/<file>`.

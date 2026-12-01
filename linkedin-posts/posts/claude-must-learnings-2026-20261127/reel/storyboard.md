# Reel storyboard: Claude is not a chat box (iteration 1)

Altaf, 2026-11-29: post the locked round-6 carousel on Instagram as a Reel instead of the image
carousel. The topics play as one flow with motion graphics, lighter and more fun than the slides. The
carousel gives the structure; every round-6 payoff visual becomes one fast animated beat.

Words: content-lead. Motion, layout and render: design-lead. Every on-screen line maps to a row in
[../04-fact-check.md](../04-fact-check.md); the row is named per beat. No emoji, no em dash, no
statistic, and no company or internal tool name. Nothing is posted; Altaf posts it himself.

## Spec

| | |
|---|---|
| Canvas | 1080x1920 (9:16), 30 fps, H.264 (yuv420p, high profile), `+faststart` |
| Length | 38.0 s: the hook 3.0 s, six features at 5.0 s each, the close 5.0 s |
| Exports | `exports/reel-v1.mp4` and `exports/cover-v1.png` (1080x1920) |
| Palette | `classic`, the Instagram theme: the `CLASSIC` dict in [../deck-r6.py](../deck-r6.py) (`DECK_THEME=classic`): page `#7C3AED`, grid `#8445EF`, frames `#2E1065`, light `#C4B5FD`, white type. Two colours, no gradient, no glow, no third hue (the carousel playbook, section 7) |
| Type | as the deck: Futura Condensed ExtraBold for the hook and feature names, Avenir Next Demi/Bold for lines, Menlo for anything typed into Claude. Nothing under 36 px on the 1080 canvas (12 px on a 360 px phone) |
| Source art | the round-6 classic SVGs in `../exports/round-6-classic/svg/` are live text and shapes: lift their components (03 one screen, 05 dashboard, 07 timeline, 08 meter, 10 kit, 13 two lanes, 14 close) rather than redraw them |

### Safe zones (keep every word and every key visual inside)

| Edge | Keep clear | Why |
|---|---|---|
| Top | 0 to 250 px | status bar, the Reels header, the camera and follow controls |
| Bottom | 1500 to 1920 px | handle, caption, audio line and the progress scrubber |
| Right | 940 to 1080 px, from y 900 down | like, comment, share, save and more buttons |
| Left | 0 to 72 px | edge |

Content box: **x 72 to 940, y 260 to 1480**. The background grid and colour run full bleed; only words
and key visuals are boxed. The six-segment progress bar sits at y 270 (inside the box), one segment
per feature, the carousel's progress idiom.

**Cover (3:4 grid crop):** the profile grid shows the centre 1080x1440 (y 240 to 1680). Every word on
the cover sits inside x 72 to 1008, y 300 to 1620, so it reads in the grid and in the full 9:16.

## Hook (0.0 to 3.0 s)

| Option | On screen | Verdict |
|---|---|---|
| **A (chosen)** | **CLAUDE IS NOT A CHAT BOX.** then *6 features to learn before 2026 ends* | The carousel's title and a claim the visual proves in the first second: the chat bubble breaks open into six features. The caption's first line already says "Stop using Claude Code like a chat box", so A does not repeat the caption word for word |
| B | STOP USING CLAUDE LIKE A CHAT BOX. | A strong command, but it is the caption's first line; reel and caption would say the same thing twice |
| C | 6 CLAUDE FEATURES TO LEARN BEFORE 2026 ENDS | A count promise with no tension; a listicle hook that does not break the pattern |

Motion: a white chat bubble with three typing dots lands centre at 0.0 (the scroll stopper is the
bubble, the most familiar Claude shape). The title slams in over it on the first beat. At 1.0 s the
bubble cracks and bursts into six chips (Claude Code, Artifacts, Scheduled tasks, Connectors, Plugins,
Background subagents), which fan into a stack. The subline enters at 1.5 s. At 3.0 s the first chip
flies to the top and becomes feature 1's label (the cut is the chip, not a wipe).

Facts: the title and subline are the carousel cover (no claim); the six names are rows 1 to 6.

## Beats

Each feature beat is 5.0 s: **+0.0** the label snaps in (number and name) and the progress segment
lights · **+0.3** the one line · **+0.5 to +3.5** the payoff visual animates, with its key hit on
**+2.0** · **+3.5 to +4.5** hold on the finished visual · **+4.5** exit into the next label. The label
and line stay on screen for at least 3.5 s, so each reads in under 1.5 s per line.

| # | Time (s) | Label | The one line | Payoff visual: the motion | Key hit | Fact rows |
|---|---|---|---|---|---|---|
| 0 | 0.0 to 3.0 | (hook) | CLAUDE IS NOT A CHAT BOX. / 6 features to learn before 2026 ends | bubble lands, cracks, six chips fan out | 1.0 bubble breaks | 1 to 6 |
| 1 | 3.0 to 8.0 | 01 CLAUDE CODE | Editor, terminal, browser. One window. | Three panels (Editor with code lines, Terminal with a passing test, Browser with a page) fly in from the left, the bottom and the right and snap into one frame (slide 03's one-screen window); a white tick lands on the terminal | 5.0 panels snap | R5-10, R5-02, R5-03 |
| 2 | 8.0 to 13.0 | 02 ARTIFACTS | Ask for a thing, not an answer. | A CSV strip types in (`date, branch, minutes, status`, four rows) under a prompt chip `Make it a dashboard`; the rows fold away and the dashboard builds itself: three KPI tiles pop in on a 0.1 s stagger and their values roll up, the line chart draws left to right, the slowest-branch bars grow. A small `sample data` tag is on screen whenever a number is | 10.0 tiles pop | 2, R6-03, R6-04 |
| 3 | 13.0 to 18.0 | 03 SCHEDULED TASKS | Runs in the cloud. Laptop closed. | `/schedule daily PR review at 9am` types into a prompt chip; below it slide 07's morning strip: a clock ticks 08:00 (laptop closed) to 09:00, where a cloud card pulses "PR review runs", then 09:30 the laptop opens on "review waiting" with a tick. A small `every day` repeat mark | 15.0 clock hits 09:00 | 3, R4-13, R6-06 |
| 4 | 18.0 to 23.0 | 04 CONNECTORS | Claude knows your whole stack. | Slide 08's power-up meter: six chips (GitHub, Jira, Sentry, Slack, Google Drive, Gmail) snap into their slots one by one on 0.25 s steps while the meter's cells fill beside them; the last chip tops it out at FULL STACK. Plain wordmarks in the body face, neutral icons, no logos | 20.0 meter full | 4, R6-07, R6-08 |
| 5 | 23.0 to 28.0 | 05 PLUGINS | One install. A whole skill set. | Slide 10's loadout: a kit drops in and all five abilities (Commands, Skills, Subagents, Hooks, MCP servers) lock onto Claude at once, the contrast with 04's one-by-one; then the same kit copies onto two more seats under the label `same setup, whole team` | 25.0 kit snaps on | 5, R6-12 |
| 6 | 28.0 to 33.0 | BONUS · BACKGROUND SUBAGENTS | Something breaks mid-feature. / Hand it off. Keep building. | Slide 13's two lanes. Top lane "You: building the checkout feature", its bar never stops. At +1.0 a white `CI went red` card drops onto the top lane with a small shake; on +2.0 it slides down into the second lane "Subagent", which ticks fast: reads the log > renews the token > reruns the tests > **done**, while the top bar keeps moving | 30.0 hand-off | 6, R6-14, R6-15, R6-16 |
| 7 | 33.0 to 38.0 | (close) | Save it for the next time you open Claude. / Follow @teachmebro for more. | The TeachMeBro mark on its white tile pops in on the beat (slide 14), "Altaf Shaikh" and "@teachmebro" under it; at 34.0 the Save row with its icon, at 35.0 the Follow row; hold to 38.0 | 33.0 logo | R6-17 |

Line 6's two lines are the carousel's own one line (Something breaks mid-feature. Hand it off, keep
building.) split in two. Line 5 compresses slide 10 ("A plugin gives it a skill set", "One install").
Line 1 is slide 02's why ("Editor, terminal and browser in one window"). The close is slide 14's
Save and Follow rows.

**Motion rules (design-lead's motion-pass words apply):** one key hit per beat and it is the payoff,
nothing else glows or loops; enter on ease-out, leave on ease-in; labels and lines do not move once in;
no wipe or spin transitions between beats, the next label is the cut.

## Audio

**Choice: a silent export, timed for trending audio added in the Instagram app.** No music, no voice
in the file (a silent AAC track is muxed in only so every uploader treats it as a normal video).

- **Why not a voiceover:** the only installed TTS is macOS `say`, with no premium or enhanced voice;
  Kokoro, ElevenLabs and HeyGen are not installed. A flat system voice would cost more than it adds.
- **Why not bundled music:** the project's only licensed audio is media-use's Pixabay SFX set
  (whoosh, pop, click; Pixabay Content License, CREDITS.md). No music bed has a clean licence here, and
  the Reels playbook (section 5) says trending audio is the reach play for faceless text reels, which
  must make sense muted. This one does: the words carry it.

**Beat map (120 BPM, one beat every 0.5 s).** Every cut and key hit falls on the grid, so any 120 BPM
track (or 60 / 240) lines up when it starts at 0.0. In the app, pick a track, set its start so the
drop lands at 1.0 s (the bubble breaking), and keep original audio at 0.

| Time (s) | Beat | What lands |
|---|---|---|
| 0.0 | 1 | bubble + title slam |
| 1.0 | 3 | bubble breaks (the drop) |
| 3.0 | 7 | cut: 01 Claude Code |
| 5.0 | 11 | panels snap |
| 8.0 | 17 | cut: 02 Artifacts |
| 10.0 | 21 | tiles pop |
| 13.0 | 27 | cut: 03 Scheduled tasks |
| 15.0 | 31 | clock hits 09:00 |
| 18.0 | 37 | cut: 04 Connectors |
| 20.0 | 41 | meter full |
| 23.0 | 47 | cut: 05 Plugins |
| 25.0 | 51 | kit snaps on |
| 28.0 | 57 | cut: bonus |
| 30.0 | 61 | hand-off |
| 33.0 | 67 | cut: logo |
| 38.0 | 77 | end |

## Cover

`cover-v1.png`, 1080x1920, a still built for the grid, not a grabbed frame: CLAUDE IS NOT A CHAT BOX.
over the cracked bubble, the six feature names as a band (the carousel cover's index band), the
"6 features to learn before 2026 ends" subline. All of it inside y 300 to 1620, so the 3:4 grid crop
loses nothing.

## Toolkit (inventory, 2026-11-29)

| Need | Have | Gap |
|---|---|---|
| Renderer | HyperFrames (the factory's default video framework: skills `hyperframes*`, `faceless-explainer`; rendered here before, cached in npx, v0.8.127); `video-gen` renderer (Playwright + Chromium installed, deterministic, built for 4:5 text and chart scenes); `remotion-video` skill | Remotion itself is not installed; video-gen's scene types do not cover these payoff visuals |
| Encode | ffmpeg 9.0.1 with libx264 and VideoToolbox, ffprobe | none |
| Art | round-6 classic SVGs (live text), `rsvg-convert`, ImageMagick | none |
| Fonts | Futura, Avenir Next, Menlo (macOS system fonts, as the deck uses) | not vendored: a cloud routine would not have them |
| Brand | `brand/teachmebro/` (mark PNG, wordmark PNG/WEBP); `teachmebro-theme.md` | no SVG of the mark |
| Voice | macOS `say` (185 voices, none premium or enhanced) | no good TTS; media-use's HeyGen CLI is not installed |
| Music / SFX | media-use Pixabay SFX, licensed | no licensed music bed |
| Image generation | none | mflux not installed; no image provider configured |
| Python | system python3 only | no PIL, numpy or playwright for Python |
| Rules | `instagram-reels/CLAUDE.md` and `PLAYBOOK.md` (hook in 1 to 2 s, name the audio approach, two covers); PROJECT.md's explainer default (1080x1350, light) is for LinkedIn explainers | no written 9:16 Reel spec or safe-zone rule in the factory before this file; design-lead's motion library holds principles, no reusable Reel components |

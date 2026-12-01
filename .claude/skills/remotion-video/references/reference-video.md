# Learning from a reference video

A reference video is the single biggest quality lever. The model invents weaker compositions from
adjectives than it reproduces from evidence. The aim is to match the reference's craft (its pacing,
type treatment, layout grammar and motion signature) while keeping the brief's own content and
brand.

## 1. Analyze

```bash
bash <SKILL_DIR>/scripts/analyze-reference.sh reference/ref.mp4            # hard cuts
bash <SKILL_DIR>/scripts/analyze-reference.sh reference/ref.mp4 "" 0.15    # motion graphics with soft fades and slides
```

`cuts: 0` on an obviously multi-scene reference means the transitions are soft. Re-run with
threshold 0.12–0.18. For a URL (YouTube, X), ask the user to download the file. Never fetch
copyrighted media yourself.

For fine motion study, extract a dense strip around one moment:

```bash
ffmpeg -ss 4.0 -t 1.0 -i ref.mp4 -vf "fps=15,scale=480:-2,tile=5x3" -frames:v 1 reference/strip-4s.jpg
```

## 2. Read the evidence

Read `cuts-grid.jpg`, `timeline-grid.jpg`, `shots.txt` and any strips. Write `STYLE.md` with
concrete, buildable observations, not vibes:

```markdown
# STYLE.md: from reference/ref.mp4 (1920x1080, 30fps, 15.2s, 9 shots, avg 1.7s)
## Pacing
avg shot 1.7s (min 0.8, max 3.1); fast open (3 shots in 2s), one long hold on the hero stat.
## Layout grammar
left-aligned type on a 12-col grid, ~140px margin; one hero element per shot; big negative space right.
## Typography
geometric grotesk, bold, tight tracking (~-0.04em); headlines 2 lines max; numbers huge (~220px), tabular.
## Color
near-black ground, off-white type, single warm accent on the key word/number only.
## Motion signature
masked line rises (~0.5s, strong ease-out); numbers count up then a micro scale-pop; slow 3% push-in on every shot.
## Transitions
hard cuts on beats, one whip-slide at the midpoint.
## Sound
punchy synth bed ~120bpm; whoosh on the slide; tick on each number.
```

## 3. Apply it

- `STYLE.md` informs `theme.ts` (sizes, tracking) and the storyboard (shot lengths, transition
  grammar, motion choices). The brand overrides the reference's colors and fonts.
- Match the pacing numerically: set scene `seconds` near the reference's shot lengths, and split
  long scenes into several shots with in-scene cuts (`<Sequence>`), not just slower motion.
- Don't copy the reference's content, logos or distinctive artwork. Borrow technique, not
  expression.
- At review, put the contact sheet next to `cuts-grid.jpg` and compare density, scale, margins and
  accent discipline.

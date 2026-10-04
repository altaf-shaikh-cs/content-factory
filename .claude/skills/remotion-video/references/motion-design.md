# Motion design doctrine (Remotion edition)

These are the rules you know and still break. Apply them while you write scenes, not afterwards.
The rules here are Remotion-specific. For the framework-agnostic creative depth (palettes, story
spine, typography), `../hyperframes-creative/references/` (`motion-principles.md`, `typography.md`,
`story-spine.md`, `palettes/`) applies unchanged. Ignore its GSAP syntax.

## Guardrails

- **Don't use one ease everywhere.** No more than two independent animations in a scene share a
  curve. `EASE` in `src/motion.ts` is the vocabulary:
  - `out`: confident arrival. The default entrance.
  - `outQuick`: small UI elements and numbers.
  - `in`: exits. Things leave faster than they arrive.
  - `inOut`: camera moves and morphs.
  - `sine`: ambient drift.
  - `back`: a single playful pop.
  - `spring`: a physical push.
  - `bouncy`: one hero beat only, never body text.
- **Don't use one speed everywhere.** Entrances take 0.35–0.8 s. Hero beats can take 1.2 s. The
  slowest move in the video should be about 3× the fastest.
- **Don't enter everything from below.** Vary the entrance: masked rise, slide from the side, scale
  from 0.92 with opacity, letter-spacing collapse, clip-path wipe, blur-to-sharp.
- **Don't reuse one stagger.** Each scene gets its own rhythm, typically 2–8 frames per item.
- **Don't start at frame 0.** Offset the first move 3–9 frames. A zero delay reads as a jump cut.
- **Don't give every scene an ambient zoom.** Choose one per scene: a slow push, a pan, a rotation of
  0.5–1.5°, a color drift, or stillness. Stillness after motion is powerful.
- **Exits are part of the design.** Either the scene's elements leave (`EASE.in`, 0.25–0.4 s,
  ending before the transition starts), or the transition carries them. Never both.

## Remotion mechanics

- Animate with `interpolate(frame, [a, b], [from, to], { extrapolateLeft: "clamp",
  extrapolateRight: "clamp", easing })`. Keep it inline in `style` so Studio can edit it.
- Prefer the `translate`, `scale` and `rotate` CSS properties over `transform` strings. Values in a
  string interpolation need units on both ends (`"0px 105%"`, not `"0 105%"`).
- For scale animations, add `output: "perceptual-scale"`.
- Use `spring({ frame, fps, config: { damping: 200 } })` when the duration should come from physics.
  Use `Easing.spring()` inside `interpolate` when the duration is fixed.
- `<Sequence from durationInFrames premountFor={fps}>` offsets time for its children
  (`useCurrentFrame()` restarts at 0). Use it to give a sub-element its own clock.
- Determinism: use `random("seed-" + i)` from `remotion`, never `Math.random()` or `Date.now()`, and
  no CSS `animation` or `transition`.
- Express timing in seconds (`sec(0.4, fps)` or `Math.round(0.4 * fps)`), never as frame numbers
  that silently break at 60 fps.

## Typography

- At 1920 wide: hero 140–200 px, headline 96–120, supporting text at least 44, captions 34–48. Never
  go below 26 px. `type(px, width)` scales for other canvases.
- Display type: tight tracking (`-0.02em` to `-0.045em`) and line-height 0.95–1.05. Body type:
  normal tracking and line-height 1.3.
- Numbers use `fontVariantNumeric: "tabular-nums"` so counting digits don't jitter.
- Use no more than two families plus mono, and no more than 3 weights.
- Reveal text by word or line through a clipping mask (`overflow: hidden` wrapper and a translated
  inner span), not as a whole-block fade. Use a per-character reveal only for short hero words.
- On screen, text never duplicates the VO word for word. It carries the keyword, the number, or the
  contrast.

## Composition

- Give each scene one focal element. The eye should land on it within 300 ms, so give it size,
  contrast, the accent color, and motion that arrives first.
- The accent color means "look here". Use it on at most one or two elements per frame.
- Keep key content inside the safe area (`THEME.safe`). Asymmetric layouts (content on the left
  third, air on the right) feel more designed than centering everything.
- Depth comes from layering: background (slow), mid-ground content, a foreground accent (fast).
  Parallax at different speeds sells the space.
- Data should be readable within 1 s of settling: a direct label on the bar, no legend-hunting, and
  the winning value highlighted with the losers receded to 40–50% opacity.

## Transitions

- Treat transitions as grammar. Pick 2–3 types for the whole film and use them consistently. Slide
  forward means "next point", fade means "time passes", iris or clock-wipe means "reveal". Use a cut
  when the energy is high.
- Transitions run 10–18 frames at 30 fps. A transition doesn't replace in-scene motion.
- Match cuts beat transitions: carry a shape, color or position from the end of one scene into the
  start of the next.

## Sound sync

Sound makes motion feel expensive. Every major hit (a title landing, a number settling, a scene
change) gets a cue 1–2 frames before the visual lands. A riser leads into reveals. Keep it to about
one cue per second. More than that turns into noise.

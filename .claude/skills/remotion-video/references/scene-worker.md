# Per-scene worker brief

Use this for videos with 5 or more scenes, or whenever scenes are independent enough to build in
parallel. The orchestrator (you) keeps the plan, the timeline and the review. Each worker builds
exactly one scene file.

## Before dispatch

1. `timeline.mjs` has run, so stubs exist and `src/generated/timeline.ts` holds the synced timing.
2. `theme.ts` is final, and `STYLE.md` exists if there is a reference.
3. Assets the scene needs are already in `public/` (generate them in the orchestrator, not in the
   workers, so the style stays consistent).

## Dispatch

Launch one `general-purpose` agent per scene in a single message so they run concurrently. Paste
this prompt, with the bracketed parts filled in:

```text
You are building ONE scene of a Remotion video. Project: <PROJECT>.
Write ONLY src/scenes/<Component>.tsx (replace its stub). Do not edit any other file.

Scene id: <id>   Component: <Component>
Synced timing (frames @<fps>): duration <durationInFrames>, VO starts at <vo.from>, VO length <vo.durationInFrames>
Word timings (s from VO start): <first ~20 words with start times, or "none">
Storyboard block:
<paste the scene's STORYBOARD.md block verbatim>
Video direction:
<paste ## Video direction>
Style evidence: <STYLE.md path, or "none">
Assets: <public/... paths with one-line descriptions, or "none">

Read first, in this order:
  <SKILL_DIR>/references/motion-design.md
  <SKILL_DIR>/references/scene-recipes.md
  <PROJECT>/src/theme.ts, src/motion.ts, src/components/*.tsx (use these components; don't duplicate them)

Contract:
- Wrap the scene in <SceneShell id="<id>"> (it places the VO and the background). Read timing via scene("<id>").
- All motion from useCurrentFrame()/interpolate/spring; clamp extrapolation; units on string interpolations.
- Colors and fonts only from THEME; sizes via type(px, width); keep key content inside THEME.safe.
- Pace reveals to the VO words; the scene must keep developing until ~85% of its duration (no front-load-then-freeze).
- If the scene has an outgoing transition, finish exits before the last <transition frames> frames, or leave elements in place for the transition to carry.
- Put SFX cues with <Sfx name at volume /> per the storyboard (files in public/audio/sfx/).
- Deterministic only: random(seed), no Math.random/Date; no CSS animation/transition.
Verify: run `npx tsc --noEmit` and
`node <SKILL_DIR>/scripts/contact-sheet.mjs --comp <id> --count 4 --duration <durationInFrames> --out out/<id>.jpg`,
Read the image, fix overflow/collisions/illegible text, re-run until clean.
Reply with: the file path, a 2-line description of the shot sequence, and the contact sheet path.
```

## After workers return

- Read every worker's contact sheet. Reject and re-dispatch a scene that front-loads, overflows,
  ignores the accent discipline, or invents colors.
- Run `npx tsc --noEmit && npx eslint src`, then the full contact sheet (§ 6 of SKILL.md).
- Cross-scene consistency is the orchestrator's job: one ease vocabulary, one type scale, and
  matching entrance language across scenes. Fix drift yourself.

// Motion vocabulary. Easing is emotion: pick the adverb on purpose, and never
// put the same curve on everything in a scene (see references/motion-design.md).
import { Easing, interpolate } from "remotion";

export const EASE = {
  /** Confident arrival — fast start, long settle. The default entrance. */
  out: Easing.bezier(0.16, 1, 0.3, 1),
  /** Snappier arrival for small UI elements and numbers. */
  outQuick: Easing.bezier(0.22, 1, 0.36, 1),
  /** Exits — accelerate away; things leave faster than they arrive. */
  in: Easing.bezier(0.55, 0, 1, 0.45),
  /** Camera moves and morphs that start and end at rest. */
  inOut: Easing.bezier(0.65, 0, 0.35, 1),
  /** Dreamy drift for ambient motion. */
  sine: Easing.bezier(0.37, 0, 0.63, 1),
  /** Slight overshoot — playful pop for badges, icons, stickers. */
  back: Easing.bezier(0.34, 1.56, 0.64, 1),
  /** Physical push with no bounce. */
  spring: Easing.spring({ damping: 200 }),
  /** Bouncy spring for a single hero beat; never on body text. */
  bouncy: Easing.spring({ damping: 12, stiffness: 160 }),
  linear: Easing.linear,
} as const;

const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

/** 0→1 progress over [start, start+duration] frames with an easing. */
export const progress = (frame: number, start: number, duration: number, easing = EASE.out) =>
  interpolate(frame, [start, start + duration], [0, 1], { ...CLAMP, easing });

/** Map progress onto any range: lerp(p, 40, 0) → 40px … 0px. */
export const lerp = (p: number, from: number, to: number) => from + (to - from) * p;

/** Frame offset of item i in a staggered group. Vary `step` per scene. */
export const stagger = (i: number, step: number, start = 0) => start + i * step;

/** Seconds → frames. */
export const sec = (s: number, fps: number) => Math.round(s * fps);

export { CLAMP };

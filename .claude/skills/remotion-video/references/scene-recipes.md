# Scene recipes

These are copyable patterns that go beyond the template components (`KineticTitle`, `CountUp`,
`BarCompare`, `Captions`). Each one typechecks against Remotion 4.0.53x with the kit's `theme.ts` and
`motion.ts`. Shared imports for all of them:

```tsx
import type React from "react";
import { AbsoluteFill, Easing, interpolate, random, Sequence, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { EASE } from "../motion";
import { THEME, type } from "../theme";
```

Choose recipes by scene role:

| Role | Recipe |
| --- | --- |
| Hook, contrast | Split versus, Stat hit |
| Proof, data | `BarCompare`, Ring meter, Stat hit |
| Steps, features | List cascade |
| Reveal, turn | Mask wipe reveal, Highlight marker |
| Code, product | Typewriter terminal |
| Close | Logo sting / end card |

Ambient motion (camera push) can be added to any of them.

## Stat hit: a number lands, then the label explains it

```tsx
export const StatHit: React.FC<{ value: number; suffix: string; label: string; start?: number }> = ({ value, suffix, label, start = 6 }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const land = start + Math.round(1.1 * fps);
  const pop = spring({ frame: frame - land, fps, config: { damping: 14, stiffness: 180 } });
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "flex-start", paddingLeft: THEME.safe.x }}>
      <div style={{ fontFamily: THEME.font.display, fontWeight: 700, fontSize: type(220, width), letterSpacing: "-0.05em",
        fontVariantNumeric: "tabular-nums", color: THEME.color.ink, scale: String(1 + 0.04 * Math.sin(Math.min(pop, 1) * Math.PI)) }}>
        {interpolate(frame, [start, land], [0, value], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.outQuick }).toFixed(0)}
        <span style={{ color: THEME.color.accent }}>{suffix}</span>
      </div>
      <div style={{ fontSize: type(THEME.size.body, width), color: THEME.color.muted, marginTop: 12,
        opacity: interpolate(frame, [land + 4, land + 16], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
        translate: interpolate(frame, [land + 4, land + 16], ["0px 18px", "0px 0px"], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.out }) }}>
        {label}
      </div>
    </AbsoluteFill>
  );
};
```

Pair it with `<Sfx name="tick" at={land - 1} />`. For a count that ticks audibly, place several
`tick` cues at the start of the count, spaced further apart as it decelerates.

## Split versus: two sides divided by a rule that draws itself

```tsx
export const SplitVersus: React.FC<{ left: string; right: string }> = ({ left, right }) => {
  const frame = useCurrentFrame();
  const { width } = useVideoConfig();
  const rule = interpolate(frame, [4, 22], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.inOut });
  const side = (text: string, dir: -1 | 1, s: number) => (
    <div style={{ flex: 1, display: "flex", justifyContent: dir < 0 ? "flex-end" : "flex-start", overflow: "hidden", padding: "0 48px" }}>
      <span style={{ fontFamily: THEME.font.display, fontWeight: 700, fontSize: type(THEME.size.h1, width), color: THEME.color.ink,
        translate: interpolate(frame, [s, s + 16], [`${-dir * 110}% 0px`, "0% 0px"], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.out }) }}>
        {text}
      </span>
    </div>
  );
  return (
    <AbsoluteFill style={{ flexDirection: "row", alignItems: "center" }}>
      {side(left, -1, 14)}
      <div style={{ width: 4, height: `${rule}%`, background: THEME.color.accent, borderRadius: 2 }} />
      {side(right, 1, 18)}
    </AbsoluteFill>
  );
};
```

The mask is the parent's `overflow: hidden`. Each side slides out from behind the rule. For "vs" as
a hero, pop it on top with `EASE.back` and a `pop` SFX.

## List cascade: steps or features arriving with their own rhythm

```tsx
export const ListCascade: React.FC<{ items: string[]; start?: number; step?: number }> = ({ items, start = 8, step = 6 }) => {
  const frame = useCurrentFrame();
  const { width } = useVideoConfig();
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: type(28, width) }}>
      {items.map((it, i) => {
        const s = start + i * step;
        const p = interpolate(frame, [s, s + 14], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.out });
        return (
          <div key={it} style={{ display: "flex", alignItems: "center", gap: 28, opacity: p, translate: `${(1 - p) * 60}px 0px` }}>
            <span style={{ fontFamily: THEME.font.mono, color: THEME.color.accent, fontSize: type(34, width) }}>{String(i + 1).padStart(2, "0")}</span>
            <span style={{ fontSize: type(56, width), fontWeight: 600 }}>{it}</span>
          </div>
        );
      })}
    </div>
  );
};
```

To dim the items already explained, drive their opacity down to 0.35 as the VO moves on. The current
item stays at full opacity.

## Mask wipe reveal: an image or panel uncovers along a diagonal

```tsx
export const WipeReveal: React.FC<{ children: React.ReactNode; start?: number; seconds?: number }> = ({ children, start = 0, seconds = 0.8 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = interpolate(frame, [start, start + seconds * fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.inOut });
  const x = -20 + p * 140; // the diagonal edge travels from off-left to off-right
  return (
    <AbsoluteFill style={{ clipPath: `polygon(0% 0%, ${x}% 0%, ${x - 20}% 100%, 0% 100%)` }}>
      <AbsoluteFill style={{ scale: String(interpolate(p, [0, 1], [1.12, 1])) }}>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};
```

## Highlight marker: a hand-drawn emphasis behind a word

```tsx
export const Marker: React.FC<{ children: React.ReactNode; at: number }> = ({ children, at }) => {
  const frame = useCurrentFrame();
  const w = interpolate(frame, [at, at + 10], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.out });
  return (
    <span style={{ position: "relative", display: "inline-block" }}>
      <span style={{ position: "absolute", left: "-0.08em", bottom: "0.08em", height: "0.42em", width: `calc(${w}% + 0.16em)`,
        background: THEME.color.accent, opacity: 0.85, rotate: "-1deg", borderRadius: 4, zIndex: 0 }} />
      <span style={{ position: "relative", zIndex: 1 }}>{children}</span>
    </span>
  );
};
```

Time `at` to the VO word: the frame is `scene(id).vo.from + word.start * fps`, using `vo.words` when
the provider returned word timings. For circles, underlines and strike-throughs, see the official
`text-highlights` rule.

## Typewriter terminal: code or a product command

```tsx
export const Terminal: React.FC<{ lines: string[]; start?: number; cps?: number }> = ({ lines, start = 6, cps = 38 }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const chars = Math.max(0, Math.floor(((frame - start) / fps) * cps));
  let left = chars;
  return (
    <div style={{ background: THEME.color.surface, borderRadius: THEME.radius, padding: 40, fontFamily: THEME.font.mono,
      fontSize: type(34, width), lineHeight: 1.5, border: `1px solid ${THEME.color.line}` }}>
      {lines.map((l, i) => {
        const shown = l.slice(0, Math.max(0, left));
        left -= l.length;
        const typing = shown.length < l.length && shown.length > 0;
        return (
          <div key={i} style={{ minHeight: "1.5em" }}>
            <span style={{ color: THEME.color.accent }}>$ </span>{shown}
            {typing || (left <= 0 && i === lines.length - 1 && Math.floor(frame / 15) % 2 === 0) ? <span style={{ opacity: 0.8 }}>▍</span> : null}
          </div>
        );
      })}
    </div>
  );
};
```

Pair it with the `typing` SFX looped across the typing span.

## Ring meter: a percentage drawn as an arc

```tsx
export const Ring: React.FC<{ value: number; start?: number; size?: number }> = ({ value, start = 8, size = 420 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const r = size / 2 - 18;
  const c = 2 * Math.PI * r;
  const p = interpolate(frame, [start, start + 1.2 * fps], [0, value / 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.out });
  return (
    <svg width={size} height={size} style={{ rotate: "-90deg" }}>
      <circle cx={size / 2} cy={size / 2} r={r} stroke={THEME.color.line} strokeWidth={22} fill="none" />
      <circle cx={size / 2} cy={size / 2} r={r} stroke={THEME.color.accent} strokeWidth={22} fill="none"
        strokeLinecap="round" strokeDasharray={c} strokeDashoffset={c * (1 - p)} />
    </svg>
  );
};
```

Put a `CountUp` centered on top of the ring. The same `strokeDashoffset` technique draws any SVG
path: arrows, underlines, connectors, map routes.

## Camera push: ambient depth for any scene

```tsx
export const CameraPush: React.FC<{ children: React.ReactNode; amount?: number; drift?: number }> = ({ children, amount = 0.04, drift = 0 }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <AbsoluteFill style={{
      scale: String(interpolate(frame, [0, durationInFrames], [1, 1 + amount], { easing: EASE.sine })),
      translate: `${interpolate(frame, [0, durationInFrames], [0, drift])}px 0px`,
    }}>
      {children}
    </AbsoluteFill>
  );
};
```

## Logo sting / end card

```tsx
export const EndCard: React.FC<{ line: string; logo?: React.ReactNode }> = ({ line, logo }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const s = spring({ frame: frame - 6, fps, config: { damping: 200 } });
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", gap: 36 }}>
      <div style={{ scale: String(interpolate(s, [0, 1], [0.85, 1])), opacity: s }}>{logo}</div>
      <div style={{ fontFamily: THEME.font.display, fontSize: type(THEME.size.h2, width), fontWeight: 700,
        letterSpacing: interpolate(frame, [10, 34], [0.2, -0.02], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.out }) + "em",
        opacity: interpolate(frame, [10, 22], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>
        {line}
      </div>
    </AbsoluteFill>
  );
};
```

Hold the end card for at least 1 s after it settles, and land an `impact` or `ding` on the logo.

## Particles and scatter (deterministic)

```tsx
const dots = new Array(40).fill(0).map((_, i) => ({ x: random(`x${i}`) * 100, y: random(`y${i}`) * 100, d: 0.5 + random(`d${i}`) }));
// inside the component: translate each dot by frame * d * 0.3px and fade it near the edges.
```

## Going further (official rules)

These live in the official skill (`/remotion-best-practices`) or the Remotion docs:

- light leaks and `HtmlInCanvas` effects (glitch, blur, chromatic aberration)
- motion blur trails
- Lottie
- Three.js / React Three Fiber 3D (`@remotion/three`)
- maps and route animations
- audio visualization (spectrum bars from the music bed)
- TikTok-style captions (`@remotion/captions`)

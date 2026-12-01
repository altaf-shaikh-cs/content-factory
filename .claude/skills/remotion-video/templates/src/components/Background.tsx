import type React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { THEME } from "../theme";

/**
 * Quiet, living ground: a slow-drifting accent glow, a faint grid and film
 * grain. Deterministic (no Math.random) so every render is identical.
 */
export const Background: React.FC<{ readonly seed?: number }> = ({ seed = 0 }) => {
  const frame = useCurrentFrame();
  const { width, height, durationInFrames } = useVideoConfig();
  const t = frame / Math.max(durationInFrames, 1);
  const gx = 30 + 40 * ((seed * 37) % 100) / 100 + t * 12;
  const gy = 35 + 30 * ((seed * 61) % 100) / 100 - t * 8;
  return (
    <AbsoluteFill>
      <AbsoluteFill
        style={{
          background: `radial-gradient(60% 70% at ${gx}% ${gy}%, ${THEME.color.accent}2E 0%, transparent 60%),
                       radial-gradient(50% 60% at ${100 - gx}% ${100 - gy}%, ${THEME.color.accent2}1F 0%, transparent 65%)`,
        }}
      />
      <AbsoluteFill
        style={{
          opacity: interpolate(frame, [0, 20], [0, 0.6], { extrapolateRight: "clamp" }),
          backgroundImage: `linear-gradient(${THEME.color.line} 1px, transparent 1px), linear-gradient(90deg, ${THEME.color.line} 1px, transparent 1px)`,
          backgroundSize: `${width / 16}px ${width / 16}px`,
          maskImage: "radial-gradient(70% 70% at 50% 50%, black 30%, transparent 85%)",
        }}
      />
      <svg width={width} height={height} style={{ position: "absolute", opacity: 0.07, mixBlendMode: "overlay" }}>
        <filter id={`grain-${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={(frame % 8) + seed} />
        </filter>
        <rect width="100%" height="100%" filter={`url(#grain-${seed})`} />
      </svg>
    </AbsoluteFill>
  );
};

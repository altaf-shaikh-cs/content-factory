import type React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { EASE } from "../motion";
import { THEME, type } from "../theme";

type Props = {
  readonly value: number;
  readonly start?: number;
  /** Seconds the count takes. Big numbers deserve longer. */
  readonly seconds?: number;
  readonly decimals?: number;
  readonly prefix?: string;
  readonly suffix?: string;
  readonly size?: number;
  readonly color?: string;
};

/** A number that counts up and lands with a decelerating ease. Tabular figures so digits don't jitter. */
export const CountUp: React.FC<Props> = ({ value, start = 0, seconds = 1.2, decimals = 0, prefix = "", suffix = "", size = THEME.size.hero, color = THEME.color.ink }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const v = interpolate(frame, [start, start + seconds * fps], [0, value], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASE.outQuick,
  });
  return (
    <span
      style={{
        fontFamily: THEME.font.display,
        fontWeight: 700,
        fontSize: type(size, width),
        letterSpacing: "-0.04em",
        fontVariantNumeric: "tabular-nums",
        color,
        opacity: interpolate(frame, [start, start + 6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
      }}
    >
      {prefix}
      {v.toFixed(decimals)}
      {suffix}
    </span>
  );
};

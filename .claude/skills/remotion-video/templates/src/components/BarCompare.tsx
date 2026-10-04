import type React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { EASE } from "../motion";
import { THEME, type } from "../theme";

export type BarRow = { readonly label: string; readonly a: number; readonly b: number };

type Props = {
  readonly rows: readonly BarRow[];
  readonly seriesA: string;
  readonly seriesB: string;
  readonly start?: number;
  /** Frames between rows. */
  readonly step?: number;
  readonly max?: number;
  readonly unit?: string;
  readonly decimals?: number;
};

/**
 * Two-series horizontal bars (e.g. model A vs model B per benchmark). Rows
 * cascade in; each bar grows with its value counting alongside; the winner of
 * each row gets the accent and full opacity, the other recedes.
 */
export const BarCompare: React.FC<Props> = ({ rows, seriesA, seriesB, start = 8, step = 7, max, unit = "%", decimals = 1 }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const top = max ?? Math.max(...rows.flatMap((r) => [r.a, r.b])) * 1.05;
  const grow = Math.round(0.9 * fps);
  const labelW = type(380, width);
  const bar = (v: number, s: number, color: string, win: boolean) => {
    const p = interpolate(frame, [s, s + grow], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.out });
    return (
      <div style={{ display: "flex", alignItems: "center", gap: 18, height: type(40, width) }}>
        <div
          style={{
            height: "100%",
            width: `${(v / top) * 100 * p}%`,
            borderRadius: 8,
            background: color,
            opacity: win ? 1 : 0.45,
          }}
        />
        <span style={{ fontFamily: THEME.font.mono, fontSize: type(30, width), fontVariantNumeric: "tabular-nums", opacity: p, color: win ? THEME.color.ink : THEME.color.muted }}>
          {(v * p).toFixed(decimals)}
          {unit}
        </span>
      </div>
    );
  };
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: type(30, width), width: "100%" }}>
      <div style={{ display: "flex", gap: 36, marginLeft: labelW, fontSize: type(28, width), color: THEME.color.muted, fontFamily: THEME.font.mono }}>
        <span><span style={{ color: THEME.color.accent }}>■</span> {seriesA}</span>
        <span><span style={{ color: THEME.color.accent2 }}>■</span> {seriesB}</span>
      </div>
      {rows.map((r, i) => {
        const s = start + i * step;
        const enter = interpolate(frame, [s - 6, s + 10], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASE.outQuick });
        return (
          <div key={r.label} style={{ display: "flex", alignItems: "center", opacity: enter, translate: `${(1 - enter) * -24}px 0` }}>
            <div style={{ width: labelW, fontSize: type(34, width), fontWeight: 600 }}>{r.label}</div>
            <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 10 }}>
              {bar(r.a, s, THEME.color.accent, r.a >= r.b)}
              {bar(r.b, s + 3, THEME.color.accent2, r.b > r.a)}
            </div>
          </div>
        );
      })}
    </div>
  );
};

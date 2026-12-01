import type React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { EASE } from "../motion";
import { THEME, type } from "../theme";

type Props = {
  readonly text: string;
  /** Frame the first word starts. */
  readonly start?: number;
  /** Frames between words — vary per scene. */
  readonly step?: number;
  readonly size?: number;
  /** Words (lowercase, punctuation stripped) painted in the accent color. */
  readonly accent?: readonly string[];
  readonly align?: "left" | "center";
};

/** Word-by-word masked rise: each word slides up out of its own clipping box. */
export const KineticTitle: React.FC<Props> = ({ text, start = 6, step = 4, size = THEME.size.h1, accent = [], align = "left" }) => {
  const frame = useCurrentFrame();
  const { width, fps } = useVideoConfig();
  const words = text.split(/\s+/);
  const dur = Math.round(0.55 * fps);
  return (
    <div
      style={{
        display: "flex",
        flexWrap: "wrap",
        justifyContent: align === "center" ? "center" : "flex-start",
        columnGap: "0.26em",
        fontFamily: THEME.font.display,
        fontWeight: 700,
        fontSize: type(size, width),
        lineHeight: 1.02,
        letterSpacing: "-0.035em",
        textAlign: align,
      }}
    >
      {words.map((w, i) => {
        const s = start + i * step;
        const isAccent = accent.includes(w.toLowerCase().replace(/[^\p{L}\p{N}]/gu, ""));
        return (
          <span key={i} style={{ display: "inline-block", overflow: "hidden", paddingBottom: "0.08em" }}>
            <span
              style={{
                display: "inline-block",
                color: isAccent ? THEME.color.accent : THEME.color.ink,
                translate: interpolate(frame, [s, s + dur], ["0px 105%", "0px 0%"], {
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                  easing: EASE.out,
                }),
                rotate: interpolate(frame, [s, s + dur], ["4deg", "0deg"], {
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                  easing: EASE.out,
                }),
              }}
            >
              {w}
            </span>
          </span>
        );
      })}
    </div>
  );
};

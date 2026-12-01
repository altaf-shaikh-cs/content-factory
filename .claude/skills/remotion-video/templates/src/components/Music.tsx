import type React from "react";
import { Audio } from "@remotion/media";
import { interpolate, staticFile, useVideoConfig } from "remotion";
import { TIMELINE } from "../generated/timeline";

/**
 * The music bed, auto-ducked under every voiceover line. Duck windows come
 * from the synced timeline, so re-voicing a line moves its duck with it.
 */
export const Music: React.FC = () => {
  const { fps } = useVideoConfig();
  const m = TIMELINE.music;
  if (!m) return null;
  const ramp = Math.round(0.25 * fps);
  const windows = TIMELINE.order
    .map((id) => TIMELINE.scenes[id])
    .filter((s) => s.vo)
    .map((s) => [s.from + s.vo!.from, s.from + s.vo!.from + s.vo!.durationInFrames] as const);
  const volume = (f: number) => {
    let v: number = m.volume;
    for (const [a, b] of windows) {
      const duck = interpolate(f, [a - ramp, a, b, b + ramp], [m.volume, m.duckTo, m.duckTo, m.volume], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      });
      v = Math.min(v, duck);
    }
    const fadeOut = interpolate(f, [TIMELINE.durationInFrames - fps, TIMELINE.durationInFrames], [1, 0], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    return v * fadeOut;
  };
  return <Audio name="Music" src={staticFile(m.src)} volume={volume} premountFor={fps} />;
};

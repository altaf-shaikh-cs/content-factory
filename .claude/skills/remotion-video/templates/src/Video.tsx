import type React from "react";
import { AbsoluteFill } from "remotion";
import { Music } from "./components/Music";
import { SceneSeries } from "./generated/SceneSeries";
import { THEME } from "./theme";

/**
 * The full video. Scenes + transitions come from the generated SceneSeries
 * (plan.json → timeline.mjs). Add video-wide layers here: a logo bug, a
 * progress bar, a global grain pass, chapter markers.
 */
export const Video: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: THEME.color.bg }}>
      <SceneSeries />
      <Music />
    </AbsoluteFill>
  );
};

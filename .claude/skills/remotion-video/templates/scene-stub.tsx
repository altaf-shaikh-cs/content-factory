import type React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../components/SceneShell";
import { KineticTitle } from "../components/KineticTitle";
import { scene } from "../generated/timeline";

// __ID__ — STUB written by timeline.mjs. Replace with the storyboard's shot
// sequence for this scene. Time every reveal to the voiceover (s.vo.from is
// when speech starts; s.durationInFrames is the synced length).
export const __COMPONENT__: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = scene("__ID__");
  void frame;
  void fps;
  return (
    <SceneShell id="__ID__">
      <div style={{ display: "flex", flex: 1, alignItems: "center" }}>
        <KineticTitle text={__TITLE__} start={s.vo?.from ?? 6} />
      </div>
    </SceneShell>
  );
};

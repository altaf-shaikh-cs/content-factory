import type React from "react";
import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile, useVideoConfig } from "remotion";
import { scene, type SceneId } from "../generated/timeline";
import { THEME } from "../theme";
import { Background } from "./Background";

type Props = {
  readonly id: SceneId;
  readonly children: React.ReactNode;
  /** Set false when the scene paints its own full-bleed ground. */
  readonly background?: boolean;
};

/**
 * Every scene renders inside a SceneShell: it paints the ground, places the
 * scene's voiceover at its synced offset, and gives children a safe-area box.
 */
export const SceneShell: React.FC<Props> = ({ id, children, background = true }) => {
  const { fps } = useVideoConfig();
  const s = scene(id);
  return (
    <AbsoluteFill style={{ backgroundColor: THEME.color.bg }}>
      {background ? <Background seed={s.index} /> : null}
      <AbsoluteFill
        style={{
          padding: `${THEME.safe.y}px ${THEME.safe.x}px`,
          color: THEME.color.ink,
          fontFamily: THEME.font.body,
        }}
      >
        {children}
      </AbsoluteFill>
      {s.vo ? (
        <Audio name={`VO ${id}`} src={staticFile(s.vo.src)} from={s.vo.from} premountFor={fps} />
      ) : null}
    </AbsoluteFill>
  );
};

import type React from "react";
import { Audio } from "@remotion/media";
import { staticFile, useVideoConfig } from "remotion";

/**
 * A sound effect at a scene-relative frame. Files live in public/audio/sfx/
 * (synth_audio.py kit, /media-use resolve, or the remotion.media library).
 * Land the sound 1–2 frames BEFORE the visual hit — sound reads as cause.
 */
export const Sfx: React.FC<{ readonly name: string; readonly at: number; readonly volume?: number }> = ({
  name,
  at,
  volume = 0.5,
}) => {
  const { fps } = useVideoConfig();
  const src = name.startsWith("http") ? name : staticFile(`audio/sfx/${name}.wav`);
  return <Audio name={`SFX ${name}`} src={src} from={Math.max(0, at)} volume={volume} premountFor={fps} />;
};

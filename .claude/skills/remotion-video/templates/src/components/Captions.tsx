import type React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { scene, type SceneId } from "../generated/timeline";
import { THEME, type } from "../theme";

/**
 * Word-highlight captions for one scene, from the word timings the TTS
 * provider returned (media-use/HeyGen/Kokoro give them; macOS `say` does not —
 * then transcribe with /media-use or skip captions). Render inside the scene.
 */
export const Captions: React.FC<{ readonly id: SceneId; readonly wordsPerPage?: number }> = ({ id, wordsPerPage = 4 }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const vo = scene(id).vo;
  const words = vo?.words ?? [];
  if (!vo || !words.length) return null;
  const t = (frame - vo.from) / fps;
  const idx = words.findIndex((w) => t >= w.start && t < w.end + 0.15);
  if (idx < 0) return null;
  const pageStart = Math.floor(idx / wordsPerPage) * wordsPerPage;
  const page = words.slice(pageStart, pageStart + wordsPerPage);
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: THEME.safe.y + 20 }}>
      <div style={{ display: "flex", gap: "0.3em", fontFamily: THEME.font.display, fontWeight: 700, fontSize: type(THEME.size.caption + 14, width), background: "rgba(0,0,0,0.55)", padding: "12px 26px", borderRadius: 16 }}>
        {page.map((w, i) => (
          <span key={i} style={{ color: pageStart + i === idx ? THEME.color.accent : THEME.color.ink }}>{w.text}</span>
        ))}
      </div>
    </AbsoluteFill>
  );
};

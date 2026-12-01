import type React from "react";
import { GeneratedCompositions } from "./generated/Compositions";

// Compositions are generated from plan.json by timeline.mjs: the full video
// plus every scene as its own connected composition (Studio → Scenes folder).
// Hand-register extra stills/elements below the generated block.
export const RemotionRoot: React.FC = () => {
  return (
    <>
      <GeneratedCompositions />
    </>
  );
};

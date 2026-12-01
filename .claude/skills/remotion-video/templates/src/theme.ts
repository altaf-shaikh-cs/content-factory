// Design tokens — the single source of truth for color, type and spacing.
// Step 2 of the workflow rewrites this file from the brief (brand hex codes,
// fonts). Scenes never hard-code a color or font: they read THEME.
import { loadFont as loadDisplay } from "@remotion/google-fonts/SpaceGrotesk";
import { loadFont as loadBody } from "@remotion/google-fonts/Inter";
import { loadFont as loadMono } from "@remotion/google-fonts/JetBrainsMono";

const display = loadDisplay("normal", { weights: ["500", "700"], subsets: ["latin"] });
const body = loadBody("normal", { weights: ["400", "600"], subsets: ["latin"] });
const mono = loadMono("normal", { weights: ["500"], subsets: ["latin"] });

export const THEME = {
  color: {
    bg: "#0B0B0F", // canvas
    surface: "#16161D", // cards, panels
    ink: "#F4F1EA", // primary text
    muted: "#9A978F", // secondary text
    accent: "#D97757", // the one color that means "look here"
    accent2: "#6A9BCC", // comparison / second series
    line: "rgba(244,241,234,0.12)",
  },
  font: {
    display: display.fontFamily,
    body: body.fontFamily,
    mono: mono.fontFamily,
  },
  // Type scale for a 1920-wide canvas; use type(px) to scale for other widths.
  size: { hero: 168, h1: 112, h2: 76, body: 44, caption: 34, micro: 26 },
  // Keep key content inside this inset (px at 1920 wide).
  safe: { x: 140, y: 110 },
  radius: 28,
} as const;

/** Scale a 1920-based size to the current composition width. */
export const type = (px: number, width: number) => Math.round((px * width) / 1920);

# Review and render

## Contact sheet

```bash
node <SKILL_DIR>/scripts/contact-sheet.mjs                 # 2 frames per scene: settled (45%) + exit (92%)
node <SKILL_DIR>/scripts/contact-sheet.mjs --per-scene 4   # denser
node <SKILL_DIR>/scripts/contact-sheet.mjs --comp s03-close --count 6 --duration 90 --out out/s03.jpg
```

Read the image. The printed cell map ties each cell to a scene and frame. Cells have labels only when
ffmpeg was built with `drawtext`; Homebrew's default build doesn't include it.

## Self-critique checklist

Check every item before showing the user anything.

**Broken (fix it):**

- Text that overflows, clips, or collides with another element.
- A blank or near-empty frame at the settled point.
- Content outside the safe area.
- Wrong numbers, or a number that disagrees with `BRIEF.md` `## Sources`.
- A missing font (fallback serif or Times showing).
- An exit frame showing half-finished entrances (the scene ends before its reveals finish, so trim
  the reveals or lengthen `seconds`).
- A runtime error in any scene: `contact-sheet.mjs` fails loudly, so fix it before anything else.

**Weak (improve it):**

- A scene whose settled and exit frames are identical for seconds (front-loaded, then frozen). Add a
  second beat or shorten the scene.
- The same entrance in three consecutive scenes, or one ease on everything.
- The accent color on more than two elements in a frame.
- Text that just repeats the VO.
- Type under 44 px for anything that must be read.
- A data chart with no clear winner or takeaway.
- No sound on transitions and hits, or music fighting the VO. Listen by rendering a short clip:
  `npx remotion render Main out/clip.mp4 --frames=0-150`.

**Match the brief:**

- The message lands in the final scene.
- The length is within 15% of the target.
- The brand colors and fonts are used.
- When there is a reference, put the contact sheet next to `reference/*/cuts-grid.jpg` and compare
  density, scale and pacing.

## The review gate

Show the user:

- the contact sheet
- the Studio URL (`http://localhost:3000/<plan.id>`)
- one paragraph on what was built and what you deliberately chose

Then ask one question: render now, or what should change? Map feedback to scene ids:

- "Make it punchier": shorter scenes, faster entrances, more cuts.
- "Too busy": remove elements, more negative space.
- "The script is weak": rewrite the VO, then `tts.mjs` and `timeline.mjs`.

## Render

```bash
npx remotion render Main out/video.mp4                              # H.264 + AAC, the default
npx remotion render Main out/video.mp4 --crf 16                     # higher-quality master
npx remotion render Main out/video.mov --codec prores --prores-profile 4444   # edit handoff / alpha
npx remotion render Main out/video.webm --codec vp9                 # web
npx remotion render s02-proof out/s02.mp4                           # one scene
npx remotion still Main out/thumb.png --frame 45                    # thumbnail
```

- Vertical cuts: `src/generated/*` belongs to one plan, so keep a vertical version in its own
  project copy (`cp -R` the project without `node_modules` and `out`, then `npm i`). Set
  `width: 1080, height: 1920` in its `plan.json` and re-run `timeline.mjs`. Scenes using `type()`
  and `THEME.safe` adapt, but check the contact sheet: vertical layouts usually need their own
  composition decisions.
- Loudness: normalize after rendering. See `audio.md` § Loudness.
- Verify the output, then deliver the path, the duration and the contact sheet:

  ```bash
  ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact out/video.mp4
  ```

- Cloud or batch rendering (Lambda, Vercel, a server) belongs to the official
  `remotion-saas` / `remotion-render` rules.

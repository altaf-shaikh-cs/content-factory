# TeachMeBro theme: the deep surface (LinkedIn images and carousels)

The one TeachMeBro look for LinkedIn post images and carousels. The brand's own home for it is
`brand/look.md` in the teachmebro repo; this file is how the carousel template applies it. The working
copy is the `TEACHMEBRO` dict and `TEACHMEBRO_FONTS` in [deck-r6.py](./deck-r6.py); copy from there,
not from this table, if the two ever disagree.

**No full purple or bold colour fill behind content; colour lives in accents on the deep surface.**
The logo purple appears as words, a numeral, a rule or an edge. No gradients, no background shapes,
no glow, no grid.

## The palette

| Role | Hex | Used for |
|---|---|---|
| Surface | `#16122A` | the page |
| Card | `#1F1A36` | cards, the cover's index band, the BONUS tag, panels, slots and chips inside frames |
| Line | `#332C50` | the 1px edge on every card and frame, dividers, the footer rule, unread progress |
| Code panel | `#100D20` | UI frames and the terminal pane |
| Text | `#E0DBEC` | all reading type, the current progress segment; off-white, never `#FFFFFF` |
| Muted | `#9D96B9` | the handle, captions, labels, payoff text and dots inside frames |
| Purple | `#A991FF` | the logo purple lifted to read on the surface: key words, numerals, section rules, bullets, read progress, chart bars, labels and icons on cards, strokes of drawn devices |
| Purple tint | `#302950` on the surface, `#382F5A` on a card | 18% of the purple behind the key-word marker, the speech bubble, the pill and an inline code chip |
| Teal | `#6FD3C5` | navigation only: the cover's band numbers, the BONUS tag |
| Mint | `#A9E5B6` | a result: ticks, "Active", the charged meter, the highlighted chart bar, the diff's added line (as an 18% tint `#2C343B`) |
| Amber | `#F0BF6E` | the term being defined, the old value, a fallback |
| Red | `#F08080` | the problem, the before, a warning |

Purple plus at most one meaning colour per slide; a before/after or a category grid may use more. A
tint behind a strip or highlight is 10 to 22% of its colour over the surface.

Contrast (WCAG): text on surface 13.4, on card 12.3, on code 14.1 · muted 6.5 / 6.0 / 6.8 · purple
7.1 / 6.5 / 7.4 · purple on its tint 5.25 (surface) and 4.75 (card) · text on the surface tint 9.95 ·
teal on card 9.4 · mint 12.6 / 11.6 / 13.2 · dark `#1F1A36` icon on purple 6.5. The line `#332C50`
is 1.4 on the surface: an edge, never text.

## Type

| Face | Job | Template key |
|---|---|---|
| Space Grotesk 700 | names, display, the bubble, numbers | `fut` |
| Inter 600 | leads, labels, tags, the one line | `av-bold`, `av-demi` |
| Inter 400 | prose | `av-med` |
| JetBrains Mono 500 | code, typed prompts, terminal | `menlo`, `menlo-b` |

All three install from Homebrew (`brew install --cask font-space-grotesk font-inter
font-jetbrains-mono`); ImageMagick measures and rsvg renders them by those names. Space Grotesk sets
wider than a condensed face, so the template runs the LEARN name at 96 and the TRY IT running head
at 68 to keep the longest names on one line, and TRY IT body at 32.

## The logo

Unchanged: `brand/teachmebro/teachmebro-mark.png` (mark alone) and
`brand/teachmebro/teachmebro-logo-wordmark.webp` (mark with name). The close carries the mark on its
white tile with clear space, the name and handle beside it. Never recoloured, tinted or redrawn.

## Rules that come with it

- The page is always the surface. Emphasis comes from the purple and its tint, never from a fill
  behind the content.
- Cards and frames sit one step off the surface and carry a 1px line edge, so they read without a
  bright panel.
- UI frames are drawn on the code panel, so a frame reads as an app window inside the page.
- Every reading pair is 4.5:1 or better.

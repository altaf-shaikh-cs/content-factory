# TeachMeBro theme: light, two surfaces (LinkedIn images and carousels)

The one TeachMeBro look for LinkedIn post images and carousels. The working copy is the
`TEACHMEBRO` and `TEACHMEBRO_TINT` dicts and `TEACHMEBRO_FONTS` in [deck-r6.py](./deck-r6.py); copy
from there, not from this table, if the two ever disagree.

**No full purple or bold colour fill behind content.** The page is white or a light purple tint; the
logo purple is an accent: the bubble, key words on a pale tint, numbers, rules, progress. No
gradient, no glow, no grid.

## Surfaces

**The surface rule.** The cover, every section opener (each item's LEARN slide, the bonus included)
and the close sit on the tint; every slide inside a section (TRY IT, a result) sits on white. The
template applies it by role (`tint_surface`), so a carousel alternates tint and white from slide 2
on its own and no three slides in a row share a colour.

| Slide | Surface | Cards and frames on it |
|---|---|---|
| Cover, section opener (LEARN), close | tint `#F1EDFD` | white `#FFFFFF`, edge `#DAD2F0`; marker and pill `#DED6FF`, progress track `#D6CEEE` |
| Inside a section: TRY IT, result | white `#FFFFFF` | card `#F6F3FE`, edge `#E2DBF5`; frames white with the same edge, title bar `#F3F0FB` |

## The palette

| Role | Hex | Used for |
|---|---|---|
| Text | `#1B1630` | all reading type, the current progress segment, the footer number |
| Grey | `#5C5675` | the handle, captions, labels, BEFORE, the off half of the LEARN / TRY IT pill |
| Purple | `#2900B5` | the logo purple, as accent: the speech bubble (white type on it), key words, use numbers, section rules, the "Why you care" bar, read progress, chart bars, labels and icons on cards, send and active-tab buttons |
| Pale tint | `#E9E4FF` on white, `#DED6FF` on the tint | behind the key-word marker, the tag pill and this slide's half of the LEARN / TRY IT pill, purple type on it |
| Line | `#E1DBF2` on white, `#D6CEEE` on the tint | the footer rule, unread progress |
| Teal | `#0B6B63` | index numbers: the cover's band, the BONUS tag (white fill, line edge) |
| Green | `#1D7A3D`, tint `#E3F3E6` | a result: ticks, Active, the highlighted morning row, the diff's added line; meter cells `#CDEBD3` with a 2px `#1D7A3D` edge |

Purple plus at most one meaning colour per slide.

Contrast (WCAG): text on white 17.4, on the tint 15.2, on a card 15.9 · grey 6.9 / 6.0 / 6.3 ·
purple on white 11.9, on its pale tint 9.7 (white surface) and 8.6 (tint surface) · white on purple
11.9 · teal on white 6.4, on the tint 5.5 · green on white 5.4, on its tint 4.7.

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

- The surface rule above: openers on the tint, slides inside a section on white.
- Cards, frames and chips sit one step off the surface with a 2px edge, never a dark panel. Chips on
  a slide are white with the line edge; a hand-off arrow is purple and its done tick green.
- Meters, progress cells and chips use a meaning colour's tint with a 2px edge; the speech bubble is
  the only solid fill.
- The close's kicker is purple, its row icons stand bare (40px, 3px purple stroke, no disc), and the
  footer bookmark is a 3px purple outline.
- Every reading pair is 4.5:1 or better.
- The template needs `DECK_OUT` and refuses a non-empty folder under `exports/`, so a published
  export is never overwritten.

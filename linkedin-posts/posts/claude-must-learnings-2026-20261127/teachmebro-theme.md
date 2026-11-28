# TeachMeBro theme: purple and white (carousels)

Set 2026-11-27 by Altaf ("purple and white, the TeachMeBro theme colours") for the
claude-must-learnings-2026 carousel. The working copy is the `TEACHMEBRO` dict in
[deck-r3.py](./deck-r3.py); copy it from there, not from this table, if the two ever disagree.

## Where the hexes came from

No TeachMeBro brand palette was written down (checked: `dexters-lab/projects/content-factory/knowledge/teachmebro-ai-creator.md`,
and a grep of content-factory for teachmebro, brand, palette, purple, logo). The purple is the one past
TeachMeBro posts already use most: `#7C3AED` in gen-ai-roadmap-20260614 (the best performer, 7.69%),
fable5-hybrid-orchestration-patterns-20260718 and joke-on-say-the-word-by-claude-20260718. The deep and the
light purple are the same family (violet 950 and 300), so the whole thing reads as two colours. Design-lead's
choice on that evidence; Altaf can replace any hex here and re-run the deck.

## The palette

| Role | Hex | Used for |
|---|---|---|
| Brand purple | `#7C3AED` | the page; type set on white (bubble, marker, tag) |
| White | `#FFFFFF` | all type on the page, the CHAT BOX bubble, the key-word marker, the FEATURE tag, rules, bullets, this-slide progress |
| Deep purple | `#2E1065` | UI frames, the cover's index band, the BONUS tag |
| Light purple | `#C4B5FD` | band numbers, muted text and dots inside frames, chart bars |
| Lavender tint | `#EDE7FF` | the handle in the footer (the one quiet text colour) |
| Grid | `#8445EF` | the faint 54 px grid on the page |
| Progress, read / unread | `#A27CF3` / `#6527D6` | past and future segments |
| Frame lines | `#4A2390` hairline, `#3D1A7A` raised rows | inside frames only |
| Panel mute | `#6D5BA8` | small labels on the white panel inside a frame |

Contrast (WCAG, `bin/design/design-contrast.py`): white on purple 5.70 · lavender on purple 4.74 ·
purple on white 5.70 · light purple on deep 8.25 · white on deep 15.24 · panel mute on white 5.66.

## Rules that came with it

- Two colours: purple and white. No gradient, no glow, no third hue; success in a frame is a white tick.
- White carries emphasis on the page (bubble, marker box, tag). The key words of a slide's one line sit
  on a white marker box in purple type, one run per slide.
- UI frames are deep purple, never black, so a frame reads as part of the theme.

## Round 6: the brand purple comes from the logo (2026-11-28)

Altaf sent the TeachMeBro logo. Durable copies:
`/Users/altaf.shaikh/Code-Space/AI/content-factory/brand/teachmebro/teachmebro-logo-wordmark.webp` (2000x2000,
mark plus the TEACH ME BRO wordmark; a PNG copy beside it) and `.../brand/teachmebro/teachmebro-mark.png`
(720x917, mark only, transparent).

Sampled from both files (ImageMagick, 10-colour quantise): deep indigo `#2900B5` (the largest purple
area), a second indigo `#3119CC`, light violet `#AD5CD5`, white, and a black outline. The table above's
`#7C3AED` is a mid violet that sits between them and does not match either, so the carousel palette is
re-based on the logo from round 6: **brand purple = `#2900B5`**, light purple = `#AD5CD5`. Design-lead
sets the remaining roles (deep, grid, progress, mute) from these two and re-runs contrast; the
`TEACHMEBRO` dict in the newest deck script is the working copy.

### The round-6 palette (design-lead, 2026-11-28)

Replaces the table above from round 6 on. Working copy: the `TEACHMEBRO` dict in [deck-r6.py](./deck-r6.py).

| Role | Hex | Source | Used for |
|---|---|---|---|
| Brand indigo | `#2900B5` | logo, largest purple area | the page; type set on white (bubble, marker, tag) |
| Grid | `#3119CC` | logo, second indigo | the faint 54 px grid on the page |
| Light violet | `#AD5CD5` | logo | progress read, cover band numbers, muted type and icons inside frames, chart bars, 08's charge cells, 12's runs |
| White | `#FFFFFF` | logo | all type on the page, bubble, marker, tags, cards |
| Deep | `#12004F` | derived: the logo's black outline pulled into indigo | UI frames, the cover band, the BONUS tag, ink on white cards |
| Raised / hairline | `#1C0670` / `#2E1787` | derived steps of the deep | prompt boxes and chips / rules inside frames |
| Lavender tint | `#EEE4F9` | derived: a tint of the violet | quiet type on the page (handle, captions, BEFORE), payoff text in 08 and 10, tiles on cards |
| Progress unread | `#4326D2` | derived | future segments, the code chip on the page |
| Card mute | `#5E3FC0` | derived | small labels on white cards |
| Terminal / diff add | `#0A0033` / `#3A1FB8` | derived | slide 3's terminal pane and added line |

Contrast (WCAG, `bin/design/design-contrast.py`, 15 pairs, 0 failing): white on indigo 11.92 · lavender on
indigo 9.71 · violet on deep 4.63 (the lowest; the violet is never set on the raised `#1C0670`, where it is
4.02) · white on deep 18.44 · lavender on deep 15.02 · white on raised 16.04 · card mute on white 7.12 and
on lavender 5.80 · deep on white 18.44.

Rules that change with it: the violet is the logo's second colour and the only accent; it appears inside
frames and in the progress bar, never as type on the page (2.99 on the indigo). Frames are the deep, so a
frame reads as the logo's outline. The close carries the transparent mark on a white tile with clear space;
the black-background wordmark is not used on the indigo (a third colour, and its wordmark is small at 360).

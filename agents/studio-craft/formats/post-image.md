<!-- GENERATED, read-only. Source: ai-cue-graph-studio/formats/post-image.md at commit b27d3e0.
     Change the studio's file, then run: python3 scripts/studio-craft.py
     Links to files outside this folder do not open here. -->

# Format: post image

One still picture for a post, from the ask to the exported file. Marks: [what they mean](../platforms/README.md#the-marks).
**The owner decided on 2026-12-24: generated pictures are allowed, with real type set on top.** No image has been made this way yet; the steps come from content-factory's drawn images,
its approved carousel and the audit of why post images looked weaker than the sites.

[The file](#the-file) · [Order of work](#order-of-work) · [1 The idea](#1-the-idea-in-one-line) · [2 Three thumbnails](#2-three-thumbnails) · [3 The picture](#3-the-picture) · [4 The type](#4-the-type) · [5 Checks](#5-checks) · [6 The approval gate](#6-the-approval-gate) · [7 Export and record](#7-export-and-record) · [Open for the owner](#open-for-the-owner)

A carousel is not a post image: see [LinkedIn](../platforms/linkedin.md#carousel).

## The file

| Where | Size | Note |
|---|---|---|
| LinkedIn, tall | 1080 x 1350 | most room in the phone feed; the default |
| LinkedIn, square | 1080 x 1080 | a quote or one statement |
| LinkedIn, beside a link | 1200 x 627 | |
| Instagram post | 1080 x 1350 | the profile grid is 3:4 **[sourced]** ([Kapwing](https://www.kapwing.com/resources/instagrams-new-grid-layout-size-and-dimensions-2025/)), so what matters stays in the middle 1012 px |
| X | 1080 x 1080 | |
| Blog cover | 1600 x 900 | |
| YouTube thumbnail | 1280 x 720 | under 2 MB. Its brand rules: `~/Code-Space/AI/teachmebro/specs/thumbnail.md` |

The sizes are what content-factory and the lab already use; no platform page was opened for them. **[assumed]** PNG, under 5 MB.

## Order of work

| Step | Do | Leaves |
|---|---|---|
| Start | Name one platform and read its [playbook](../platforms/README.md). Read the brand's look | the brief: post, platform, size, brand |
| 1 | Write the idea in one line | the line |
| 2 | Draw three thumbnails; he picks | three small pictures, his pick |
| 3 | Make the picture, without words | `picture.png`, a row in the generation log |
| 4 | Set the type on top | `type.svg` |
| 5 | Run the checks, look, fix, look again | `post.png`, the 360 px view |
| 6 | Show him the one finished image; get his yes | his words |
| 7 | Other sizes and variants, export, record | the files, the brief closed |

## 1 The idea in one line

- *A reader who sees only the image for one second understands that ___.* If the blank needs "and", it is two images or a carousel.
- The image does a job the first sentence does not: it shows the thing, the contrast or the scale. It does not repeat the hook.
- Take facts only from the post. A number on the image carries its source there or in the caption; a sample is labelled as a sample.
- Leave out company names, internal tool names, logos and emoji unless he asks.

## 2 Three thumbnails

This is the step post images never had. Keep it light: about ten cues from the post, then three ideas that differ in **what is shown**, not in colour. **[assumed]** numbers, from the audit.

- Pick the kind by the post's shape: one strong object or scene; two sides in one frame; a labelled diagram; a number shown at scale; type alone.
- **One subject**, one place the eye lands first. Name what may be cropped without loss.
- **Plan the quiet area now.** The type needs a calm region of one tone; decide where before the picture exists.
- Judge them at 360 px wide, beside other posts. Can the subject be named in a second?
- Ask of five details: why this one? A cup that could be any colour is why AI pictures feel wrong.
- Check the last few posts so this one does not repeat them ([sameness](../skills/sameness/SKILL.md)).

## 3 The picture

| Route | Use it when |
|---|---|
| Generated | a scene, an object, a material, a mood: [image-generation.md](image-generation.md) |
| Drawn in SVG | a diagram, a chart, a comparison, anything where a line must be exact |
| Photo or real screen | the real thing exists and may be shown |

- A drawn stand-in for a photo is judged as a drawing: show real reference pictures at step 2 when the result should look photographic.
- **A model never draws the words, the numbers, a chart or a logo.** They are set in step 4.
- The look comes from the brand, not from here: for TeachMeBro, `~/Code-Space/AI/teachmebro/brand/look.md`.

## 4 The type

Real text in a real font, in its own SVG over the picture, so it can be corrected without making the picture again.

- One headline, at most one supporting line, the handle. More than that is a carousel.
- Sizes follow the phone: **canvas px x 360 / canvas width = px on a 360 px phone**. The floors come from the carousel he approved in November; how readers find them is **[assumed]**.

| Text | On a phone | 1080 wide | 1200 wide | 1600 wide |
|---|---|---|---|---|
| Must be read | 13 px | 39 | 44 | 58 |
| Supporting line | 11 px, the minimum | 33 | 37 | 49 |
| Handle, source line | 9 px, one line | 27 | 30 | 40 |

- Keep 80 px clear at the edges of a 1080 canvas.
- If the picture is busy behind the words, change the picture or put a flat panel there. No glow, no outline, no gradient to rescue it.
- A missing font is swapped silently: `fc-list | grep -i "<font>"` first.

```sh
rsvg-convert -w 1080 -h 1350 type.svg -o type.png
magick picture.png -resize 1080x1350^ -gravity center -extent 1080x1350 base.png
magick base.png type.png -composite post.png
magick post.png -resize 360x phone.png
```

## 5 Checks

Open the file and look. Converting it and stopping is how the old images went wrong.

- [ ] **Contrast 4.5 to 1** or better for every text, against the worst patch behind it **[sourced]** ([W3C](https://w3.org/WAI/WCAG21/Understanding/contrast-minimum.html))
- [ ] **Legible at phone size:** every word reads in `phone.png` at 100%, and the subject is still clear
- [ ] The one line from step 1 comes back when someone sees it for a second. Ask; do not assume
- [ ] Spelling, numbers and names match the post, letter by letter
- [ ] Brand colours are where the look puts them; the picture's own colours do not fight them
- [ ] Nothing odd in the picture: hands, stray letters, false logos, a real person's likeness, a watermark
- [ ] Nothing important in a cropped edge
- [ ] It could not be anyone's post: swap the headline for another topic's and it should stop working

**Measuring contrast on a picture.** Crop `base.png` (without the type) to the text's box, then read the darkest and brightest patch:

```sh
magick base.png -alpha off -crop 900x300+90+90 +repage -colorspace LinearGray -filter box -resize 25% -format "%[fx:minima] %[fx:maxima]\n" info:
```

Dark text: (darkest + 0.05) / (text's luminance + 0.05). Light text: (text's luminance + 0.05) / (brightest + 0.05). For light text, [contrast.py](../tools/reel/contrast.py) does the sum.

## 6 The approval gate

**One finished image, on one platform, before anything is made in volume.** No second size, variant, series or paid batch until he has seen it with its post text and said yes **in his own words**, copied into the brief.

- Show it at phone size, beside the post, with the one line from step 1.
- A pick at step 2 is not this approval, and approval of one image is not approval of a series: a series needs its own yes, with the count and the expected cost.
- A no goes back to the step that caused it: idea, picture or type.
- Approval to make is not approval to post. **He posts it himself.**

## 7 Export and record

- Recompose for each size; never stretch or only crop. Run the checks again on each.
- Keep `picture.png`, `type.svg` and the prompt together, so a word can change next month.
- Write alt text: what the picture shows and the words on it.
- Look up the platform's rule on labelling AI pictures ([what is known](image-generation.md#rights-marks-and-labels)).
- After posting, the numbers go in the platform's results table. What he praised or refused goes in the [ledger](../learning/README.md).

## Open for the owner

1. **The surface of a single TeachMeBro image.** The brand's look says always the pale tint; content-factory's image skill says tint for a statement and white for content.
2. How far a generated picture may leave the brand's flat look, which allows no gradients, glow or background shapes.
3. Whether the picture may carry a face, and whose.

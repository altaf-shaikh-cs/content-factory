<!-- GENERATED, read-only. Source: ai-cue-graph-studio/formats/image-generation.md at commit b27d3e0.
     Change the studio's file, then run: python3 scripts/studio-craft.py
     Links to files outside this folder do not open here. -->

# Image generation

How a picture is asked for, refined, logged and cleared for use. What the picture is for, and the type on top, is in [post-image.md](post-image.md).

**Nothing has been generated with this page yet.** Marks are [the usual ones](../platforms/README.md#the-marks), plus **[sourced, unverified]**: a Google page said so in one research read on 2026-12-24, and nobody has
checked it or tried it. This area changes monthly: open the link before relying on a price, a limit or a model name.

[Two routes](#two-routes) · [Before the prompt](#before-the-prompt) · [The prompt](#the-prompt) · [References](#references) · [Refining](#refining) · [The log](#the-log) · [Rights, marks and labels](#rights-marks-and-labels) · [Video clips](#video-clips) · [Open for the owner](#open-for-the-owner)

## Two routes

| | Gemini web app | Paid API |
|---|---|---|
| For | **learning**: finding the words that work, by hand, one picture at a time | **volume and final images** |
| Cost | the subscription | about 3 cents an image, half in batch **[sourced, unverified]** ([pricing](https://aistudio.google.com/docs/pricing)) |
| Limits | refresh every 5 hours, up to a weekly cap; no count is published **[sourced, unverified]** ([Google help](https://support.google.com/gemini/answer/16275805)) | not looked up |
| Mark on the picture | visible; in India it cannot be switched off below the Ultra plan **[sourced, unverified]** ([Google help](https://support.google.com/gemini/answer/17405358)) | only the invisible one **[sourced, unverified]** (same page) |
| Needs | the owner signed in | a key and billing, **which only the owner sets up** |

- **The web app is never automated.** Its rules list large volumes and automated or repetitive promotional content as violations, and name no rule for browser agents **[sourced, unverified]** ([guidelines](https://support.google.com/gemini/answer/18481641)).
  Scripted bulk use is a grey zone that risks his Google account, so it stays out.
- The subscription does not cover the API. A personal Pro plan includes 10 dollars of cloud credit a month; Workspace accounts do not get it **[sourced, unverified]** ([Google](https://aistudio.google.com/docs/google-ai-plans)). At 3 cents that is about 330 images.
- His own content and TeachMeBro use the personal account, never the work one.
- Move to the API when a prompt has given two or three usable pictures in a row **[assumed]** and the [approval gate](post-image.md#6-the-approval-gate) has passed. Say the count and the cost first.
- The app's image model was Nano Banana 3, released 8 December 2026: readable text, named fonts, hex colours, brand consistency **[sourced, unverified]** ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)). Whether the API serves the same model was not checked, so test a learned prompt there before a batch.

## Before the prompt

Have these from [post-image.md](post-image.md): the one-line idea, the picked thumbnail, the size, where the type will sit, the brand's colours as hex. Without them the model decides, and its choice is the average one.

## The prompt

Shape from [Google's guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) **[sourced, unverified]**; the last three rows are ours **[assumed]**.

| Part | Say |
|---|---|
| Subject | one thing, with the detail that makes it this one |
| Action | what it is doing, or its state |
| Place | where, and what is behind it |
| Composition | angle, distance, where the subject sits, the shape of the frame |
| Style | medium, material, light. Describe it; do not name a living artist or a franchise |
| Colour | hex codes and where each goes, never "vibrant" or "brand purple" |
| Quiet area | "the upper third is flat, even #F1EDFD, with nothing in it" |
| Leave out | logos, lettering, watermarks, extra objects |

```text
[Subject, with its telling detail], [action or state], in [place].
Composition: [angle, distance], subject in the [lower right], frame [4:5]. The [upper third] is flat, even [#hex] and empty.
Style: [medium and material]. Light: [direction, softness].
Colours: [#hex] for [the subject], [#hex] for [the ground]. One accent only: [#hex] on [the detail].
No text, letters, numbers, logos or watermark.
```

- Say what **is** in the picture. Keep "no" for exclusions.
- **Ask for no words.** Headline, numbers and handle are set as real type afterwards. The guide's advice for text (every string in quotes, with its job; the font named or shown) is only for lettering that belongs to the scene, such as a shop sign. Check it letter by letter.
- Ask for the final shape at the start; a crop afterwards loses the quiet area.

## References

- **Number each picture and give it one job:** "Image 1: the subject. Image 2: only the light. Image 3: only the palette." **[sourced, unverified]** (same guide)
- Two or three with clear jobs are easier to steer than ten. **[assumed]**
- Keep **one approved master** per format and branch one or two steps from it, never from a branch of a branch. **[sourced, unverified]** (same guide)
- The app can save a custom style: reference pictures, colours and fonts, called by a mention **[sourced, unverified]** ([Google](https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/)). Not set up.
- Upload only what we may use: his own photos, our own work, or licensed pictures. A found picture may guide pose and framing for people to look at; it is never the output. Nothing private and no work material is uploaded.
- When he points at a picture, follow its style and structure first and change only what he asked to change, as in the [reel](short-reel.md#1-the-reference-first).

## Refining

1. Start with a few tries of one prompt. Judge the idea and composition only.
2. **One change per turn**, and end with what must stay: "Change only the light to come from the left. Keep the subject, framing, colours and empty upper third the same." **[sourced, unverified]** (same guide)
3. Look at 360 px and full size after every turn.
4. After three turns with no gain, stop editing: rewrite the prompt or go back to the thumbnails. **[assumed]**
5. Upscale last, and only the keeper. **[sourced, unverified]** (same guide)
6. His redirect beats the brief. If he asks for something the brief ruled out, the picture follows him and the brief is corrected.

## The log

One row per generation, the failures too: they teach which words do not work. Kept in the piece's folder as `GENERATIONS.md`; the picture sits beside it under the same number.

| No. | Date | Route, model, account | Prompt, in full, or the one change from no. | References, by number and job | File | Verdict and why | Cost |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

- "Account" is personal or work, never an address. No key goes in the log.
- The verdict is his words when he saw it, otherwise ours and marked so.
- After ten or so rows, move the phrases that worked twice into this page, with their numbers.

## Rights, marks and labels

General notes, not legal advice.

- **Style, not property.** A style is generally not protected; a film's artwork, a character, a logo and a particular work are **[sourced]** ([Creative Commons](https://creativecommons.org/2023/03/23/the-complex-world-of-style-copyright-and-generative-ai/)). The studio's [R3](../WORKFLOW.md#standing-rules-apply-at-every-step) is stricter and applies here.
- **People.** No real person's likeness without their yes.
- **Who owns the output**, and what Google allows commercially: not looked up. Read the current terms before the first paid use.
- **The visible mark.** Take finals from the API, which adds none. Never paint a mark out: it leaves a smudge. The lab has cropped one off at the edge; whether the terms allow that was not checked, so do not count on it.
- **The invisible mark stays**, so assume a platform can tell. Never claim a generated picture is a photo.
- **Labels.** Realistic AI content must be labelled on YouTube **[sourced]** ([YouTube](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/)); unlabelled, it loses reach on Instagram, where stylised work is exempt **[sourced]** ([TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)). LinkedIn, X and blogs: not looked up.

## Video clips

The app makes clips of 3 to 10 seconds, vertical, with sound, from a reference picture, with Gemini Omni 1.2 Flash **[sourced, unverified]** ([Google help](https://support.google.com/gemini/answer/16126339)). The API costs about 7 cents a second at 720p **[sourced, unverified]** ([pricing](https://aistudio.google.com/docs/pricing)).
Ask for one continuous shot, draft small, and upscale only the keeper **[sourced, unverified]** ([video guide](https://deepmind.google/models/gemini-omni/prompt-guide/)). Same log, same gate. No clip has been made.

## Open for the owner

1. **May an agent type a single prompt for him** in his signed-in browser, one picture at a time? He has asked for that before. This page says by hand until he answers; bulk stays out either way.
2. **Thumbnails.** The lab's illustration skill asks the model to draw the headline. The decision for post images is real type on top. Does it cover YouTube thumbnails too?
3. The API key and its monthly spending limit.
4. The first test: the audit proposed ten pictures for one TeachMeBro post, all logged.

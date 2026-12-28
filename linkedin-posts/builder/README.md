# LinkedIn post builder

Turns a finished post into a checked image or carousel. It recommends the format; Altaf decides.

```bash
node linkedin-posts/builder/post.mjs recommend <folder>   # image, carousel or video, and why
node linkedin-posts/builder/post.mjs covers <folder>      # every candidate first slide, side by side at phone size
node linkedin-posts/builder/post.mjs build <folder> [--as image|carousel] [--cover <shape>]
node --test linkedin-posts/builder/test.mjs
```

`<folder>` holds `final-post.md` (its `## Final Post` section is used) or `post.md`, and `content.json`.
Each run writes a new `exports/build-N/`. The upload file (PNG or PDF, named with the title) appears only when
the check passes. Exit code: 0 passed, 1 refused, 2 the command or content is wrong, 3 NOT BUILT (no Chrome or a font is
missing, as in a cloud run; nothing is written).

## content.json

`title`, `covers` (one to four candidate first slides), and for a carousel `slides`. Copy a folder in `samples/` to
start. `*words*` become the purple key words. A number that is on a slide but not in the post goes in
`"facts": [{ "fact": "...", "source": "..." }]`. Add `"moves": { "what": "...", "kind": "screen" | "drawn" }` when the reader must see it move.

## Choose the shape from the argument

| Shape | Use when the point is | What is drawn |
| --- | --- | --- |
| `stack` | one amount against another | both amounts on one scale, one slice per unit |
| `count` | how many, or a few among many | every unit, as a word from the subject or a dot |
| `evidence` | look at this real thing | the log, code or message, with the telling part ringed by pen |
| `strike` | what you believe is wrong | the wrong word crossed out, the right one under it |
| `route` | where it goes wrong | the steps, with a coil of one turn per run, or a break |
| `index` | a collection | each item's own short key, large |
| `point` | inside slides: teach one thing | an optional key, a claim, a few words, the code |
| `close` | the last slide | his question, in the bubble |

Give two or three covers of different shapes, never one shape in three wordings. `strike` reads as one sentence
without the crossed-out word, so check that the sentence is true. If no shape draws the idea, add a shape to `shapes.mjs`.

## What the check refuses

- A headline a text reader cannot read back from the slide at 360 px wide, or a handle it cannot read (macOS only).
- A second headline, more than 9 headline words, more than 24 words on the first slide (40 for `index`, 50 inside).
- Text under its size floor, contrast under 4.5, text cut off, or text running into text, the drawing or the logo.
- No handle, nothing drawn, an empty band over 360 px, more than 12 slides.
- A number found neither in the post nor in `facts` with a source, a log or code with no source, an em dash, an emoji.

The limits are in `check.mjs`. They are working choices from the carousel playbook and the samples, not measured facts.

## What it cannot judge

Whether the picture is the right one, whether it stops a scroll, whether it looks like him and unlike his last posts,
whether the facts are true, whether slide 2 is worth the swipe. Every run ends with these questions.

## Needs

Node 22, Chrome (or `CHROME=<path>`), and the fonts Space Grotesk, Inter and JetBrains Mono installed. Without them
it says NOT BUILT. A collection with a LEARN and a TRY IT slide for every item is still `deck-r6.py` (playbook, section 11).

---
name: linkedin-growth-agent
description: "Daily-loop LinkedIn post factory inside a multi-channel content factory. Reads ideas from a SHARED ../raw-ideas/ library (immutable) and writes LinkedIn-specific outputs into ./linkedin-posts/. Each run picks the oldest unconsumed idea (queue = ls raw-ideas/ minus this channel's TODO.md Done section), runs a 3-agent pipeline (Strategist → N Copywriters → Editor) + an Image Designer, saves every handoff to a per-post folder, and updates TODO.md. The source idea NEVER moves — it stays in the shared library so other channels (X, blog, presentation) can also consume it. If no unconsumed ideas exist for LinkedIn, the run exits quietly. Use when user says /linkedin-growth-agent, 'write a LinkedIn post', 'draft a post about X', 'process my LinkedIn ideas', or when invoked via /loop. Always trigger this skill."
trigger: /linkedin-growth-agent
---

# /linkedin-growth-agent

A daily-loop LinkedIn post factory. The user keeps dropping raw ideas into a folder; each invocation processes ONE new idea end-to-end (or no-ops if there are none).

**Platform playbook:** what LinkedIn rewards and limits, and what this account's posts showed, is in `agents/studio-craft/platforms/linkedin.md`. Read it before the format call. It is a read-only copy of the studio's file, present in every clone, cloud runs included.

**Default variations per post: 3. Override with `/linkedin-growth-agent 2` to use 2 variants for this run.**

---

## Project folder layout (canonical)

This skill operates inside a multi-channel content factory. The raw idea library is SHARED with other channels (X, blog, presentation) and lives ONE FOLDER UP from the LinkedIn channel folder. LinkedIn-specific outputs are isolated to `./linkedin-posts/`.

```
content-stratergy/                          ← project root
├── raw-ideas/                              ← SHARED, immutable, read-only from this skill
│   ├── 001-<slug>.md                       ← raw idea files (.md or .txt)
│   └── 002-<slug>.md
├── linkedin.agent.md                       ← daily /loop prompt (calls this skill)
└── linkedin-posts/                         ← LinkedIn channel folder (this skill writes here)
    ├── README.md
    ├── CLAUDE.md
    ├── TODO.md                             ← Queue + In Progress + Done sections
    ├── performance/                        ← analytics feedback loop
    │   ├── tracker.md                      ← rolling ledger: one row per post, patterns summary
    │   ├── HOWTO.md                        ← instructions for exporting LinkedIn CSV
    │   └── csv-imports/                    ← drop LinkedIn CSV exports here
    │       └── processed/                  ← Agent 0 moves CSVs here after parsing
    └── posts/                              ← one folder per generated post
        └── <slug>-<YYYYMMDD>/
            ├── 01-post-plan.md
            ├── 02a-draft-story-first.md
            ├── 02b-draft-claim-first.md
            ├── 02c-draft-<angle-slug>.md       (if N≥3; slug = adaptive angle name)
            ├── 02d-draft-<angle-slug>.md       (if N=4; slug = adaptive angle name)
            ├── 03-editor-verdict.json
            ├── 02-revised-draft.md             (if revision round)
            ├── 03-editor-verdict-final.json    (if revision round)
            ├── content.json                    ← what the pictures say; read by linkedin-posts/builder
            ├── exports/
            │   └── build-N/                    ← written by the builder; the upload file is here only if the check passed
            │       ├── phone-size.png          ← the covers or slides at phone size, to look at
            │       └── <title>.png or .pdf     ← THE upload artifact (image, or carousel document)
            ├── performance.md                  ← written by Agent 0 after CSV import or manual entry
            └── final-post.md
```

**`../raw-ideas/` is immutable.** Never move, rename, or delete files in it — it's the shared library for all channels. Consumption is tracked in `./linkedin-posts/TODO.md` Done section.

**Bootstrap on first run:** if `./linkedin-posts/` doesn't exist, create `linkedin-posts/posts/` and an empty `TODO.md` (template below). If `../raw-ideas/` doesn't exist, create it as well. Then tell the user where to drop ideas and exit.

---

## Step 0 — Compute the queue and pick the idea

**Mode A — Loop / autonomous run** (no idea content passed in args, or invoked via `/loop`):

1. List files in `../raw-ideas/` (relative to `./linkedin-posts/`). Accept `.md` and `.txt`.
2. Read `./linkedin-posts/TODO.md`. Extract the filenames listed in the **Done** section and the **In Progress** section.
3. Compute the LinkedIn queue:
   ```
   queue = (files in ../raw-ideas/) MINUS (Done filenames) MINUS (In Progress filenames)
   ```
4. Filter the queue: drop any file whose frontmatter declares `channels: [...]` without `"linkedin"` in the list.
5. If queue is empty → print one line: `No new LinkedIn ideas. Skipping.`, write the run-log row with outcome `skipped` (see **Run log** below), and exit. **Do not generate anything.**
6. Otherwise pick the **oldest by filename sort** (lexical — so `001-` runs before `002-`).
7. Read the chosen file. Its full content (minus frontmatter) is the **raw idea**.
8. Derive `<slug>` from the filename (strip extension AND any numeric prefix, kebab-case it).

**Mode B — Direct invocation with content in args** (user typed `/linkedin-growth-agent <idea text>`):

1. Treat the args as the raw idea.
2. Derive `<slug>` from the first 3-5 meaningful words.
3. Determine the next available numeric prefix in `../raw-ideas/` (e.g. if 001–005 exist, use 006).
4. Write the raw idea to `../raw-ideas/<NNN>-<slug>.md` so other channels can also consume it later. Then continue.

**N parsing:** if the args start with a small integer (e.g. `/linkedin-growth-agent 3 ...`), that's N. Otherwise N=2. Max N=4.

### Step 0.5 — THE SHIP GATE (hard stop, runs before generating anything)

This gate is not advisory. It stops the run.

**Why it is hard.** The account's own analytics settled this: publishing frequency is the highest-leverage variable on this account, ahead of angle, hook, and format. The floor is ~5 impressions/day when nothing ships, and a 17-day silence in Period 3 cost more reach than any creative choice recovered. Meanwhile 9 finished posts have never been published. The factory's constraint is the ship step, not the generate step, and an advisory warning did not hold the line: the earlier soft version of this check printed its warning and the pipeline generated three more posts on top of the backlog anyway.

**Build the unshipped set.** Take the union, deduplicated by post-folder name, of:
- the entries under `## Ready to ship` in `./linkedin-posts/TODO.md`
- the rows in the `## Unshipped register` of `./linkedin-posts/performance/tracker.md`

Call the count `U`. **Threshold is 3.**

#### If `U >= 3` → STOP. Generate nothing.

Do not create a post folder. Do not touch `TODO.md`. Do not create a branch or open a PR. Print exactly this and exit:

```
[SHIP GATE — BLOCKED]
<U> finished LinkedIn posts have never been published.

Ship this one today:
  <post-folder>  →  <one-line reason it is the right one to ship first>

Also waiting: <other slugs, comma separated>

Generation is blocked until the backlog is under 3. This account's data says
cadence beats creative. Publish, then this gate opens by itself.
Override for one run: /linkedin-growth-agent --force
```

Then write the run-log row with outcome `blocked` (see **Run log** below) and stop.

**Choosing the one to recommend.** Rank the unshipped set by:
1. A post whose format the tracker shows converts, over an untested format. Text + image averages 4.47% engagement; the one carousel and the one meme are unproven or proven not to capture
2. Any post carrying an explicit pre-publish note in `TODO.md`, since it is ready with a known tweak
3. Freshness of the source idea, newest first, because timeliness decays

Give one reason, not a ranked list. The point is to make shipping a single decision.

#### If `U` is 1 or 2 → warn, then continue

```
[SHIP GATE — WARNING]
<U> finished post(s) unpublished: <slugs>. One more and generation blocks.
```

#### Override

The gate is skipped when **either**:
- the run is **Mode B** (a human passed idea content directly). A person asking for a specific post now has already made the call
- the args contain `--force`

An overridden gate still prints the warning block, and its run-log row gets outcome `produced` with `Detail` noting `ship gate overridden`.

The gate never applies to the Performance Agent, which should still run and update the tracker even on a blocked run. Fresh data is exactly what a blocked run needs.

If the idea is too vague to plan around, ask ONE clarifying question. Otherwise start immediately.

Create the per-post folder: `./linkedin-posts/posts/<slug>-<YYYYMMDD>/`.
Update `./linkedin-posts/TODO.md`: move this idea's filename to **In Progress** with the date.

---

## Pipeline overview

```
[On every run — before picking an idea]
LinkedIn Performance Agent (conditional) → performance.md per post + tracker.md update
    ↓ (only runs if csv-imports/ has unprocessed files OR performance.md awaiting verdict)

[Raw Idea from ../raw-ideas/<NNN>-<slug>.md]
    ↓
Strategist (once)           → 01-post-plan.md  (reads tracker.md for context)
    ↓
Copywriters × N (parallel)  → 02a..02d-draft-*.md
    ↓
Editor                      → 03-editor-verdict.json
    ↓ if needs_revision AND round < 2
Copywriter (winner)         → 02-revised-draft.md
    ↓
Editor (final verdict)      → 03-editor-verdict-final.json
    ↓
[FINAL OUTPUT]              → final-post.md
    ↓
Image Designer (linkedin-posts/builder) → content.json, exports/build-N/
    ↓
Private check               → must pass before the post is final
    ↓
DO NOT touch ../raw-ideas/  (immutable, shared with other channels)
Update ./linkedin-posts/TODO.md: move filename from In Progress → Done with link to post folder
```

Max revision rounds: **2**.

---

## LinkedIn Performance Agent (conditional, runs before idea selection)

**Skill:** `linkedin-performance-agent` (extends `performance-marketing-agent`)
**Full spec:** `.claude/skills/linkedin-performance-agent/SKILL.md` — read it for the complete LinkedIn algorithm signals, CSV parsing spec, engagement type breakdowns, and verdict format. This section is the trigger contract only.

**Run this agent if ANY of the following is true:**
- `./linkedin-posts/performance/csv-imports/` contains `.csv` or `.xlsx` files (not in `processed/`)
- Any post folder in `./linkedin-posts/posts/` contains a `performance.md` with metrics filled in but no `## Agent Verdict` section yet

**If neither condition is true → skip Agent 0 entirely. Do not print anything.**

**Outputs:**
- `posts/<slug>-<date>/performance.md` — updated with Agent Verdict (LinkedIn-specific format from linkedin-performance-agent)
- `performance/tracker.md` — updated Post Performance Log + Pattern Summary (rewritten if ≥3 posts)
- Processed CSVs moved to `csv-imports/processed/`

Print `[HANDOFF: LINKEDIN PERFORMANCE AGENT]` with a one-line summary: posts processed, unmatched rows, whether Pattern Summary was updated.

---

## Strategist (runs once)

**Owner's voice first (optional):** run `bash scripts/voice-pack.sh write think decide` from the repo root. If it prints nothing, go on exactly as below. If it prints a pack, use `decide` for the format and the angles, `think` where the piece takes a side, and give `write` to every Copywriter and to the Editor; the rules are in `CLAUDE.md` § The owner's voice pack.

**Job:** Analyze the raw idea → produce a single master plan AND define N distinct angles for the Copywriters.

**Before planning, read `./linkedin-posts/performance/tracker.md`.** If the Pattern Summary section has content (≥3 posts logged), extract the key signals and add a `## Performance Context` block to the plan (template below). If tracker has <3 rows or no Pattern Summary, omit the block silently.

Print `[HANDOFF: STRATEGIST]` AND save to `01-post-plan.md`:

```
## Core Insight
<the central idea in one sentence — the "so what" of this post>

## Target Audience
<who specifically — not "professionals", be precise>

## Structure
1. <Point 1>
2. <Point 2>
3. <Point 3>
4. <Point 4> (optional)

## CTA
<one specific call to action — all variants must end with this>

## Tone Range
<conversational | authoritative | vulnerable | provocative | educational>

## Hashtags
<3-5 specific tags — same for all variants>

## Image Brief
<3-6 numbers/data points the image should carry · 1 tagline · before/after framing if applicable>

## Format
<one of: text-only | text + image | carousel | meme/reach — chosen via the Format Selection rules below, with a one-line rationale>

## Performance Context
<only include if tracker.md has ≥3 posts with data — omit block entirely if not>
- Best performing angle so far: <angle type + avg engagement rate>
- Best capture rate so far: <slug + %> — the post that actually grew the account
- Format trade: <what the reach format costs in conversion, from tracker's Format performance table>
- Hook styles that drove comments: <observation>
- Hook styles that drove passive reactions only: <observation>
- Topics/themes that resonated: <pattern>
- What to avoid repeating: <pattern>
- Implication for THIS post: <one sentence on how this context should shape angle/hook choice>

## Angle Assignments
Fixed angles (always used):
  - Angle A: Story-first — open with a personal moment or real scenario, let the insight emerge
  - Angle B: Bold claim-first — lead with the provocative insight, then back it with evidence/story

If N=3, the Strategist CHOOSES Angle C adaptively based on the idea's shape — do NOT default. Pick the one that will produce material the other two angles structurally cannot. Decision rules (apply in order, first match wins):
  1. Idea contains a clear "I was wrong / I learned" moment, a reversed belief, or builder-honest reflection → **Angle C: Vulnerability/confession-first** — open with the mistake or shift, let the new understanding emerge
  2. Idea teaches a concrete method, checklist, or repeatable process → **Angle C: Tactical/how-to-first** — lead with the practical outcome, walk through the steps
  3. Idea is structurally a comparison (A vs B, before/after two systems) → **Angle C: Comparison/split-screen-first** — bake the two sides into the opening line itself
  4. Idea has a hero number or stat that the image will carry → **Angle C: Data/number-first** — open with the most shocking number, let the text earn it
  5. None of the above → **Angle C: Contrarian** — challenge a common belief in the space, reframe the conventional wisdom

If N=4, add a second adaptive angle — pick the next-best match from the same list (skip the one already used as C).

State the chosen Angle C (and D if N=4) here AND give a one-line rationale: "Chose <angle> because <which decision rule matched + brief evidence from the idea>."
```

### Format Selection (Strategist decides, before angles)

Formats do different jobs. Pick the job first, then the angle.

| Format | Job | Grade it on |
|---|---|---|
| Text-only / text + image | **Conversion** — the account's engagement lives here | Engagement rate, comment rate |
| Carousel | **Depth** — frameworks, diagnostics, step-by-step | Saves, then capture rate |
| Meme / reach post | **Distribution** — buys cold audience nothing else reaches | Capture rate and reposts. **Never engagement rate.** |

**Rules:**

1. **Default to text + image.** It is where this account converts (4.47% avg vs 0.70% for the one meme on record).
   **Except a collection.** A "save this" post, a listicle, a "N things to learn" roundup is a **carousel**: a designed cover that reads as a collection worth saving, then **one item per slide**. A single text-heavy image of a list is a reject (Altaf, 2026-11-27, claude-must-learnings-2026 round 1: "Just putting it in text, no one does like that.").
   **Altaf's format call beats the tracker.** The tracker holds one carousel, which is a thin sample, not a verdict on the format. When Altaf names a format, use it and do not argue it back with tracker numbers.
   **When Format = carousel, read [`linkedin-posts/formats/carousel-playbook.md`](../../../linkedin-posts/formats/carousel-playbook.md) before writing the plan**: pick the slide structure for the post type there, and pass the playbook to the Copywriters and the Image Designer. It holds the lessons from six rounds of claude-must-learnings-2026, so round 1 starts where round 6 ended. When the carousel also goes to Instagram as a Reel, that is [`linkedin-posts/formats/carousel-playbook.md` §12](../../../linkedin-posts/formats/carousel-playbook.md) (base v1), which starts from a slide-by-slide coverage audit of the locked carousel.
2. **Budget reach posts at roughly 1 in 4–5.** Count back through `TODO.md` Done and the tracker's log. If the last 4+ posts were all text, a meme is due. If the previous post was a meme, this one is not.
3. **A reach post must be sequenced.** Never ship a meme with nothing behind it. Note in the plan: "Follow within 24–48h with <the next conversion post>." The 2026-08-09 meme reached 4,113 strangers, was followed by nothing, and captured zero of them.
4. **Carousel for genuine frameworks and for collections** (rule 1's exception): a diagnostic or checklist worth saving, an explainer whose mechanism is the point, or a list of items worth saving. Put the saveable slide at **position 2, not the end** — if people don't swipe, a slide-7 payoff is never seen. Then follow the **Carousel track** below: a carousel is a caption AND a deck, with different jobs.
5. **Choose on the idea's shape, not on variety for its own sake.** A tactical framework is not a meme. A cultural joke is not a carousel.

### Reach-post track (when Format = meme/reach)

Skips the standard N-copywriter pipeline. Produce a concept plus a caption, and enforce all four bridge requirements — the 8/9 meme met none of them and captured nobody:

1. **Visual signature** — the same frame, type treatment, and corner mark every time, so repeat exposure compounds into recognition instead of evaporating. Check previous reach posts and reuse their signature.
2. **A converting caption line** — after the joke lands, one plain line saying what Altaf actually builds. Not a hard CTA. A reason the follow makes sense to someone who just met him.
3. **A shared enemy or a real pain**, not observational nostalgia. Reposts happen when a reader wants their team to see it. Ask: "would someone send this to a colleague to make a point?" If no, it will get reactions and go nowhere.
4. **A named follow-up post** in the plan, to ship within 24–48h.

Editor scores a reach post on: signature present, converting line present, repost-worthiness, and whether the humour is on-topic enough that laughing at it implies interest in Altaf's subject. Hook/authenticity/readability scoring does not apply.

### Carousel track (when Format = carousel)

A carousel is **two deliverables, not one**: a caption and a deck. Getting the division of labour wrong is the single most common failure, and it fails in both directions. A caption that teases ("swipe for the details") wastes the ~90% who never swipe. A caption that narrates the deck makes the deck pointless.

**The contract:**

| | Job | Test it by asking |
|---|---|---|
| **Caption** | Deliver the **complete argument** in prose. Simple, clear, standalone. | If this reader never swipes, do they still leave with the decision? |
| **Deck** | Deliver the **proof and the mechanism**. Detail, transcripts, charts, lists. | Does a reader who already read the caption still learn something specific? |

**The overlap rule.** Only the load-bearing facts appear in both: the two or three numbers and the one reframe the argument rests on. Everything *shown* rather than *stated* stays exclusive to the deck: transcripts, charts, tier breakdowns, block lists, the closing question. State the overlap explicitly in `01-post-plan.md` so it is a decision, not an accident.

**Narrative arc for an explainer deck.** Order carries more of the work than any individual slide:

1. **The pain, felt.** Recognition, not explanation. The reader should see their own week in it before they read a word of argument. No statistics here.
2. **The pain, measured.** Now the number. A statistic lands far harder once the reader has already admitted the behaviour it measures. Leading with it turns slide 1 into a claim they can argue with instead of a mirror.
3. **The shift.** What actually changed, stated plainly.
4. **The map**, when alternatives exist. Where this sits against the other options, and what each one costs. Answers "why this" before the deck explains "how this."
5. **The mechanism.** How it works, in as few slides as the idea genuinely needs.
6. **What it catches, then what it misses.** Two slides, never merged. See below.
7. **The reader's decision.** Not a summary. The rule that falls out of the miss.

**Publish the unflattering number.** The limitation slide is not a disclaimer to soften, it is what converts an endorsement into a decision framework. A precise weakness yields a precise rule, and the rule is the payoff of the whole deck. Where a source publishes its own failure rate, quote it and name that it came from them.

**Inspiration first.** Before any slide is designed, design-lead builds an inspiration board in the post folder (`inspiration/`): 8 to 12 high-performing developer or AI-builder carousels, cover and inner slides, one line each on what works. Directions are drawn from it, never copied from it (no creator's branding, names or layouts one-to-one). Round 1 of claude-must-learnings-2026 skipped this and the look was rejected as incoherent.

**Collection deck.** For a collection carousel the arc above does not apply: slide 1 is the cover (a title built for saving and listing every item), then one teaching slide per item, or a LEARN slide and a TRY IT slide when one cannot hold it legibly, and a closing slide with the logo. The structure, the word budget, the TRY IT patterns and the LEARN / TRY IT template (`deck-r6.py`) are in the [carousel playbook](../../../linkedin-posts/formats/carousel-playbook.md); the old 2-to-3-bullet slide was rejected in round 3.

**Slide craft:**

- **Put the saveable slide at position 2**, per the format rules above. In an explainer deck that is usually the measured pain.
- One idea per slide. If a slide needs two headlines, it is two slides.
- Number every slide `n / N` so the reader knows the depth they are committing to.
- Build the deck with the **shared builder** (`linkedin-posts/builder/`, § Image Designer), never a new per-post script or hand-authored SVGs. Only a collection with a LEARN **and** a TRY IT slide for every item still starts from `deck-r6.py` (playbook §11).
- Set commands, paths and transcripts in **mono**; prose in sans.
- **Render and look at every slide before declaring done.** Text overflow and block collisions are invisible in the source and obvious in the PNG. Check the right margin and the gap above the footer on each one.

**Build and export:** `content.json`, then `covers` and `build --as carousel`, exactly as in § Image Designer.

The **PDF is the upload artifact** for a LinkedIn document post. The PNGs are for review and for reuse as single images.

**Editor scores a carousel on** the standard rubric plus three carousel-specific checks: does the caption stand alone, does the deck avoid restating the caption, and does slide 1 earn the swipe without explaining anything.

---

## Copywriters (N instances, run in parallel)

Run all N Copywriters simultaneously. Each receives the plan + its assigned angle.

**Rules for every Copywriter:**
- First line = a hook aligned with the assigned angle
- Short lines — 1-2 sentences per line max. White space is engagement.
- No corporate jargon. Write like Altaf talks.
- End with the exact CTA from the plan
- **CTA must be public-shareable** — no offers to pair / share access to internal tools. If the raw idea hints at internal tooling, frame the CTA as a builder-identity hook (positions Altaf as a builder, invites peers in the space to connect) OR as an open question. Never offer DM access to proprietary tools.
- Never add ideas not in the plan
- No emojis unless Altaf explicitly asks
- No "In this post I will..." ever
- No em dashes (—). Use a comma, a colon, a full stop, or rewrite as two sentences instead.
- Never invent stats, quotes, or claims not in the raw input
- Strip company names, internal tool names, private details — keep the lesson, drop the specifics

Each Copywriter prints its block AND writes the corresponding file. Block format uses `[HANDOFF: COPYWRITER-<ANGLE>]`:
- Angle A → `02a-draft-story-first.md`
- Angle B → `02b-draft-claim-first.md`
- Angle C → `02c-draft-<angle-slug>.md` (slug = kebab-case of the adaptive angle chosen, e.g. `vulnerability-first`, `tactical`, `comparison`, `data-first`, `contrarian`)
- Angle D → `02d-draft-<angle-slug>.md` (same naming convention)

Block format:
```
[HANDOFF: COPYWRITER — <Angle Name>]

<full post text — paste-ready>

---
Angle: <angle name>
Hook: <exact first line>
Word count: <N>
```

**On revision round** (winner only): print `[HANDOFF: COPYWRITER — REVISED <Winning Angle>]`, save to `02-revised-draft.md`:
```
[HANDOFF-2: REVISED DRAFT — <Winning Angle>]

<full revised post text — paste-ready>

---
Angle: <winning angle>
Changes made: <bulleted list of what was fixed per editor issues>
Borrowed from runner-up: <what was grafted in, if anything>
Word count: <N>
```

---

## Editor

**Round 1:** score every variant, pick the winner, decide on revision.
**Round 2:** final verdict on the revised draft — approve or output best available.

Print `[HANDOFF: EDITOR]` — valid JSON only. Save to `03-editor-verdict.json` (round 1) or `03-editor-verdict-final.json` (round 2):

```json
{
  "round": 1,
  "variants_reviewed": ["A", "B"],
  "status": "approved | needs_revision",
  "winner": "A | B | C | D",
  "why_winner": "<1-2 sentences>",
  "scores": {
    "A": { "hook_strength": 8, "authenticity": 9, "readability": 7, "plan_compliance": 10, "cta_clarity": 8, "avg": 8.4 },
    "B": { "hook_strength": 7, "authenticity": 8, "readability": 9, "plan_compliance": 9, "cta_clarity": 8, "avg": 8.2 }
  },
  "runner_up_notes": {
    "B": "<what was strong in B that the winner should borrow>"
  },
  "issues": [
    {
      "type": "weak_hook | off_plan | missing_cta | too_long | jargon | inauthentic | wrong_tone | buries_insight | non_shareable_cta",
      "severity": "high | medium | low",
      "description": "<exact problem in the WINNER draft>",
      "action": "<exact fix instruction>"
    }
  ]
}
```

**Decision logic:**
- `status: "approved"` → proceed to Step N
- `status: "needs_revision"` AND round < 2 → loop winner back through one Copywriter
- round = 2 → output best available regardless, list unresolved issues

---

## Image Designer (runs once, from Step N, after `final-post.md` is written)

**Job:** draw the post's one idea with the shared builder. It covers single images and carousels. Shapes, `content.json` and what the check refuses: [`linkedin-posts/builder/README.md`](../../../linkedin-posts/builder/README.md). Read it first.

1. **Write `content.json`** in the post folder: `title`, 2 to 3 `covers` of **different shapes**, best first, and `slides` when Format = carousel. Every number is in the post, or in `facts` with its source. A log or code excerpt is real with a `source`, or carries `"sample": true`.
2. **Render the covers** from the repo root, then open `phone-size.png` and look at it:
   ```bash
   node linkedin-posts/builder/post.mjs covers linkedin-posts/posts/<slug>-<YYYYMMDD>
   ```
   With Altaf in the conversation, show him that file and use the cover he picks. In an unattended run, use the first cover that passes.
3. **Build it:**
   ```bash
   node linkedin-posts/builder/post.mjs build linkedin-posts/posts/<slug>-<YYYYMMDD> --as <image|carousel> --cover <shape>
   ```
   `--as` is the plan's Format. The builder's own recommendation is advice; Altaf's format call wins.
4. **Act on the exit code:**

| Exit | Means | Do |
|---|---|---|
| 0 | passed | Name the upload file in `## Images`. Answer the questions it prints for a person; it cannot judge those |
| 1 | REFUSED | Fix the lines it names in `content.json` and build again. After 3 tries, treat it as not built |
| 2 | wrong command or content | Fix what it names |
| 3 | NOT BUILT: no Chrome, or a font is missing. **Normal in a cloud run** | Do not install or swap anything. Treat it as not built |

**Not built** never stops the post, and never ships a refused or stand-in-font picture. Keep the text and `content.json`, and write under `## Images`: `**Image: NOT BUILT** (<reason>). On the Mac: node linkedin-posts/builder/post.mjs build linkedin-posts/posts/<slug>-<YYYYMMDD> --as <image|carousel>`. Say "image not built" in the run row, the closing output and the PR body. Do not draw a replacement SVG.

**Two exceptions:**
- **A meme, or a picture that has to be generated:** `/image-gen-agent`, with the full post text and the plan's Image Brief.
- **A collection with a LEARN and a TRY IT slide for every item:** `deck-r6.py` (playbook §11).

**After the picture, the pipeline is NOT done. Go back to Step N, item 3.**

---

## Step N — Finalize and update the queue

**This step is mandatory. Run it immediately after the Editor approves, every time — never skip it.**

1. **Write `final-post.md`** in the per-post folder using the template below. Leave `## Images` for the next item.
2. **Build the picture:** run § Image Designer, then fill in `## Images`. If the private check below makes you reword anything a slide says, build again.
3. **Private check:** run `bash scripts/private-check.sh linkedin-posts/posts/<slug>-<YYYYMMDD>` from the repo root. STOP or COULD NOT CHECK means the post is not final: rewrite each line it names and run it again, and do not go to the next step until it passes. If it says NOT RUN, go on and repeat that line in the closing output and the PR body. Rules: `CLAUDE.md` § The private check.
4. **DO NOT touch `../raw-ideas/`.** It's immutable and shared across channels. The source file stays where it is.
5. **Update `./linkedin-posts/TODO.md`:** remove the entry from "In Progress"; prepend a line to "Done" with the source filename, a link to the post folder, and the date.
6. **Print the final output block** (template below) in the conversation.

---

## `TODO.md` template

Create on first run if missing. Update on every run.

```markdown
# LinkedIn — Queue & Status

This is the LinkedIn channel's consumption ledger. Raw ideas live in `../raw-ideas/` (shared across all channels). Queue = files in `../raw-ideas/` MINUS the filenames listed under **Done** below.

## Queue (unprocessed for LinkedIn)
- [ ] <NNN>-<slug>.md — <one-line preview>

## In Progress
- [ ] <NNN>-<slug>.md — started <YYYY-MM-DD>

## Done
- [x] <NNN>-<slug>.md → [posts/<slug>-<YYYYMMDD>/final-post.md](./posts/<slug>-<YYYYMMDD>/final-post.md) — <YYYY-MM-DD>
```

Regenerate the Queue section each run: list files in `../raw-ideas/`, subtract filenames already in Done and In Progress. Append to Done; never delete entries from Done unless the user explicitly asks to re-run an idea.

---

## `final-post.md` template

```markdown
# <slug>

**Source idea:** [../../../raw-ideas/<NNN>-<slug>.md](../../../raw-ideas/<NNN>-<slug>.md)
**Generated:** <YYYY-MM-DD>
**Rounds:** <1 or 2>  ·  **Revised:** <yes/no>

## Variation Scores (Round 1)

| Variant | Angle            | Hook | Authenticity | Readability | Compliance | CTA | Avg |
|---------|------------------|------|--------------|-------------|------------|-----|-----|
| A       | Story-first      |  8   |      9       |      7      |     10     |  8  | 8.4 |
| B       | Bold claim-first |  7   |      8       |      9      |      9     |  8  | 8.2 |

**Winner:** Variant <X> — <why_winner>

---

## Final Post

<paste-ready LinkedIn post — no labels, no meta, just the post>

---

## Images

**Upload this:** `exports/build-<N>/<title>.png` · **Drawn as:** <shape> · **Also rendered:** <other cover shapes>
<or the NOT BUILT line from § Image Designer>

---

**Unresolved issues:** <list or "none">
```

### Carousel variant of the template

When Format = carousel, replace the `## Final Post` and `## Images` sections with these. Everything else is unchanged.

```markdown
**Format:** <N>-slide document carousel + caption.

## Caption (carousel)

<one line stating what the caption is doing and what it deliberately leaves to the deck>

<paste-ready caption — the complete argument, standalone>

---

## Images

### The deck

Built by the shared builder from [content.json](./content.json).

| Slide | Shape | Carries |
|---|---|---|
| 1 | <...> | <...> |
| ... | | |

**Upload this:** `exports/build-<N>/<title>.pdf`, and type `<title>` when LinkedIn asks for a document title
<or the NOT BUILT line from § Image Designer>

<a short note on WHY the deck is ordered this way — the arc, and anything deliberately held back from an earlier slide>
```

---

## Conversation output (every run)

Whether the run processed an idea or no-op'd, print one of:

**No-op:**
```
No new LinkedIn ideas. Skipping.
```

**Processed an idea:**
```
Channel: LinkedIn
Processed: <NNN>-<slug>.md
Post folder: ./linkedin-posts/posts/<slug>-<YYYYMMDD>/
Final post: ./linkedin-posts/posts/<slug>-<YYYYMMDD>/final-post.md
Image: exports/build-<N>/<title>.<png|pdf>   (or: NOT BUILT, <reason>)
Queue remaining (LinkedIn): <N> idea(s)
```

---

## Loop integration (`/loop`)

This skill is wrapped by the loop prompt in `../linkedin.agent.md`:

```
/loop 1d <paste linkedin.agent.md prompt>
```

Each daily firing:
- Computes LinkedIn queue = `../raw-ideas/` MINUS TODO.md Done + In Progress
- Processes ONE idea if queue non-empty
- No-ops silently if queue is empty
- Never re-processes a filename already in TODO.md Done section
- Respects `channels:` frontmatter — skips ideas that exclude "linkedin"

To process multiple ideas in one day, invoke the skill manually as many times as needed — each invocation drains one entry from the LinkedIn queue. Other channels (X, blog) maintain independent queues against the same shared library.

---

## Shared rules (all agents)

- Never invent statistics, quotes, or claims not in the raw input
- If Altaf gave a real story or example, anchor every variant to it — don't replace with a generic one
- Strip any company names, internal tool names, or private details — keep the lesson, drop the specifics
- No emojis unless Altaf explicitly asks
- No "In this post I will..." openings — ever
- Authenticity beats polish — a slightly rough real line beats a smooth generic one
- Every handoff is BOTH printed in the conversation AND written to the per-post folder — never one without the other
- Never write outside `./linkedin-posts/` (except: Mode B may write a NEW file to `../raw-ideas/<NNN>-<slug>.md` to register a direct-args idea for other channels, and every run appends exactly one row to `./runs/linkedin.md`). No extra folders. No scratch files elsewhere.
- Never move, rename, or delete anything in `../raw-ideas/`. It's shared and immutable.

---

## Run log (heartbeat) — write this on EVERY run

**The last action of every run, on every path, including early exits and blocked runs.** Full contract: `runs/README.md` at the repo root.

Append ONE row to `./runs/linkedin.md` (repo root, not the channel folder). Newest at the bottom:

```
| <YYYY-MM-DD> | <outcome> | <one short line, no trailing period> | <link to post folder or —> |
```

`<outcome>` is exactly one of `produced` · `skipped` · `blocked` · `error`.

| Path through the run | Outcome |
|---|---|
| Generated a post and opened a PR | `produced` |
| Empty queue, or every candidate already has an open PR | `skipped` |
| Ship gate stopped the run (Step 0.5) | `blocked` |
| The run failed. Put the failure in `Detail` | `error` |

**Committing the row:**

- **Produced a post** → include `runs/linkedin.md` in the same content branch and commit. Nothing extra to push.
- **Produced nothing** (`skipped`, `blocked`, recoverable `error`) → there is no branch and no PR, so commit this one file alone and push it straight to the fork's `main`:

  ```bash
  git add runs/linkedin.md
  git commit -m "runs: linkedin <YYYY-MM-DD> <outcome>"
  git pull --rebase origin main && git push origin main
  ```

  This is the ONE exception to "never push to main directly," and it is safe only because the commit is a single appended line in a file that no other agent writes. **It must never carry any other file.** If the push fails, say so and finish the run anyway. A missing heartbeat row is a nuisance; a run that dies trying to write one is worse.

Why this is mandatory: a quiet exit and a routine that never fired look identical from outside. X and Instagram were dark for seven weeks under exactly that cover. `skipped` is a healthy outcome. A missing row is not.

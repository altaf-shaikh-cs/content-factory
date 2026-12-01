# Refine loop — claude-must-learnings-2026

One section per round, newest at the bottom. A round ends with scores against the bar below and the
questions Altaf answers before the next round. The post ships only on a round that clears the bar.

## The pass bar

Scored on the Editor's 5 dimensions (1 to 10), same rubric as `03-editor-verdict.json`.

| Gate | Threshold |
|---|---|
| Every dimension | 8 or above |
| Average | 8.5 or above (the level of the three reference posts, below) |
| Facts | 0 open flags in the caption or image: every line in [04-fact-check.md](./04-fact-check.md) is confirmed, reworded, or accepted by Altaf |
| Placeholders | 0 `[[ALTAF: ...]]` left |
| Image | design-lead critique on the PNG is `pass` for the chosen look |
| Rules | No emoji, no em dash, no invented stat, no company or internal tool name, CTA is Save |

### Reference calibration

The three reference posts, scored retroactively on the same rubric so the bar has an anchor.
Engagement rates are the tracker's.

| Reference | Format | Eng. rate | Hook | Auth. | Read. | Compl. | CTA | Avg | What carries it |
|---|---|---|---|---|---|---|---|---|---|
| gen-ai-roadmap-20260614 | text + image | 7.69% | 7 | 10 | 8 | 9 | 8 | 8.4 | A real moment ("I kept opening new tabs"), a map small on purpose |
| claude-vs-codex-20260607 | text + image | 5.09% | 9 | 9 | 7 | 9 | 8 | 8.4 | A concrete observed result in line 1, then the experiment |
| claude-four-building-blocks-20260805 (v2) | text + image | 5.15% | 9 | 9 | 8 | 9 | 8 | 8.6 | Both sides of the comparison in line 1; "re-onboarding the same hire every morning" |

Common thread: each wins on one specific, first-person moment. None of them is a bare list.

---

## Round 1 — 2026-11-27

**Inputs:** Altaf's idea ([raw-ideas/011](../../../raw-ideas/011-claude-must-learnings-2026.md)) · fact check against public Anthropic docs · [01-post-plan.md](./01-post-plan.md) (5 hooks, format call).
**Hook:** H1 "If Claude is a chat box for you, you are using the smallest part of it."
**Format:** text + one portrait image (cheat sheet), not a carousel. Reason in the plan.
**Caption:** [final-post.md](./final-post.md)

### Scores

| Hook | Authenticity | Readability | Compliance | CTA | Avg | Bar |
|---|---|---|---|---|---|---|
| 8 | **6** | 8 | 9 | 8 | **7.8** | **fail**: authenticity under 8, average under 8.5, 1 placeholder, 2 facts waiting on Altaf |

Against the references: hook and structure match them; authenticity is the gap. This draft has one
first-person line, and every reference wins on a real moment.

### Facts flagged (detail in 04-fact-check.md)

- "One screen shows context, connectors and background jobs": not one screen, separate panes in the same app. Caption says "the same app".
- "No separate coding tool needed in 2026": oversells; Anthropic ships Claude Code for VS Code and JetBrains too. Caption uses "For most of my day, I stopped switching between editor, terminal and browser", which Altaf must confirm.
- "Routines" is now publicly "scheduled tasks (formerly routines)", research preview.
- "Nested sessions" is not Anthropic's term: background subagents (also background sessions, `/fork`). "No worktrees" holds by default for subagents only.
- Artifacts: "React" not confirmed by name, so not used.

### Round 1 visuals (design-lead, 6 critique rounds on the PNG, verdict `pass` for both)

| File | Look | Size | Verdict |
|---|---|---|---|
| [exports/impact-1.png](./exports/impact-1.png) | Checklist sheet you tick: white sheet, empty checkboxes, bonus on a green dotted branch | 1080x1350 | pass |
| [exports/impact-2.png](./exports/impact-2.png) | Printed contents page, ink green: Charter serif, brass numerals hanging in the margin | 1080x1350 | pass |

Built by [make-impact.py](./make-impact.py) from one item list; bonus 2 is one line to uncomment.
Critique log: dexters-lab `bench/active/2026-11-27-draft-the-must-know-claude-features-of-2026-linkedin-post-ro/visual-check.md`.

### Round 2 actions

1. Add one real moment from Altaf (answer Q1) as the hook (H5) or as line 3 under H1.
2. Resolve bonus 2 and the Claude Code line (Q2), then remove the placeholder.
3. Image text (design-lead, one data-list edit): scheduled tasks says what runs and that the laptop can be closed; connectors "Your tools, wired into Claude"; subagents "Hand off a long task, it reports back".
4. Trim items 2 and 4 to one line each.

### Questions for Altaf

1. What one moment from your year shows this best? For example, the first day you did not open a separate terminal, or something a scheduled task finished while your laptop was closed. This closes the authenticity gap.
2. Bonus 2: keep Skills, swap to Hooks, or drop it? And is "For most of my day, I stopped switching between editor, terminal and browser" true for you, or do you want your original claim with its risk noted?
3. Which look: the checklist sheet (impact-1) or the ink-green contents page (impact-2)? And should this ship before or after the year-end format drafts from 2026-11-23? The ship gate count is 4.

### Round 1 verdict (Altaf, 2026-11-27): rejected outright

- **Format:** it must be a carousel of at least 7 slides. Slide 1 a cover, designed so the post
  reads as a collection worth saving, with a title that pulls people in. Then one feature per
  slide: Claude Code, Artifacts, Scheduled tasks, Connectors, Plugins. The last slide is the bonus
  (background subagents). "Just putting it in text, no one does like that."
- **Look:** theme, build, UI/UX and text did not match each other, and none of it was good.
  Neither image (impact-1, impact-2) is kept.
- **Process:** find inspiration (strong developer carousels) before anything is built, so the
  structure and look are grounded in carousels that work.
- Q1 (the real moment) and Q2 (bonus 2, the Claude Code line) are still open. Q3 is answered:
  neither look.

### Lessons (promoted into `linkedin-posts/CLAUDE.md` and the growth-agent skill's Format Selection)

1. A collection or "save this" post is a carousel: a designed cover, then one item per slide.
2. The tracker's carousel engagement numbers do not override Altaf's format call. Round 1 chose
   text + image because the tracker holds one carousel; that is a thin sample, not a rule.
3. A single text-heavy image for a listicle is a reject.
4. Visual work starts from an inspiration board of carousels that perform, not from a blank brief.

---

## Round 2 — 2026-11-27 (visual directions)

Three looks, cover and Claude Code slide each, from the inspiration board ([deck-r2.py](./deck-r2.py),
`exports/round-2/`): a-workbench (cream editorial), b-poster (yellow, condensed caps), c-editor
(markdown file in an editor). **Altaf picked B poster**, palette to change: first dark navy with
orange, then final **purple and white, the TeachMeBro theme**.

## Round 3 — 2026-11-27 (the full carousel)

**Built:** [deck-r3.py](./deck-r3.py), 7 slides at 1080x1350 plus the PDF, in `exports/round-3/`:
cover, Claude Code, Artifacts, Scheduled tasks, Connectors, Plugins, Bonus: background subagents.
PDF: `exports/round-3/claude-is-not-a-chat-box.pdf` (7 pages, 4:5).
**Theme:** [teachmebro-theme.md](./teachmebro-theme.md), the `TEACHMEBRO` dict in the script; one
dict swap re-renders every slide.

**System:** B's layout kept: a progress bar of 7 segments (this slide lit white), a white FEATURE nn
tag (BONUS in deep purple), the name in Futura Condensed caps at 136 px in the same place on every
slide, one line with its key words on a white marker box, one deep-purple UI frame that shows the
feature working, 2 or 3 bullets, and the same footer (name, handle, n / 7, a swipe arrow; SAVE IT on 7).

**Copy changes against 02-carousel-copy.md** (all from 04-fact-check.md):
- Claude Code one line is the softened coding-tool line: "One session reads the code, runs it and
  checks the page." Bullet 3 says "in the same app", not "one screen".
- Scheduled tasks: the trigger list moved into the frame (Schedule / API call / GitHub event chips);
  bullets keep "close the laptop" and "Formerly routines, now a research preview".
- Plugins: the four bundled parts moved into the frame; bullets are /plugin and sharing.
- Bonus: "A helper session inside yours. Hand it a long task, it reports back." is the nested-session
  idea in plain words; the public name "background subagents" is the title.
- Cover list ends "+1 Background subagents" so 5 + 1 = the subtitle's 6. Bonus 2 stays out.

**Critique (design-lead, 6 render rounds on the PNG, 360 px phone sheet each round):** fixed frames
that were taller than their content (empty bands), duplicate initials in the connectors list, a
plugin icon that read as a stop button, a status that repeated the slide's one line, marker boxes
touching neighbouring words, a progress cue whose read and current segments were the same colour.
Floor: slop-scan 0 findings on all 7 SVGs and the script; contrast 0 failing (lowest 4.74, lavender
handle on purple). Verdict: **pass** for this round's brief.

### Open for Altaf

1. Q1 (the real moment for the caption) and Q2 (bonus 2; and whether "For most of my day, I stopped
   switching between editor, terminal and browser" is true for him) are still open from round 1.
2. A close slide (a save/follow card) is not built: the coordinator set 7 slides. Three boards in
   inspiration/ end on one (01, 03, 06); it is one function to add if he wants 8.
3. The purple is inferred from past posts, not a written brand file: confirm `#7C3AED` or give the hex.

### Round 3 verdict (Altaf, 2026-11-28)

"It's good but content detailing on each slide is not enough." The look (B poster, TeachMeBro purple
and white) and the cover stay. The slides were a teaser line and 2 or 3 bullets; a "save this"
reference has to teach enough to be worth coming back to. The round-3 limit of 2 to 3 bullets is dropped.

## Round 4 — 2026-11-28 (the teaching carousel)

**Copy:** [02-carousel-copy-r4.md](./02-carousel-copy-r4.md). Every feature slide carries **what it
is, why you care, 4 or 5 uses, a try-it, and a tip or gotcha**. Try-it lines are copied from the docs:
the native install line, `/init`, `/schedule daily PR review at 9am`, `claude mcp add --transport http`,
`/plugin install commit-commands@claude-plugins-official`, a subagent file with `background: true`.
**Facts:** 30 new rows R4-01 to R4-30 in [04-fact-check.md](./04-fact-check.md), from two read-only doc
checks. Three candidate claims were not found and left out (R4-24 teammates prompted to install a
plugin, R4-29 subagents cannot ask questions, R4-30 artifact versions); "Mermaid" and "React" stay out;
the `--scope` flag is described in words because its spelling was not shown. Open flags in the image: 0.

**Built:** [deck-r4.py](./deck-r4.py), **13 slides** at 1080x1350 plus a 13-page PDF in `exports/round-4/`.
Each feature is split into two slides: **LEARN** (name, one line, what, why, numbered uses) and **TRY IT**
(a terminal with the command, then the tip in a white card). About 200 words per feature only fit on
one slide below the phone floor; every feature is split so the name sits in the same place on every
slide. The script picks the largest body size that fits all slides (33 px, about 11 px on a 360 px
phone) and stops the build on any overflow.

**Critique (design-lead):** 4 render rounds, plus the blind three-critic pass owed from round 3
(image-only). The blind read: "an educational dev-tool carousel in learn-then-try pairs, for
developers, bold". Six design findings fixed; the rest waived with reasons. Slop scan and contrast 0
findings, lowest contrast 4.71. Verdict **pass**. Log: dexters-lab card `visual-check.md`, Round 4 card.

**Copy fixes after the critics (content-lead, re-rendered, overflow check passed):** four "X, not Y"
why lines cut to the positive half; What it is no longer repeats the one line on Claude Code,
Scheduled tasks and the bonus; the PR-review use says "every day at 9" to match the `daily` command.

### Open for Altaf

1. **Body type is 11 px on a phone**, the floor, not comfortable reading. The blind user critic called
   it "at the edge" but readable. Cutting each feature to 4 uses would buy about 2 px. Keep the density
   or trade one use per feature for size?
2. **The cover** (kept as asked): its "04" is a feature number, so a reader swipes to the wrong slide in
   a 13-slide deck, and "6 features" against "05 + 1" makes readers count. Renumber the cover to slide
   numbers, or keep it?
3. **13 slides.** LinkedIn takes it; if he prefers fewer, the two shortest pairs (Plugins, Scheduled
   tasks) could go back to one slide each at a smaller body size.
4. Still open from round 1: Q1 (the real moment for the caption) and Q2 (bonus 2; the coding-tool line).
   The caption in final-post.md is round 1's and has not been rewritten for the carousel.
5. Smaller critic notes, not fixed: "MCP" is never spelled out; Connectors has no claude.ai way to try
   it; no worked example for `<name> <url>`.

### Lesson (promoted into `linkedin-posts/CLAUDE.md`, Carousels)

A save-worthy carousel teaches on every slide: what it is, why it matters, concrete uses, a try-it the
reader can copy, and a tip. A teaser line plus 2 or 3 bullets is a reject for a "save this" post.

### Round 4 verdict (Altaf, 2026-11-28)

Value first: read every slide as a developer whose day looks like his; information alone does not get
saved. Claude Code LEARN must say it boldly, as his own experience (it replaced his editor). The Claude
Code TRY IT was wrong: the install line, `cd && claude` and `/init` have no worth there, and showing
commands makes the reader think they must run them when Claude does the work in the same window.

## Round 5 — 2026-11-28 (value first: one screen, asks instead of commands)

**Copy:** [02-carousel-copy-r5.md](./02-carousel-copy-r5.md). **Facts:** 17 rows R5-01 to R5-17 in
[04-fact-check.md](./04-fact-check.md), from one read-only doc check of the desktop app and the UI
paths. R5-01 records "It replaced my editor. I moved my day into it." as Altaf's first-person claim,
his call over row 1c. R5-10 settles row 1b: the Code tab's panes sit side by side in one window.
Not used: "/agents > Generate with Claude" and "run this in the background" (not found).

**Built:** [deck-r5.py](./deck-r5.py), 13 slides plus a 13-page PDF in `exports/round-5/`, body 33 px as in r4.

| Slide | Round 4 | Round 5 |
|---|---|---|
| 2 Claude Code LEARN | "Reads the code, runs it and checks the page."; 5 uses | "It replaced my editor. I moved my day into it."; Chrome use dropped; why = one window |
| 3 Claude Code | terminal: install line, `cd && claude`, a prompt; `/init` tip | redrawn one-window desktop mockup, 8 icon-led parts (terminal, browser, diff, context, model, background tasks, connectors, past sessions), a UI start step, neutral sample content |
| 5 Artifacts | prompt in a "claude.ai" frame | same words as a "Just ask Claude" chat message |
| 7 Scheduled tasks | `/schedule ...` in a terminal frame | the same ask as a Claude Code chat message, plus "claude.ai/code/routines > New task" |
| 9 Connectors | `claude mcp add --transport http <name> <url>`, `/mcp` | Customize > Connectors click path, custom connector by URL, then an ask on a ticket |
| 11 Plugins | `/plugin install commit-commands@...` | Customize > Plugins > Discover; the Code tab's + > Add plugins |
| 13 Bonus | a 7-line subagent YAML file | the docs' own ask: "Use a subagent to run the test suite and report only the failing tests..." |

**Critique (design-lead):** 4 render rounds plus the three blind critics; slop scan and contrast 0
findings. Verdict **pass**. Log: dexters-lab card `visual-check.md`, Round 5. Content-lead then fixed
three of the critics' copy flags and re-rendered (overflow check passed): "Just ask Claude Code" on 7
and 13 (`/schedule` and subagents need a Claude Code session), "click the Code tab" on 3, and a named
ticket instead of "ticket 142" on 9.

### Open for Altaf

1. **Slide 3 is the densest slide**: the legend is 9 px on a phone, the window text 6 to 8 px (a picture;
   the legend carries the words). Accept, or split the legend onto its own slide (14 slides)?
2. Slide 11 names no plugin to try; "Arrange the panes side by side" says no how; MCP, hooks and LSP
   are never defined (open since round 4). The connectors list on slide 9 was dropped for room.
3. Still open: Q1 (the real moment for the caption), bonus 2, the cover's numbering, the bigger-text
   question. The caption in final-post.md is still round 1's.

### Lessons (promoted into `linkedin-posts/CLAUDE.md`, Carousels)

1. Every slide gives practical value the reader can connect to their own work; information alone is a reject.
2. A TRY IT slide never shows a setup or shell command when the tool does the work for the reader: show
   the outcome or the ask.

## Round 6 — 2026-11-28 (glanceable LEARN slides, payoff over setup, logo palette, a close)

**Altaf on round 5**, in five notes folded into this round:
1. **Artifacts:** 04 LEARN has far too much text; the examples are good because they can be glanced at.
   05 TRY IT should be a dashboard prompt plus the dashboard it makes.
2. **Scheduled tasks:** "formerly routines, now research preview" does not make sense; the 07 gotcha is
   not good. Show the value: the workflow running every morning.
3. **Connectors:** the slides give no value. Show connectors as superpowers (an Infinity Stones nod in
   text, original art), the payoff per tool, and the pain it removes.
4. **Plugins:** same principle. A plugin is a ready-made skill set; show one real plugin and what it unlocks.
5. **Bonus:** the agent file and the worktree gotcha are of no use. The real use is protecting focus:
   hand the interruption to the background and keep building. Plus his logo and a closing slide.

**Copy:** [02-carousel-copy-r6.md](./02-carousel-copy-r6.md). **Word budget:** a LEARN slide carries at most
50 words of prose (one line, what, why, use details); labels, chips and tiles do not count.

| LEARN | r5 prose | r6 prose | How |
|---|---|---|---|
| 02 Claude Code | 90 | 50 | use details cut to their verbs |
| 04 Artifacts | 100 | 23 | uses become 7 icon tiles |
| 06 Scheduled tasks | 63 | 31 | "formerly routines" line gone; a Preview chip |
| 08 Connectors | 88 | 31 | a power-up meter of 7 connector chips with payoffs |
| 10 Plugins | 70 | 29 | a loadout of 5 abilities with payoffs |
| 12 Bonus | 66 | 30 | 7 interruption chips handed to a background lane |

**TRY IT:** 05 a CSV-to-dashboard ask plus a redrawn dashboard (sample data, labelled). 07 keeps
`/schedule daily PR review at 9am`; the gotcha becomes a one-morning timeline (09:00 runs with the laptop
closed, the review waits at standup; no number). 09 "Fix the login-timeout ticket." then reads ticket >
changes code > opens PR > moves ticket to In Review, with a before/after line. 11 pr-review-toolkit
(official marketplace): "Review my changes before I open the PR." and what its agents now check. 13 two
lanes: the feature keeps going while a subagent fixes "CI went red: auth token expired" and reports back.
No command, install path, agent file or worktree on any slide.

**Facts:** rows R6-01 to R6-17. Connectors named only where the directory lists them (Jira as Atlassian
MCP, Descript as the video editor); Canva out (actions not checked). GitHub "PRs and commits" is true in
Claude Code via git and `gh`; the claude.ai GitHub integration is read-only (R6-09). Jira create, edit and
transition are Atlassian's documented tools. Interruption chips are sourced as common except "Token
expired" (Altaf's own). No interruption-cost figure is used: the popular "23 minutes" could not be traced
to a primary source.

**Brand:** logo copied to `content-factory/brand/teachmebro/` (wordmark webp + png, transparent mark).
Sampled `#2900B5` / `#3119CC` / `#AD5CD5`; the old `#7C3AED` did not match, so the palette is re-based on
the logo (page `#2900B5`, violet `#AD5CD5`; full table in [teachmebro-theme.md](./teachmebro-theme.md)).
This answers round 3's open purple question.

**Built:** [deck-r6.py](./deck-r6.py), **14 slides** plus a 14-page PDF in `exports/round-6/`. LEARN body
41 px (13.7 px on a phone, was 11). Slide 14 is a logo close (Save, Share, Follow); SAVE IT moved there.

**Critique (design-lead):** two passes, 3 and 4 render rounds, blind critics each pass; slop scan and
contrast 0 findings (lowest 4.63). Verdict **pass**. Content-lead then fixed three critic flags and
re-rendered: 11 "A kit of review agents, one install." (was "Six", above five lines), 14 "Share with a dev
on your team." (the old line read as a dig at the reader), 09 tool tag "Claude Code" (was "your repo").

### Open for Altaf

1. **"Infinity Stone"** is a franchise term in the 08 headline, as he asked; critics read it as a joke
   the slide never develops, and it forces 08's line to 46 px. Keep, or say "superpower"?
2. Every TRY IT says "Just ask Claude Code"; chat-window readers were unsure whether it works there.
3. 13 "renews it" made a critic ask about approval; "Connectors are MCP servers" and "own context" are jargon.
4. Footnotes are about 9 px on a phone. Still open: Q1 (the real moment), the caption (round 1's), the cover numbering.

### Lessons (promoted into `linkedin-posts/CLAUDE.md`, Carousels)

1. A LEARN slide is glanceable: at most 50 words of explanation prose; the examples carry the slide.
2. Frame a capability by the payoff and the pain it removes, not by its setup.

## Locked — 2026-11-28

**Altaf locked round 6 as is** (14 slides, logo palette `#2900B5` / `#AD5CD5`). The round-6 open questions
(Infinity Stone line, "Just ask Claude Code", jargon, footnotes, cover numbering) are closed as built.

**Posting packs** in [ready/](./ready/), for Altaf to post by hand on 2026-11-29:
- `ready/linkedin/`: the PDF as "Claude is not a chat box - 6 features to learn before 2026 ends.pdf", caption.md.
- `ready/instagram/`: the same 14 slides in the classic `#7C3AED` palette (`DECK_THEME=classic` in
  [deck-r6.py](./deck-r6.py); the default `logo` theme renders LinkedIn byte-identical), 1080x1350 PNG,
  caption.md. Size: 4:5, because carousels take the first image's ratio and 3:4 inside a carousel is not
  confirmed by an official source (Buffer, March 2026: carousels show portrait at 4:5); critical content
  sits inside the centre 1012 px for the 3:4 grid preview. design-lead critique: pass.
- `ready/POSTING.md`: times, slide-1 alt text, manual steps, the ship-gate verdict.

Captions rewritten for the carousel (round 1's caption is superseded); each works without Altaf's real
moment and offers one optional line, marked `[[OPTIONAL, ALTAF: ...]]`.

## Reel, iteration 1 — 2026-11-29

**Ask (Altaf, 2026-11-29):** the LinkedIn carousel is posted. On Instagram, a Reel instead of the image
carousel: the topics as one flow, motion graphics, lighter and more fun, from the carousel's structure.
His own caption is the Reel caption ([ready/instagram/caption.md](./ready/instagram/caption.md)), kept word for
word with four open flags.

**Built:** [reel/storyboard.md](./reel/storyboard.md) (words: content-lead) → [reel/index.html](./reel/index.html)
and [reel/cover.html](./reel/cover.html) (motion: design-lead), rebuilt with `bash reel/render.sh`.

| | |
|---|---|
| Export | `reel/exports/reel-v1.mp4`: H.264 High, yuv420p, 1080x1920, 30 fps, 38.0 s, silent AAC, +faststart, 3.0 MB |
| Cover | `reel/exports/cover-v1.png`: 1080x1920, every word inside y 300 to 1620 (the 3:4 grid crop) |
| Renderer | HyperFrames 0.8.128, WAAPI adapter (no GSAP, no CDN); components redrawn at reel scale, since the slide SVGs set in-frame text at 15 to 33 px, under the 36 px floor |
| Hook | A, "CLAUDE IS NOT A CHAT BOX." over a chat bubble that breaks into the six features at 1.0 s. Not chosen: B "Stop using Claude like a chat box" (repeats the caption's first line), C "6 Claude features to learn before 2026 ends" (no tension) |
| Audio | silent export on a 120 BPM beat map (every cut and key hit on a 0.5 s grid), for trending audio added in the app. No voiceover: only macOS `say` is installed, no premium voice. No music: no licensed bed in the project |
| Critique | design-lead, 5 rounds, three blind critics on round 3: pass. DOM probe: 0 words outside the content box (x 72 to 940, y 260 to 1480) at rest, 0 under 36 px; slop-scan 0 |

**Open for iteration 2 (from the critique and the blind critics):**
1. Each payoff gets about 2.5 s of readable time; a viewer needs a second loop. Lengthen the holds or cut one beat's setup.
2. The closed laptop (03) and the battery meter (04) need to read without their labels.
3. "6 features" against 01 to 05 plus BONUS makes viewers count; say "5 features + 1 bonus" or number the bonus 06.
4. Beat 1 shows no Claude action (slide 03's prompt is not in the storyboard); add one ask.
5. The close's Save icon sits at the left; Instagram's save button is on the right rail. Point to it.
6. "renews the token" worries a junior reader; consider "fixes the token".
7. Nothing says where each feature lives (chat, desktop app, terminal) or which plan; a small surface tag per beat.
8. A loop: end on a frame that cuts cleanly back into the bubble.

Facts: two rows added (R7-01 the CSV sample rows, R7-02 the compressed lines). No emoji, no stat, no
company or internal tool name.

## Reel, iteration 2 — 2026-11-29

**Altaf on v1:** too fast, things fly past. He wanted a voiceover from start to end, captions that
follow it word for word, music, everything in sync, and a longer Reel that does not feel rushed. Then
two more notes: one continuous progress line, not the pills at the top, and an outro that feels like
Instagram, not the "open Claude" end card. He approved the four caption fixes (Reel, every morning at
9, what matters, five hashtags).

**Built:**
- Words (content-lead): [reel/vo-script.md](./reel/vo-script.md), 18 beats.
- Voice and timings: `vo/lines.json` → `vo/build-vo.py` → `vo/timeline.json`.
- Soundtrack: `audio/mix.py` → `audio/mix.wav`, credited in [reel/audio-credits.md](./reel/audio-credits.md).
- Motion (design-lead): `index.html` driven by the timeline, plus `components/progress-line.*` and
  `components/word-captions.js`. `bash reel/render.sh` rebuilds it all.

| | |
|---|---|
| Export | `reel/exports/reel-v2.mp4`: H.264 High, 1080x1920, 30 fps, AAC 192k, 95.87 s, -14.2 LUFS, -0.9 dBTP, 9.6 MB |
| Cover | `reel/exports/cover-v2.png`, subline "5 features + 1 bonus to learn before 2026 ends", 3:4-crop safe |
| Voice | Kokoro-82M `am_michael`, speed 0.9, 155 wpm, local and free. Samples of the hook in `reel/voice-samples/` (`am_michael`, `af_heart`) |
| Captions | 2-4 words, the spoken word on the white marker, a reserved band at y 1316-1404 |
| Music | an original bed from the factory's synth (no third-party rights), 20 dB under the voice; Pixabay SFX on cuts |
| Progress | a vertical line in the left gutter (x 40, y 300-1460), white on `#6527D6`, linear over the whole Reel, a dot on its head |
| Outro | Save (bookmark, arrow to the right-hand buttons) → Send ("a dev who still uses Claude like a chat box") → Follow on the logo card → the opening bubble, so it loops |
| Renderer | HyperFrames, extended: v1's visuals and its seekable clock were already there; Remotion would have been a rebuild for no sync gain |
| Critique | design-lead, 4 rounds, blind critics on round 2, a first-time viewer on round 3: pass. Voice starts within -0.04 to +0.13 s of its beat on 15 of 18 beats; the other 3 open on their SFX by design. Every key hit checked on its word |

Changed against the script: in 3b the laptop never opens ("review waiting" shows on the cloud card),
because an open laptop under the caption "laptop closed" read as a contradiction.

**Open for iteration 3 (critics' notes on the words, content-lead's call):**
1. 95 s felt long from scheduled tasks on; cut 5b or 2a's second sentence first.
2. Nothing says where each feature lives (chat, desktop app, terminal) or which plan it needs.
3. "Subagents" appears in the plugin kit and again as the bonus; "Hooks" and "MCP servers" are jargon.
4. The send line can read as a jab at the friend; consider "Send it to a dev who'd use this."
5. "tool;" reads oddly as a caption; a full stop reads better.
6. The caption numbers the bonus as 6 while the Reel says five plus one bonus.
7. The highlight sometimes lands on filler words ("it", "a"); kept, because muted viewers use it to keep their place.

## Reel, iteration 3 — 2026-11-29 to 2026-11-30: approved

**Altaf's verdict on v3b (2026-11-30):** "Ready to post". He posts it himself.

**How it got there:**
1. **Locked before the build:** voice `am_michael`, captions placed as in his reference, a horizontal progress line, strict 9:16 bands, the TeachMeBro logo at the top, no credit line, and the Follow-button close.
2. **Storyboard first:** a 3b pilot, then `reel/storyboard-v3.html` with Approve / Reject / Notes per beat.
3. **His storyboard notes, in order:**
   - Remove the progress line ("we are making things complex").
   - Details from the carousel were dropped. `reel/coverage-v3.md` audited all 112 details: 32 were fully in the Reel, and 108 are in after the rebuild. The rebuild has 29 beats at 178.3 s.
   - Move 1s's start steps into 1a.
4. **On the first render (v3):** no loop-back bubble at the end, and the top logo hides while the follow card is on screen.
5. **His calls:** 3b stays "every morning at 9", with no Slack-mention claim because it is not a documented trigger. 178 s as one Reel is approved.

| | |
|---|---|
| Export | `reel/exports/reel-v3b.mp4`: H.264 High, 1080x1920, 30 fps, AAC 192k, 178.27 s, -14.2 LUFS, -0.8 dBFS peak |
| Cover | `reel/exports/cover-v3b.png`, with 2026 EDITION and the six feature rows inside the 3:4 crop |
| Checks | `probe.mjs --beats` PASS (29 beats, 28 exits, the bands, the 36 px floor); cover PASS; `renders/render-log.tsv` rows for v3 and v3b |
| Posting pack | `ready/instagram/` (the Reel, its cover, `caption.md`), with the steps in `ready/POSTING.md` |

**Rules promoted:**
- Playbook §12 now holds the frame bands, the caption box, the optional progress line, one text layer per b-beat, the real capture, the punch-in, the exits, review before render, the coverage-first rule, and the close that ends on the follow card with the top logo hidden.
- `instagram-reels/CLAUDE.md` rules 17 and 18.

**Lesson:** when a Reel is made from a carousel, audit the carousel's coverage before writing the script. Storyboard v3 looked finished, but it was missing half the content, and only a slide-by-slide count showed it.

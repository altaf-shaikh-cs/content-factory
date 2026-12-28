# LinkedIn Channel

The LinkedIn pipeline of the [content-stratergy](../README.md) multi-channel factory. Consumes ideas from the shared `../raw-ideas/` library and produces publish-ready LinkedIn posts + images.

---

## Folder layout

```
linkedin-posts/
├── README.md                        ← you are here
├── CLAUDE.md                        ← AI agent contract (LinkedIn-specific)
├── TODO.md                          ← queue + done ledger for this channel
├── performance/                     ← analytics feedback loop
│   ├── tracker.md                   ← rolling post performance ledger + pattern summary
│   ├── HOWTO.md                     ← how to export LinkedIn analytics CSV
│   └── csv-imports/                 ← drop LinkedIn CSV/XLSX exports here
└── posts/
    └── <slug>-<YYYYMMDD>/
        ├── 01-post-plan.md          ← Strategist output
        ├── 02a-draft-story-first.md ← Copywriter A
        ├── 02b-draft-claim-first.md ← Copywriter B
        ├── 02c-draft-<angle>.md     ← Copywriter C (adaptive angle, always present)
        ├── 03-editor-verdict.json   ← Editor round 1
        ├── 02-revised-draft.md      ← (only if revision round triggered)
        ├── 03-editor-verdict-final.json ← (only if revision round)
        ├── content.json             ← what the pictures say
        ├── exports/build-N/         ← the picture: phone-size.png to look at, <title>.png or .pdf to upload
        └── final-post.md            ← 👈 PUBLISH THIS
```

Source ideas live ONE FOLDER UP at `../raw-ideas/`. They are shared with the X, Blog, and Presentation channels.

---

## Pipeline

```
../raw-ideas/<NNN>-<slug>.md
        ↓
[Performance Agent — only if new CSV/XLSX in csv-imports/ or unscored performance.md]
        ↓
Strategist (reads tracker.md for performance context → 01-post-plan.md)
        ↓
3 Copywriters in parallel (A: story-first · B: bold claim-first · C: adaptive angle)
        ↓
Editor (scores all 3, picks winner, may request 1 revision — max 2 rounds)
        ↓
Image Designer — the shared builder (builder/README.md):
  2 to 3 first slides of different shapes, checked at phone size, then the image or the carousel PDF
        ↓
posts/<slug>-<YYYYMMDD>/final-post.md   ← publish-ready
```

The upload file appears only when the builder's check passes. A cloud run has no fonts, so its posts arrive marked
"Image: NOT BUILT", with the command to build them on the Mac.

---

## Consumption model

`../raw-ideas/` is **immutable** — files never move. This LinkedIn channel tracks consumption via the **Done** section in [`TODO.md`](./TODO.md). The same idea can later be consumed by the X channel, the blog channel, etc. — those channels track independently in their own `TODO.md`.

A LinkedIn queue at runtime =
```
ls ../raw-ideas/  MINUS  filenames in TODO.md "Done" + "In Progress" sections
```

---

## Daily workflow

**Loop runs (see [`../linkedin.agent.md`](../linkedin.agent.md)):**
1. Computes queue
2. Picks oldest unconsumed idea
3. Triggers `/linkedin-growth-agent`
4. Updates `TODO.md` Done section

**You publish:**
1. Open `posts/<slug>-<date>/final-post.md`
2. Copy the "Final Post" section → paste into LinkedIn
3. Get the picture named under `## Images`. If it says NOT BUILT, run the command written there first
4. Attach it, ship.

---

## Re-running an idea on LinkedIn

Remove the idea's line from `TODO.md` Done section. Next loop tick will re-queue it.

## Restricting an idea to specific channels

In the raw idea file (`../raw-ideas/NNN-slug.md`), add frontmatter:
```yaml
---
channels: [linkedin]
---
```
Only listed channels will consume the idea. If frontmatter is absent, all channels can consume.

---

## The skill

Full pipeline contract: `.claude/skills/linkedin-growth-agent/SKILL.md`.

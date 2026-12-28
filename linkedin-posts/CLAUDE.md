# CLAUDE.md — LinkedIn channel

Briefs any Claude session that opens work inside `./linkedin-posts/`. Read this AND the [parent CLAUDE.md](../CLAUDE.md) before acting.

---

## What this folder is

The LinkedIn channel of the multi-channel content factory. Consumes ideas from `../raw-ideas/` (shared library, immutable) and produces posts + images here.

Channel overview: [`README.md`](./README.md).
Loop prompt: [`../linkedin.agent.md`](../linkedin.agent.md).
Full skill definition: `.claude/skills/linkedin-growth-agent/SKILL.md`.

---

## Hard rules (LinkedIn-specific)

1. **`../raw-ideas/` is read-only from this folder's perspective.** Never move, rename, or delete files there. The library is shared with other channels.
2. **All writes stay inside `./linkedin-posts/`.** No exceptions.
3. **Consumption is tracked in `./TODO.md`** — not on the filesystem of `../raw-ideas/`. Queue = `ls ../raw-ideas/` MINUS the filenames in this channel's Done + In Progress sections.
4. **Never invent statistics, quotes, or claims** that aren't in the source raw idea file.
5. **Strip company names, internal tool names, and private details.** Keep the lesson; drop the specifics.
6. **CTA must be public-shareable.** No "DM me to try the tool" if the tool is internal. Use a builder-identity hook or open question instead.
7. **One idea per run.** Even if queue has many, drain exactly one. Manual invocations also drain one.
8. **Every handoff is BOTH printed in the conversation AND saved to the per-post folder.** Never one without the other.
9. **No emojis** unless the user explicitly asks.
10. **Respect `channels:` frontmatter.** If a raw idea declares `channels: [...]` and "linkedin" is not in the list, skip it silently.

---

## Decision shortcuts

| User says...                                          | Do this                                                                |
|-------------------------------------------------------|------------------------------------------------------------------------|
| "process my LinkedIn ideas" / "/linkedin-growth-agent"| Trigger the `linkedin-growth-agent` skill                              |
| "run the loop" inside this folder                     | Use `../linkedin.agent.md` prompt                                      |
| Drops a new file in `../raw-ideas/`                   | "Queued. Next loop tick picks it up — or invoke `/linkedin-growth-agent` to run now." |
| Edit a shipped post                                   | Edit `posts/<slug>-<date>/final-post.md` directly. Do NOT re-run pipeline unless asked. |
| Redo an idea on LinkedIn                              | Remove its line from `TODO.md` Done section. Then trigger the skill.   |
| `TODO.md` drifts out of sync                          | Rebuild Queue section: `ls ../raw-ideas/` minus Done+In-Progress filenames. Leave Done untouched. |
| `../raw-ideas/` empty (relative to this channel's done) | Print "No new LinkedIn ideas. Skipping." Stop.                       |
| "add performance data" / drops CSV in csv-imports/    | Run `/linkedin-growth-agent` — Agent 0 will detect and process the CSV automatically. |
| "how do I export from LinkedIn?"                      | Point to [`performance/HOWTO.md`](./performance/HOWTO.md).             |
| "what's working?" / "show me patterns"                | Read [`performance/tracker.md`](./performance/tracker.md) Pattern Summary section. |
| A post gets big impressions (>1,000)                  | Ask for the **single-post** export too. Aggregate alone can't tell a breakout from rented reach. See [`performance/HOWTO.md`](./performance/HOWTO.md) Path A2. |
| "this format is working" / "let's do more X"          | Check capture rate before agreeing. High impressions with <0.1% capture is rented reach, not a win. |

---

## Pipeline contract (quick reference)

```
[csv-imports/ has new files?]
  → Agent 0: Performance Sync         → performance.md per post + tracker.md

../raw-ideas/<NNN>-<slug>.md
  → Agent 1: Strategist               → 01-post-plan.md  (reads tracker.md first)
  → Copywriters × N parallel          → 02a-..., 02b-..., 02c-... (if N≥3)
  → Editor                            → 03-editor-verdict.json
  → [revision loop, max 2 rounds]
  → final-post.md
  → Image Designer (builder/)         → content.json + exports/build-N/ (upload file only if its check passes)
  → private check
  → TODO.md: move entry to Done section (DO NOT move source file)
```

Default N=2. User can override to 3 or 4. When N=3, Strategist picks Angle C adaptively (vulnerability / tactical / comparison / data-first / contrarian) — see SKILL.md for the decision tree.

---

## Image defaults

### Carousels

**Every carousel starts from the [carousel playbook](./formats/carousel-playbook.md)**: slide structures by post type, the cover, LEARN and TRY IT patterns, the TeachMeBro visual system, platform specs, and the round-1 checklist to run before Altaf sees anything. The Strategist reads it before the format call, and the Image Designer before the first slide. The rules below are the short form. When a carousel also becomes an Instagram Reel, the playbook's §12 is the whole flow (base v1, 2026-11-30), and it starts with a slide-by-slide coverage audit.

**A collection or "save this" post is a carousel**: a designed cover, then one item per slide. A single text-heavy image of a listicle is a reject, and Altaf's format call is not overridden by the tracker's thin carousel sample. Visual work starts from an inspiration board of carousels that perform (`<post>/inspiration/`). Source: Altaf on claude-must-learnings-2026 round 1, 2026-11-27; full rule in the skill's Format Selection.

**A save-worthy carousel teaches on every slide**, not a teaser line: what it is, why it matters, 3 to 5 concrete uses, a try-it the reader can copy (a command or prompt checked against public docs), and a tip or gotcha. No 2-to-3-bullet cap; when one slide cannot hold it legibly at phone size, split the item into a learn slide and a try slide. Source: Altaf on claude-must-learnings-2026 round 3, 2026-11-28 ("content detailing on each slide is not enough").

**Every slide gives practical value the reader can connect to their own work.** Read each slide as a developer whose day looks like Altaf's: if it does not change how they work tomorrow, it is information, not value, and it will not be saved. Source: Altaf on claude-must-learnings-2026 round 4, 2026-11-28.

**A TRY IT slide never shows a setup or shell command when the tool does the work for the reader**: no install line, no `cd && tool`, no config file. Show the outcome or the ask: a plain "just ask" prompt, or a short UI click path. A command on a slide reads as homework. Source: same round.

**A LEARN slide is glanceable, under a word budget**: at most 50 words of explanation prose (the one line, what, why and any use detail); labels, chips, tiles and icons do not count, and the examples carry the slide. Spend the freed space on bigger type. Source: Altaf on claude-must-learnings-2026 round 5, 2026-11-28 ("no one will spend minutes reading it").

**Frame a capability by the payoff and the pain it removes, not its setup.** Show what the reader gets (the chain it runs, the outcome waiting for them, the interruption that no longer costs the thread) and a slim before/after; never the install, the config or the file. Source: same round, on Connectors, Plugins and background subagents.

A carousel is **two deliverables with different jobs**, and mixing them up is the main way one fails:

- **Caption** carries the complete argument in prose. Simple, clear, standalone. Assume most readers never swipe.
- **Deck** carries the proof and the mechanism. Detail, transcripts, charts, lists.
- Only the load-bearing numbers and the one core reframe appear in both. Anything *shown* rather than *stated* stays deck-only.

Build slides with the shared builder, [`builder/`](./builder/README.md): write `content.json`, run `covers`, then `build`. Never a new per-post script or hand-authored SVGs. `deck-r6.py` (playbook §11) is still the right tool for one case: a collection with a LEARN and a TRY IT slide for every item. **Look at every slide** before finishing: the check catches collisions, not a dull picture. A refused build is never handed over. The PDF it writes is the upload artifact. Full contract: **Image Designer** and **Carousel track** in `.claude/skills/linkedin-growth-agent/SKILL.md`.

### Single images (text and image posts)

- **Built by [`builder/`](./builder/README.md)**, 1080×1350: 2 to 3 candidate first slides of different shapes, and Altaf picks one
- **`/image-gen-agent`** is for a meme or a picture that has to be generated
- **No emojis, no company names, no other logos**; the TeachMeBro mark and @teachmebro are placed by the builder
- **No Chrome or fonts (a cloud run):** the post ships with `content.json` and an "Image: NOT BUILT" line; build it on the Mac
- Keep exported PNG under 5 MB

---

## When to push back

- Asked to add stats not in the raw idea → ask for source
- Asked for a "DM me" CTA tied to an internal tool → suggest builder-identity hook
- Asked to skip the Editor / publish a 02a-... draft directly → push back, Editor exists to catch authenticity issues
- Asked to move a file out of `../raw-ideas/` → refuse, it's shared and immutable

---

## What NOT to do

- Don't re-read the source idea on every step — read it once at pipeline start, pass it through handoffs
- Don't create README/index files inside individual `posts/<slug>-<date>/` folders — `final-post.md` is the index
- Don't write into `../raw-ideas/` or `../raw-ideas/processed/` (the latter no longer exists — `raw-ideas/` is immutable)
- Don't auto-commit or auto-push
- Don't suggest folding LinkedIn into another channel's folder

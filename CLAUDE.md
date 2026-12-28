# CLAUDE.md — content-stratergy (top level)

Briefs any Claude session that opens this project. Read before doing anything here.

---

## What this project is

A multi-channel content factory. One shared pool of raw ideas at `./raw-ideas/`. Each channel (LinkedIn, X, blog, presentations) consumes ideas independently via its own daily loop and its own skill.

Full overview: [`README.md`](./README.md).

---

## Hard rules (apply project-wide)

1. **`./raw-ideas/` is immutable.** Files are never moved out, deleted, or renamed by any agent. Each channel tracks its own consumption in its own `TODO.md`. The library is append-only.
2. **One channel = one folder = one CLAUDE.md.** When working on LinkedIn output, stay inside `linkedin-posts/`. Don't write LinkedIn artifacts into `x-posts/` or vice versa.
3. **Channels don't WRITE to each other.** A channel never writes into, moves, renames, or deletes anything in another channel's folder. **Read-only cross-channel signal is allowed** as an advisory input: e.g. the X channel (which has no analytics on a free account) may READ the LinkedIn channel's `TODO.md` and a post's `performance.md` to judge topic fit and borrow what performed. Reads are advisory only; writes stay isolated to the channel's own folder.
4. **Never invent statistics, quotes, or claims** that aren't in the source raw idea file. Every statistic in generated copy names its source and its sample or setting, on screen or in the caption.
5. **Strip company names, internal tool names, and private details** from any generated content unless explicitly told otherwise.
6. **No emojis** in generated content unless the user explicitly asks.
7. **Filesystem is the source of truth.** Don't invent sidecar state files or JSON manifests. `TODO.md` per channel is enough.
8. **Every channel run writes a heartbeat.** One row in `./runs/<channel>.md`, on every run, including runs that produce nothing. See [`runs/README.md`](./runs/README.md) for the contract. A quiet exit and a dead routine are indistinguishable without it, which is how X and Instagram went dark for seven weeks. This row is the **only** thing a routine may push directly to the fork's `main`, and that commit must carry no other file.
9. **Code ships to the FORK, not personal.** The fork `altaf-shaikh-cs/content-factory` is the single integration point — cloud routines clone it, and you merge content into it. Push code/config changes with `bash scripts/deploy-code.sh` (after committing locally). The personal repo `altafshaikh/content-factory` (this local `origin`) is a downstream MIRROR, refreshed by `bash scripts/mirror-personal.sh` (also the daily cron). **Don't `git push origin main` for code** — that diverges the mirror. Push to the fork; the mirror follows. See **Deploy & routines** below.
10. **Every PR is merged in the run that opens it.** Altaf reads content only on the fork's `main` and does not review PRs. Any run, routine or manual, that opens a PR on the fork merges it before it ends: `gh pr merge <n> --repo altaf-shaikh-cs/content-factory --squash` (auto-merge is disabled on the repo, so merge it directly). If the PR conflicts with `main`, merge `main` into the branch, resolve keeping both sides' content (two contradictory versions are kept as two files, never one dropped), push the branch, then merge. No idea is ever left on a side branch. Merging is not publishing: nothing is posted to any platform without Altaf.

---

## Deploy & routines

The daily channel runs are **cloud routines** (scheduled Claude Code agents), not local cron. Each clones the **fork** `altaf-shaikh-cs/content-factory` (a fork of this repo's `origin`, `altafshaikh/content-factory`), runs the channel's growth-agent skill, opens a PR on the fork and merges it in the same run (hard rule 10).

**The fork is the single integration point. The personal repo is a downstream mirror.** Everything — generated content AND code — lands on the fork's `main` first; personal `main` is fast-forwarded from it. This is the clean topology because the cloud's `gh` is authenticated for the fork (the work account owns it) but NOT for the personal upstream, so the routine can open its own review PR on the fork but never could on personal.

**Repo visibility:** `altafshaikh/content-factory` is **PUBLIC** (assumed private earlier; it is not). The mirror fetches the fork over https with no auth.

**Three moving parts:**

- **Content (routine → fork PR):** each routine picks the next item, derives a STABLE idea slug (not a date), and — if no open PR already covers that idea and there's something new worth producing — pushes a `claude/<channel>-<slug>` branch to the fork and opens a **within-fork PR** into the fork's own `main`. If the idea already has an open PR, or nothing new is worth producing, it stops without creating a PR. The run then merges its own PR into the fork's `main` (hard rule 10); no PR is left open for review. (Idempotent: re-running the next day won't duplicate an in-flight idea.)
- **Code (you → fork):** commit locally, then `bash scripts/deploy-code.sh` pushes to the fork's `main` (via the `fork` remote / work SSH key). Routines pick it up on their next run. **Never `git push origin main`** — that puts commits on personal the fork lacks and breaks the mirror's fast-forward.
- **Mirror (fork → personal):** `bash scripts/mirror-personal.sh` fast-forwards personal `main` from the fork's `main`. Runs daily at 11:00 AM via a launchd agent, and safe to run by hand. Non-destructive (only fetches the fork + pushes `origin/main`). It holds the copy when new draft lines fail the private check (see **The private check**). Mac-awake only; if asleep, run it by hand — nothing is lost since the fork is the source of truth. See [`scripts/launchd/README.md`](./scripts/launchd/README.md).

**Deploy path for any repo change a routine depends on:**
1. Commit locally on `main`.
2. `bash scripts/deploy-code.sh` (push to the fork's `main`).
3. (optional) `bash scripts/mirror-personal.sh` to refresh the public mirror now instead of waiting for the cron.

A change is live for the routines once step 2 completes (their next run clones the fork).

**Set up / change a routine:** use the repo-scoped skill `setup-channel-routine` (`.claude/skills/setup-channel-routine/SKILL.md`) — `/setup-channel-routine <linkedin|x|instagram>`. It bakes in the canonical config (environment, fork repo, tools, no MCP connectors, the within-fork-PR prompt) and staggered schedules. Manage/disable routines at https://claude.ai/code/routines.

Verified against `RemoteTrigger {action:"list"}` on 2026-09-07 and `gh pr list --state all` on the fork on 2026-09-08. Cron is **UTC**; the IST column is derived (UTC+5:30).

| Channel | Routine name | Trigger id | Cron (UTC) | Schedule (IST) | Enabled | Last PR on the fork |
|---------|--------------|------------|------------|----------------|---------|---------------------|
| Blog | Daily Blog Post Creator | `trig_016TMLatVAcu4MHPSTUaRz8B` | `30 13 * * *` | 7:00 PM | yes | #40 — 2026-09-06 |
| LinkedIn | Daily Linkedin Post Creator | `trig_01Pk4L95Z2H48aLN9HXwq7Zw` | `30 19 * * *` | 1:00 AM (next day) | yes | #36 — 2026-08-11 |
| X | Daily X Post Creator | `trig_01TcT5YBCou7ZVapPN527Lzp` | `30 16 * * *` | 10:00 PM | **no — `enabled:false`** | #6 — 2026-06-30 (merged) |
| Instagram | Daily Instagram Reel Creator | `trig_01GrhrDA2vPYEyDkvuCUBRvi` | `30 15 * * *` | 9:00 PM | **no — `enabled:false`** | #3 — 2026-06-28 (merged) |
| _(health)_ | Factory Health | — | — | claimed Mon 9:00 AM | **unverified** | n/a — reports only |

**X and Instagram are off by decision, not broken.** Both routines exist, both were last updated within the same six minutes on 2026-06-29, and the last run of each **SUCCEEDED**. They were switched off deliberately; they did not fail. Do not run `setup-channel-routine` to "fix" them — it cannot delete a routine, so it would create a duplicate alongside the existing one. The fix, when you decide to bring them back, is `RemoteTrigger {action:"update"}` with `enabled: true` on the two ids above. **List before you create, always.**

**The Factory Health row is unverified.** No routine by that name appeared in the 2026-09-07 routine list, which did include all four channel routines plus one unrelated personal routine. It may never have been created despite the "Set up 2026-08-15" note this table used to carry. Re-list before relying on a weekly health check firing on its own.

### Two corrections applied here on 2026-09-08

This table was wrong from 2026-08-15 to 2026-09-07 in two ways, and both errors had been copied into `runs/x.md`, `runs/instagram.md`, `runs/blog.md`, `README.md` and `.claude/skills/factory-health/SKILL.md`.

1. **"Zero PRs ever" was false.** X opened #1 `claude/x-superreps-learnings`, #4 `claude/x-claude-new-feature-loop` and #6 `claude/x-ai-drinks-water`; Instagram opened #3 `claude/instagram-hello-world-ai-agents`. All four were opened 2026-06-28..06-30 and **all four were merged**. The original check used `gh pr list --state open`, which cannot see a merged PR. The true statement is **"no PR since 2026-06-30"**. This is not a wording nit: "never created a PR" points at a broken or missing routine, while "worked, then stopped" points at a routine that was turned off — which is what actually happened, and it cost three weeks of looking in the wrong place. **Always check `--state all`.**
2. **Blog was listed as having no routine.** It has one and it is live: `Daily Blog Post Creator`, cron `30 13 * * *` = 7:00 PM IST, PRs landing at 13:39-13:46 UTC on most days from 2026-07-03 to #40 on 2026-09-06, and a row in `runs/blog.md` nearly every day since 08-21. `/factory-health`'s "Blog exemption" rested on that false premise and has been removed — blog can go `DARK` like any other channel.

The schedules for LinkedIn and X were also wrong (LinkedIn was listed at 8:30 PM IST but fires at 1:00 AM IST; X was listed at 10:00 AM IST but is scheduled for 10:00 PM IST). Both now come from the routine's own cron rather than from memory.

**Still: do not trust this table alone.** It is a cache of a system that lives at https://claude.ai/code/routines and can be changed there without anything here noticing. The `runs/` heartbeat and `/factory-health` exist so a stale row is caught in days, not in seven weeks.

---

## Health & gates

Two mechanisms exist because the factory's real constraint is throughput at the human gate, not generation capacity. Both were added 2026-08-15.

### The heartbeat (`runs/`)

Append-only run log, one file per channel, one row per run, written **even when the run produces nothing**. Contract and outcome vocabulary: [`runs/README.md`](./runs/README.md). Read by `/factory-health`; nothing reads it to make a production decision. It is a log, not state, so the per-channel `TODO.md` remains the source of truth for what has been consumed.

`/factory-health` (weekly routine, also invocable by hand) turns those logs into a verdict: which channels are **dark** (no row in >2 days, meaning the routine is broken or missing), **starved** (alive but out of ideas), or **gated**, plus PRs stuck in review for >3 days and the LinkedIn unshipped count. It is strictly read-only.

### The LinkedIn ship gate

`linkedin-growth-agent` Step 0.5 **hard-stops** when 3 or more finished LinkedIn posts have never been published. It generates nothing, creates no branch, opens no PR, and instead names the single post to publish today. The threshold is 3; the override is `--force`, or any Mode B run where a human passed idea content directly.

This is deliberate and it is not a bug when it fires. The account's own tracker settled the question: cadence beats creative on this account, the impression floor is ~5/day when nothing ships, and 9 finished posts sat unpublished while the pipeline kept producing. A soft warning was already in place and did not hold. When the gate blocks, the fix is to publish, never to bypass.

---

## Routing — what to trigger for what

| User says...                                  | Trigger                                                                 |
|-----------------------------------------------|-------------------------------------------------------------------------|
| "LinkedIn post" / "/linkedin-growth-agent"    | Skill `linkedin-growth-agent` (writes into `linkedin-posts/`)           |
| "X post" / "tweet" / "thread"                 | Skill `x-growth-agent` (writes into `x-posts/`)                         |
| "reel" / "Instagram" / "suggest reels" / "/instagram-reels-agent" | Skill `instagram-reels-agent` (writes into `instagram-reels/`) |
| "blog post" / "write a blog"                  | Skill `idea-to-blog` (writes into `blog-post/`)                         |
| "presentation" / "slides" / "deck"            | Skill `idea-to-presentation` then `anthropic-skills:pptx`              |
| "add an idea" / "new idea: ..."               | Write to `./raw-ideas/<NNN>-<slug>.md` with the next available prefix   |
| "sync my notes" / "sync the inbox" / "/sync-inspiration" | Skill `sync-inspiration` (processes all files in `inspiration-inbox/` into `raw-ideas/`) |
| "process my ideas" (ambiguous)                | Ask which channel, OR run all active channel loops in sequence          |
| "/loop"                                       | Use the loop prompt file matching the channel (e.g. `linkedin.agent.md`)|
| "generate image" / "redo the image" / "/image-gen-agent" | Skill `image-gen-agent` (reads `./agents/image-gen/inspiration/`) |
| "make a video" / "explainer video" / "animate this post" / "/video-gen-agent" | Skill `video-gen-agent` (deterministic; data, numbers, mechanisms) |
| "sync the mirror" / "update personal repo" / "/mirror-personal" | Skill `mirror-personal` (runs `scripts/mirror-personal.sh`) |
| "is the factory healthy" / "which channels are dark" / "why is X not posting" / "/factory-health" | Skill `factory-health` (read-only; reads `runs/`, open PRs, unshipped register) |

---

## Shared agents

Agents that serve all channels live in `./agents/`. They are not channels — they produce no posts — they are shared services called by channel pipelines.

| Agent | Folder | Skill | What it does |
|-------|--------|-------|--------------|
| image-gen | `agents/image-gen/` | `.claude/skills/image-gen-agent/SKILL.md` | Generates on-brand SVGs for any channel. Reads inspiration library, picks style, produces SVG. |
| video-gen | `agents/video-gen/` | `.claude/skills/video-gen-agent/SKILL.md` | Deterministic explainer videos. Animated text and charts rendered through headless Chromium. Text is exact, no model call, free. |

**To edit an agent's behavior:** open its folder, read `AGENT.md` — it points to the project-local skill file.
**To add inspiration styles:** drop a file (SVG/PNG/JPG/PDF/screenshot) into `agents/image-gen/inspiration/<style-slug>/` and add a row to `MANIFEST.md`.

**Video is deterministic on purpose.** `video-gen` renders through a headless browser, so the text
on screen is real text: exact, byte-reproducible, free, and offline. A generative video model was
evaluated and dropped — it cannot spell a statistic, and an explainer whose payload is text has no
use for footage that garbles it. Scenes can take a still image as a backdrop (`bg` per scene, or a
stage-wide `backdrop`) with an automatic legibility scrim, so dropped-in artwork composites behind
exact animated text. Never let an image model render a statistic.

---

## The owner's voice pack (optional)

A machine may keep private notes on how the owner writes, thinks and decides. The four writing skills (blog, LinkedIn, X, Instagram) ask for them with `bash scripts/voice-pack.sh` before they plan. Where the notes live is in `.voice-pack.local`, which git ignores; the script's header has the format.

- **Nothing printed** (no config file, as in every cloud run): work from the skill's own rules, exactly as without this section.
- **A pack printed:** it shapes wording and choices. The skill's own rules, the hard rules above and the ship gate win over it.
- **It is private and this repo is public.** Never quote it, name it or save any of it: not in a plan, a draft, an editor note, a run row or a commit message. It is not a source of facts for a post, and hard rule 5 still applies to the draft.

---

## The private check

`bash scripts/private-check.sh <post folder>` runs after the deliverable is written and before `TODO.md` marks it Done, in all four writing skills. It enforces hard rule 5 with the checker this machine names in `.private-check.local`, which git ignores; the script's header has the format.

- **STOP (exit 1):** the draft is not final. Rewrite each line it names, wherever it is in the folder, and run it again until it is clean. Describe the thing generically; never write the matched text in a plan, an editor note, a run row or a commit message.
- **COULD NOT CHECK (exit 2):** not a pass. Leave the idea in In Progress and say so in the run's closing output.
- **NOT RUN** (no config file, as in every cloud run): go on, and repeat that line in the closing output and the PR body, so nobody reads the draft as checked.
- **Cloud drafts are checked later on the Mac:** `scripts/mirror-personal.sh` checks the lines the fork added to the four channel folders before it copies them, and holds the copy on anything but a pass. The fork is public too, so this catches a draft before posting and before the mirror, not before the fork.

---

## Quick idea capture

For low-friction capture, drop rough notes into any file in `./inspiration-inbox/` (separate multiple ideas within a file with a `---` line). `inbox.md` is the default scratch file; you can also drop in any `.md` file (e.g. a screenshot-to-text paste, a dedicated topic file). Run `/sync-inspiration` to process every file in the folder: it fetches any URLs, synthesizes context, promotes each idea into `./raw-ideas/<NNN>-<slug>.md`, clears `inbox.md`, and deletes other processed files. `inspiration-inbox/` is a mutable scratch folder — only the promoted files in `raw-ideas/` are immutable.

---

## Idea-file conventions

- **Naming:** `NNN-<kebab-slug>.md` where `NNN` is a 3-digit ordering prefix. `001-` runs before `002-`. Lexical sort wins.
- **Contents:** anything — rough notes, transcripts, bullet dumps, voice-memo paste. The channel skill's Strategist agent figures out structure.
- **Optional frontmatter:** if the user wants to restrict an idea to specific channels, add:
  ```
  ---
  channels: [linkedin, blog]   # only these channels will consume it; others skip
  ---
  ```
  If absent, all channels can consume it.

---

## Adding a new channel (procedure)

1. Create `<channel>-posts/` (or similar) with:
   - `CLAUDE.md` — channel-specific behavior contract
   - `README.md` — human onboarding
   - `TODO.md` — Queue + In Progress + Done sections
   - `posts/` — empty, will fill with per-idea folders
2. Create or install a skill at `.claude/skills/<channel>-growth-agent/SKILL.md`.
3. Create `<channel>.agent.md` at the top level — the `/loop` prompt for that channel. Reference [`linkedin.agent.md`](./linkedin.agent.md) as the template.
4. Update the **Channels — current status** table in this project's `README.md`.

---

## Don't do

- Don't move or delete anything in `./raw-ideas/`
- Don't write outside the relevant channel folder when working on a single channel (sole exception: the one heartbeat row in `runs/<channel>.md`)
- Don't bypass the LinkedIn ship gate to "just get a post out" — publishing the backlog is the faster path to the same goal
- Don't skip the heartbeat row because a run did nothing. That run is exactly the one worth logging
- Don't auto-commit or auto-push unless explicitly asked
- Don't suggest folding multiple channels into one folder — the multi-channel structure is intentional
- Don't create new top-level folders without being asked

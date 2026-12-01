# Carousel copy — round 6

Altaf on round 5 (2026-11-28), condensed:
- **04 Artifacts LEARN has far too much text.** No one spends minutes on a slide. Say the most in the
  fewest words. The examples are good because they can be glanced at; the explanation is too long.
- **05 Artifacts TRY IT:** a dashboard prompt plus the dashboard artifact it makes, a worked example.

Applied to every LEARN slide (his comment was on Artifacts; the rule is general).

## The LEARN word budget

**Prose = the one line + what it is + why you care + the detail after each use's bold label.**
Excluded: the feature name, tags, use labels (the bold leads), chips and tile labels. Those are the
examples, and the examples carry the slide.

**Budget: 50 words of prose per LEARN slide.** Every use stays; only its explanation is cut. The freed
space goes to bigger text.

| Slide | Round 5 prose | Round 6 prose |
|---|---|---|
| 02 Claude Code | 90 | 50 |
| 04 Artifacts | 100 | 23 (uses become 7 labelled tiles) |
| 06 Scheduled tasks | 63 | 31 |
| 08 Connectors | 88 | 31 (uses become 7 payoff chips) |
| 10 Plugins | 70 | 29 (uses become 5 payoff chips) |
| 12 Bonus | 66 | 30 (uses become 7 interruption chips) |

Unchanged from round 5: the B poster system, the cover, the order; the purple moves to the logo's (see teachmebro-theme.md). 14 slides now: a close is added. Every TRY IT except 05, 07, 09, 11 and 13
is unchanged. Every line still maps to a row in [04-fact-check.md](./04-fact-check.md); new rows
are R6-xx. Copy rules kept: no emoji, no em dash, no company, internal tool or personal name.

---

## 02 · Claude Code · LEARN

**One line:** It replaced my editor. [I moved my day into it.]
**What:** An agent in your repo: it reads, edits, runs and checks.
**Why:** Editor, terminal and browser in one window.
**Uses**
1. **Learn a new repo.** Ask how a request flows.
2. **Fix a failing test.** It runs, edits, reruns.
3. **Plan first.** Shift+Tab: a plan, no edits.
4. **Ship it.** Ask it to commit, then "create a pr".

Cut: what lost "inside your repo ... checks the page" (19 to 10 words); why lost "You ask, and the work
happens there"; every use detail cut to its verb (46 to 22 words).

---

## 04 · Artifacts · LEARN

**One line:** Ask for [a thing], not an answer.
**What:** Claude builds it in a window beside the chat.
**Why:** Something you can use, keep and share.
**What you can make** *(glanceable tiles: an icon plus the label, no sentence)*

| Tile | Icon idea |
|---|---|
| Diagram | boxes and arrows |
| Dashboard | bar chart |
| Regex tester | `.*` |
| JSON diff | two braces, plus and minus |
| Cron previewer | clock |
| Page mock | browser frame |
| App that calls Claude | spark in a window |

Cut: "It opens beside the chat" moved into what; what lost the list of types (the tiles show them); why
lost "You get"; all five use sentences become tile labels ("Make it an app" becomes "App that calls
Claude"; "keeps data between sessions" and "uses your connectors" leave the slide).

---

## 05 · Artifacts · TRY IT *(new worked example)*

**Just ask Claude** *(chat message)*
```
Here's a CSV of 90 days of CI builds: date, branch,
minutes, status. Make it a dashboard: build time
trend, pass rate, slowest branches, filter by branch.
```

**What you get** *(a redrawn artifact window beside the chat, sample data only)*
- Window title: "CI builds, last 90 days". A small "Artifact" tag and a Share button.
- A filter: `Branch: all` as a dropdown, and a date range chip `Last 90 days`.
- Three KPI tiles: `Builds 1,284` · `Pass rate 92%` · `Median 7.4 min`.
- A line chart: build minutes by week, a gentle rise then a drop.
- A bar chart: slowest branches, `feature/search`, `release/2.4`, `main`, `fix/cache`.
- Every number is sample data drawn for the mockup, labelled as such in small type ("sample data").
  No real repo, org, product or person.

**Gotcha:** unchanged. "Artifacts start private. Share one that calls Claude and the usage counts against
each viewer's own plan, not yours."

The cron previewer device leaves this slide; the cron previewer stays as a tile on 04.

---

## 06 · Scheduled tasks · LEARN

Altaf (round 6, second note): "formerly routines, now research preview" does not make sense; remove it.

**Title chip:** a small `Preview` chip beside the name, at most. No prose about the old name.
**One line:** A prompt plus a trigger. It [runs in the cloud.]
**Why:** Recurring work runs with the laptop closed.
**Chips:** Schedule · API · GitHub
**Uses**
1. **Review PRs on a clock.** Every day at 9.
2. **Triage new issues.** On each new issue.
3. **Draft release notes.** On each release.
4. **Run it from your pipeline.** One HTTP POST.

Cut: the whole "what" line ("Formerly routines, now a research preview (Pro and up). Save it once and it
runs without you."); the preview status survives as the chip. Why lost "keeps going"; use details cut
to the trigger.

---

## 07 · Scheduled tasks · TRY IT

**Just ask Claude Code** *(kept from round 5; Altaf likes it)*
```
/schedule daily PR review at 9am
```
**Or click:** claude.ai/code/routines > New task. *(kept)*

**The gotcha card is gone.** In its place, **one morning, drawn as a timeline** (the value: the time
it gives back and what is waiting):

| Time | Laptop | What happens |
|---|---|---|
| 08:00 | closed | You are not at your desk. |
| 09:00 | closed | The PR review runs in the cloud. |
| 09:30 | open | Standup: the review is already waiting. |

A small "every day" repeat mark on the strip. No minutes-saved number, no count, no stat. The times are
an example morning that matches the `9am` in the ask.

---

## 08 · Connectors · LEARN *(superpower framing; Altaf, round 6)*

Altaf: the round-4/5 slides gave no value. Show connectors as superpowers: every tool you add tells
Claude more of your world, so you stop re-explaining context and the results get better.

**One line:** Every connector is another Infinity Stone. [Claude knows your whole stack.]
**What:** Connectors are MCP servers: Claude reads and acts in your tools.
**Why:** No re-explaining context. It keeps your tools in step.

**The visual: a power-up meter.** Connector chips stack one by one; a generic power bar rises beside
them and ends at "full stack". Original art only: slots, a meter, a level-up. No gauntlet, stones,
characters, logos or look-alikes. Tool names are plain wordmarks in the body face, neutral icons only.

| Chip | Payoff (2 to 4 words) |
|---|---|
| GitHub | PRs and commits |
| Jira | creates, updates, moves tickets |
| Sentry | reads the error |
| Slack | reads the thread |
| Google Drive | pulls the spec |
| Gmail | finds the email |
| Descript | edits the video |

The round-5 uses (ticket, spec, custom URL, `.mcp.json`, artifact) leave the slide; the chips carry it.
Canva is out (its actions were not checked).

---

## 09 · Connectors · TRY IT

**Just ask Claude Code**
```
Fix the login-timeout ticket.
```

**What Claude runs** *(a chain of four steps, each tagged with the tool it uses)*
1. Reads the ticket · Jira
2. Changes the code · Claude Code
3. Opens the PR · GitHub
4. Moves the ticket to In Review · Jira

**Before / after** *(one slim line)*: Before: paste the ticket, open the PR, update Jira by hand.
After: one ask.

**Footnote** *(small)*: Connect them once under Customize > Connectors. Set write tools to Needs approval.

The round-5 click paths and the gotcha card leave the slide.

---

## 10 · Plugins · LEARN *(kit framing; Altaf, round 6)*

**One line:** A connector gives Claude a tool. [A plugin gives it a skill set.]
**Why:** Packed by someone who already solved it. One install, and your team runs the same setup.

**The visual: a loadout.** Same family as 08's power-up, a distinct variation: one kit that snaps five
abilities onto Claude at once (slots locking in together), where 08 stacks one by one.

| Ability | What you get (2 to 4 words) |
|---|---|
| Commands | one word, whole workflow |
| Skills | know-how on demand |
| Subagents | specialists on call |
| Hooks | runs every time |
| MCP servers | tools come wired |

The round-5 uses leave the slide; the abilities carry it.

---

## 11 · Plugins · TRY IT

**The plugin:** pr-review-toolkit, from the official marketplace. A kit of review agents, one install.

**Just ask Claude Code**
```
Review my changes before I open the PR.
```

**What Claude now does** *(it could not before the install; each line is one of the kit's agents)*
- Checks the tests cover the change
- Hunts silent failures
- Checks the comments still match the code
- Suggests simpler code
- Hands you one list of issues to fix

**Before / after** *(one slim line)*: Before: your own checklist, prompted every time, rebuilt by each
teammate. After: installed once, shared with the team.

**Footnote** *(small)*: Only install plugins you trust.

No command and no install path on the slide.

---

## 12 · Bonus: background subagents · LEARN *(focus framing; Altaf, round 6)*

**One line:** Something breaks mid-feature. [Hand it off, keep building.]
**What:** A background subagent takes the side task in its own context.
**Why:** You keep your train of thought. It reports back when done.

**Interruption chips**, each drawn as handed off (an arrow into a background lane):
Token expired · CI went red · Flaky test · Review comment · Dependency alert · Doc lookup · On-call log check

---

## 13 · Bonus · TRY IT *(one scenario, two lanes)*

**Main lane (you):** Building the checkout feature... *(keeps going the whole width)*
**Pops up:** CI went red: auth token expired.
**Just ask Claude Code**
```
Use a subagent to handle this in the background.
I'm staying on the feature.
```
**Background lane:** reads the CI log > finds the expired token > renews it > reruns the tests >
**Reports back: done.**

**Before / after** *(one slim line)*: Before: stop, fix, lose the thread. After: keep building.

No agent file, YAML, Ctrl+B or worktree on the slide.

---

## 14 · Close *(new)*

**Kicker:** THAT'S THE LIST
**Headline:** Save it. Share it. [Follow for more.]
**Three rows**, an icon each:
- **Save** for the next time you open Claude.
- **Share** with a dev on your team.
- **Follow** @teachmebro for more like this.
**The logo** with clear space, then "Altaf Shaikh" and "@teachmebro". The SAVE IT cue moves here from 13.
Footer reads 14 / 14; the progress bar has 14 segments.

---

## Fit notes for design-lead

- LEARN slides now carry about half the words: set the body larger than r5's 33 px wherever it fits,
  one size for every LEARN slide.
- 04's tiles are the slide: icon plus label, two or three per row, readable at 360 px. No sentence in a tile.
- 05's dashboard is a redrawn mockup in the purple system, not a screenshot, and not copied from any
  internal dashboard. Prompt above, artifact below or beside it, gotcha card last.
- The words are content-lead's. If a line does not fit, flag it back; do not reword it.

# Reel v3 coverage: every detail of the posted carousel

Altaf on storyboard v3 (2026-11-29): "There are many things you have dropped. There are details present
in the original LinkedIn post. In each slide, you didn't consider everything."

Source: the carousel as posted, `ready/linkedin/*.pdf` (14 slides). The PDF is raster, so its words are read from
`deck-r6.py` (FEATURES, cover constants) and `02-carousel-copy-r6.md`, which built it.

**Before** is storyboard v3 as Altaf reviewed it (18 beats). **After** is the rebuilt v3 (29 beats).
`in` = on screen, and voiced where it carries meaning · `partly` = some of it is shown · `missing` = not in
the Reel · `out` = left out on purpose, with the reason on the row. A beat id names where the detail lands.

Every new spoken line uses the carousel's own wording or a shorter cut of it, so it maps to the same
04-fact-check.md rows. No Slack-mention trigger is claimed anywhere: the documented triggers are a
schedule, an API call or a GitHub event (rows 3, R4-12). 3b keeps "every morning at 9" until Altaf picks
between that and a GitHub PR-opened trigger.

## 01 Cover

| Detail | Before | After |
|---|---|---|
| CLAUDE IS / NOT A / CHAT BOX. | in (h1) | in (h1) |
| Subline "6 features every developer should learn before 2026 ends" | partly (h3 voices "five features, plus one bonus") | in (h3, on screen as the subline with the 5 + 1 count). "6" is kept out: Altaf's caption fix counts five plus one bonus |
| The six item names | in (h3 chips) | in (h3 chips) |
| "2026 EDITION" | missing | in (h3, a kicker chip) |
| "save for later" cue | missing | in (h3, a small bookmark cue) |

## 02 Claude Code · LEARN

| Detail | Before | After |
|---|---|---|
| FEATURE 01 tag | in (1a header 01) | in (1a) |
| One line: "It replaced my editor. I moved my day into it." | missing | in (1a, voiced) |
| What: "An agent in your repo: it reads, edits, runs and checks." | missing | in (1w, voiced) |
| Why: "Editor, terminal and browser in one window." | in (1a) | in (1s, voiced) |
| Use 1: Learn a new repo. Ask how a request flows. | missing | in (1u, voiced; the detail on screen) |
| Use 2: Fix a failing test. It runs, edits, reruns. | in (1b, real capture) | in (1b, real capture) |
| Use 3: Plan first. Shift+Tab: a plan, no edits. | missing | in (1u, voiced) |
| Use 4: Ship it. Ask it to commit, then "create a pr". | missing | in (1u, voiced; the "create a pr" ask on screen) |

## 03 Claude Code · the one-window screen

| Detail | Before | After |
|---|---|---|
| Headline "One window. My whole dev day." | partly (1a "one window") | in (1s) |
| Start: desktop app > Code tab > open your repo folder > type what you want | missing | in (1s, on screen as four steps) |
| Pane: Terminal, run a command without leaving the session | partly (1a, name only) | in (1s, voiced) |
| Pane: Browser, your dev server loads in the pane | partly (1a, name only) | in (1s, voiced) |
| Pane: Diff, review every change file by file | missing | in (1s, voiced) |
| Pane: Context, how full the session is | missing | in (1s, on screen) |
| Pane: Model, switch mid-session | missing | in (1s, on screen) |
| Pane: Background tasks, subagents and long commands keep running | missing | in (1s, on screen) |
| Pane: Connectors, managed from Customize | missing | in (1s, on screen) |
| Pane: Past sessions in the sidebar | missing | in (1s, on screen with the five sample session names) |
| Close: "Arrange the panes side by side. One window gives you all of it." | missing | in (1s, on screen) |
| Mock-up content: repo shop-api, branch main, model Opus | missing | out: 1b's real capture is the proof of a session; a second redrawn app window would be the detailed UI the playbook turns into chips |

## 04 Artifacts · LEARN

| Detail | Before | After |
|---|---|---|
| One line: "Ask for a thing, not an answer." | in (2a) | in (2a) |
| What: "Claude builds it in a window beside the chat." | missing | in (2w, voiced) |
| Why: "Something you can use, keep and share." | partly (2b "share") | in (2w, on screen; 2b voices share) |
| Tile: Diagram | missing | in (2w, voiced) |
| Tile: Dashboard | partly (2a card) | in (2w, voiced) |
| Tile: Regex tester | missing | in (2w, voiced) |
| Tile: JSON diff | missing | in (2w, on screen) |
| Tile: Cron previewer | missing | in (2w, on screen) |
| Tile: Page mock | missing | in (2w, on screen) |
| Tile: App that calls Claude | missing | in (2w, voiced) |

## 05 Artifacts · TRY IT

| Detail | Before | After |
|---|---|---|
| The ask: CSV of 90 days of CI builds (date, branch, minutes, status); build time trend, pass rate, slowest branches, filter by branch | partly (2b, "Make it a dashboard") | in (2b, the full ask on screen) |
| Window title "CI builds, last 90 days", Artifact tag, Share button | in (2b) | in (2b) |
| Filter "Branch: all" and the "Last 90 days" chip | partly (2b, the date chip) | in (2b) |
| KPI tiles: Builds, Pass rate, Median | in (2b) | in (2b) |
| Line chart: build minutes by week | in (2b) | in (2b) |
| Bar chart: slowest branches | in (2b) | in (2b) |
| "sample data" label | in (2b) | in (2b) |
| Gotcha: artifacts start private; a shared one that calls Claude counts against each viewer's own plan | missing | in (2g, voiced) |

## 06 Scheduled tasks · LEARN

| Detail | Before | After |
|---|---|---|
| Preview chip | in (3a) | in (3a) |
| One line: "A prompt plus a trigger. It runs in the cloud." | in (3a) | in (3a) |
| Why: "Recurring work runs with the laptop closed." | in (3b) | in (3w, voiced) |
| Three triggers: Schedule · API · GitHub | partly (3a, a clock trigger) | in (3w, voiced) |
| Use: Review PRs on a clock. Every day at 9. | in (3b) | in (3u and 3b) |
| Use: Triage new issues. On each new issue. | missing | in (3u, voiced) |
| Use: Draft release notes. On each release. | missing | in (3u, voiced) |
| Use: Run it from your pipeline. One HTTP POST. | missing | in (3u, voiced; "one HTTP POST" on screen) |

## 07 Scheduled tasks · TRY IT

| Detail | Before | After |
|---|---|---|
| Ask: `/schedule daily PR review at 9am` | in (3b) | in (3b, voiced) |
| Or click: claude.ai/code/routines > New task | missing | in (3b, on screen) |
| One morning: 08:00 closed, 09:00 the review runs in the cloud, 09:30 standup, review waiting | in (3b) | in (3b) |
| "every day" repeat mark | in (3b) | in (3b) |

## 08 Connectors · LEARN

| Detail | Before | After |
|---|---|---|
| One line: "Every connector is another Infinity Stone. Claude knows your whole stack." | missing | in (4a, voiced; original art only, no gauntlet or stones, as on the carousel) |
| What: "Connectors are MCP servers: Claude reads and acts in your tools." | missing | in (4w, voiced) |
| Why: "No re-explaining context. It keeps your tools in step." | missing | in (4w, voiced; "in step" on screen) |
| Power-up meter rising to FULL STACK | partly (4a meter, no cap) | in (4w) |
| GitHub: PRs and commits | partly (name only) | in (4w) |
| Jira: creates, updates, moves tickets | partly (name only) | in (4w) |
| Sentry: reads the error | partly (name only) | in (4w) |
| Slack: reads the thread | partly (name only) | in (4w) |
| Google Drive: pulls the spec | partly (name only) | in (4w) |
| Gmail: finds the email | partly (name only) | in (4w) |
| Descript: edits the video | missing | in (4w) |

## 09 Connectors · TRY IT

| Detail | Before | After |
|---|---|---|
| Ask: "Fix the login-timeout ticket." | missing (cut in v3) | in (4b, voiced) |
| Chain: reads the ticket · Jira | in (4b) | in (4b) |
| Chain: changes the code · Claude Code | in (4b) | in (4b) |
| Chain: opens the PR · GitHub | in (4b) | in (4b) |
| Chain: moves the ticket to In Review · Jira | partly ("to review") | in (4b, "In Review") |
| Before / after: paste the ticket, open the PR, update Jira by hand / one ask | missing | in (4b, on screen) |
| Footnote: connect once under Customize > Connectors; set write tools to Needs approval | missing | in (4b, on screen) |

## 10 Plugins · LEARN

| Detail | Before | After |
|---|---|---|
| One line: "A connector gives Claude a tool. A plugin gives it a skill set." | in (5a) | in (5a) |
| Why: "Packed by someone who already solved it." | missing | in (5w, voiced) |
| Why: "One install, and your team runs the same setup." | in (5b) | in (5b) |
| Commands: one word, whole workflow | partly (name only) | in (5w) |
| Skills: know-how on demand | partly (name only) | in (5w) |
| Subagents: specialists on call | partly (name only) | in (5w; the tile still lifts out into the BONUS) |
| Hooks: runs every time | partly (name only) | in (5w) |
| MCP servers: tools come wired | partly (name only) | in (5w) |

## 11 Plugins · TRY IT

| Detail | Before | After |
|---|---|---|
| The plugin: pr-review-toolkit, from the official marketplace, a kit of review agents | missing | in (5t, voiced) |
| Ask: "Review my changes before I open the PR." | missing | in (5t, voiced) |
| Checks the tests cover the change | missing | in (5t, voiced) |
| Hunts silent failures | missing | in (5t, voiced) |
| Checks the comments still match the code | missing | in (5t, on screen) |
| Suggests simpler code | missing | in (5t, on screen) |
| Hands you one list of issues to fix | missing | in (5t, voiced) |
| Before / after: your own checklist, rebuilt by each teammate / installed once, shared | missing | in (5t, on screen) |
| Footnote: only install plugins you trust | missing | in (5t, on screen) |

## 12 Bonus · LEARN

| Detail | Before | After |
|---|---|---|
| BONUS tag, BACKGROUND SUBAGENTS | in (6a) | in (6a) |
| One line: "Something breaks mid-feature. Hand it off, keep building." | in (6b) | in (6w, voiced) |
| What: a background subagent takes the side task in its own context | missing | in (6w, on screen) |
| Why: you keep your train of thought; it reports back when done | partly (6c "reports back") | in (6w and 6c, voiced) |
| Interruptions: token expired, CI went red, flaky test | partly (CI went red) | in (6w, voiced) |
| Interruptions: review comment, dependency alert, doc lookup, on-call log check | missing | in (6w, on screen, each handed off) |

## 13 Bonus · TRY IT

| Detail | Before | After |
|---|---|---|
| Main lane: building the checkout feature | in (6b) | in (6b) |
| Pop-up: "CI went red: auth token expired." | partly ("CI went red") | in (6b) |
| Ask: "Use a subagent to handle this in the background. I'm staying on the feature." | missing | in (6b, voiced) |
| Lane: reads the CI log | in (6c) | in (6c) |
| Lane: finds the expired token | partly ("finds what broke") | in (6c, voiced) |
| Lane: renews it | missing (cut in v2) | in (6c, voiced) |
| Lane: reruns the tests | in (6c) | in (6c) |
| Reports back: done. | in (6c) | in (6c) |
| Before / after: stop, fix, lose the thread / keep building | missing | in (6c, on screen) |

## 14 Close

| Detail | Before | After |
|---|---|---|
| Kicker: THAT'S THE LIST | missing | in (o1, voiced) |
| Save it | in (o1) | in (o1) |
| Share it ("with a dev on your team") | partly (o2, the habit line) | partly (o2): the line names a habit, not a person (inspiration-r3 P4, Altaf's pick) |
| Follow @teachmebro | in (o3) | in (o3) |
| The logo | in (o3) | in (o3) |
| "Altaf Shaikh" under the logo | missing | out: Altaf's locked close is the logo plus "Follow @teachmebro for more AI content", nothing else |
| Footer 14 / 14 and the segmented progress bar | missing | out: Altaf removed the progress line from the Reel |

## Counts per slide (details in the Reel, of all)

| Slide | Before: in / partly / missing | After: in / partly / out (reason on the row) |
|---|---|---|
| 01 Cover | 2 / 1 / 2 | 5 / 0 / 0 |
| 02 Claude Code LEARN | 3 / 0 / 5 | 8 / 0 / 0 |
| 03 One window | 0 / 3 / 9 | 11 / 0 / 1 |
| 04 Artifacts LEARN | 1 / 2 / 7 | 10 / 0 / 0 |
| 05 Artifacts TRY IT | 5 / 2 / 1 | 8 / 0 / 0 |
| 06 Scheduled LEARN | 4 / 1 / 3 | 8 / 0 / 0 |
| 07 Scheduled TRY IT | 3 / 0 / 1 | 4 / 0 / 0 |
| 08 Connectors LEARN | 0 / 7 / 4 | 11 / 0 / 0 |
| 09 Connectors TRY IT | 3 / 1 / 3 | 7 / 0 / 0 |
| 10 Plugins LEARN | 2 / 5 / 1 | 8 / 0 / 0 |
| 11 Plugins TRY IT | 0 / 0 / 9 | 9 / 0 / 0 |
| 12 Bonus LEARN | 2 / 2 / 2 | 6 / 0 / 0 |
| 13 Bonus TRY IT | 4 / 2 / 3 | 9 / 0 / 0 |
| 14 Close | 3 / 1 / 3 | 4 / 1 / 2 |
| **All 14 slides (112 details)** | **32 / 27 / 53** | **108 / 1 / 3** |

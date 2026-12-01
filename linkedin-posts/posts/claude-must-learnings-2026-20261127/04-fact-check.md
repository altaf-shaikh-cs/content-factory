# Fact check — round 1

Checked 2026-11-27 against public Anthropic pages only. Verdicts: **confirmed** · **reworded** (true once
the wording changes) · **flagged** (Altaf decides, or it stays out).

| # | Claim in the idea | Verdict | What the post says instead | Source |
|---|---|---|---|---|
| 1a | Claude Code has terminal, file system and browser access | confirmed | Reads the codebase, edits files, runs terminal commands; with Chrome connected (`claude --chrome`, Claude in Chrome extension) it opens the browser to check its work | code.claude.com/docs/en/overview , code.claude.com/docs/en/chrome |
| 1b | "One screen shows context usage, connectors and background jobs" | **flagged** | No single panel shows all three. The desktop app's Code tab has them as separate panes (Context card, Customize > Connectors, Background tasks); the CLI has `/context`, `/mcp`, `/tasks`. Post says "the same app", not "one screen" | code.claude.com/docs/en/desktop , code.claude.com/docs/en/commands |
| 1c | "You don't need a separate coding environment or coding tool in 2026" | **flagged, oversells** | Anthropic ships Claude Code for Terminal, VS Code, JetBrains, Desktop and Web, i.e. alongside an IDE, not instead of one. Defensible version: "For most of my day, I stopped switching between editor, terminal and browser. One Claude session reads the code, runs it and checks the page." It is first-person and true if it matches Altaf's week | code.claude.com/docs/en/overview |
| 2 | Artifacts | confirmed | Opens beside the chat; documents, code, single-page sites, diagrams, dashboards, small interactive tools; private until shared; AI-powered artifacts can call Claude using the viewer's plan. "React" by name was not confirmed, so the post does not say it | support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them , code.claude.com/docs/en/artifacts |
| 3 | Routines / scheduled tasks | **reworded** | Public name is now **scheduled tasks (formerly routines)**. Triggers: a schedule, an API call, a GitHub event. Runs on Anthropic's cloud, so the laptop can be closed. Research preview, Pro and up. Desktop also has local scheduled tasks that only run while the app is open | code.claude.com/docs/en/routines , code.claude.com/docs/en/desktop-scheduled-tasks |
| 4 | Connectors | confirmed | MCP-based integrations from the Connectors directory; work in claude.ai, desktop, mobile, Cowork and Claude Code; one added in claude.ai shows up in Claude Code sessions | claude.com/docs/connectors/overview , code.claude.com/docs/en/mcp |
| 5 | Plugins | confirmed | A plugin bundles skills, subagents, hooks and MCP servers; installed from a marketplace with `/plugin`; also in claude.ai and Cowork under Customize > Plugins | code.claude.com/docs/en/plugins/overview , claude.com/docs/plugins/overview |
| 6 | Bonus, "nested sessions" | **reworded** | Not Anthropic's term. Public names: **background subagents** (own context window, keep working while you do, notify on completion), **background sessions** (agent view, research preview) and `/fork`. "No worktrees to manage" holds by default for subagents (worktree isolation is opt-in). Not checked for background sessions (`worktree.bgIsolation`), so the post scopes the claim to subagents | code.claude.com/docs/en/sub-agents , code.claude.com/docs/en/agent-view , code.claude.com/docs/en/worktrees |
| 7 | Bonus 2 (proposed) | confirmed | **Skills**: a folder with a SKILL.md that Claude loads when the task fits, or you run as `/skill-name`; works in claude.ai, Cowork and Claude Code. Alternative: **hooks**, shell commands that run at lifecycle events such as after every edit | code.claude.com/docs/en/skills , code.claude.com/docs/en/hooks-guide |

No statistic appears in the post or the images. Every number in it counts items (6 features, 2 bonuses).

# Fact check — round 4 (the teaching slides)

Checked 2026-11-28 against public Anthropic pages only, by two read-only doc checks (dexters-lab card
handoffs 008 to 011). Same verdicts as round 1. Every line of [02-carousel-copy-r4.md](./02-carousel-copy-r4.md)
maps to a row here or to rows 1 to 7 above. Commands are copied as the docs print them.

| # | Claim on the slide | Verdict | What the slide says | Source |
|---|---|---|---|---|
| R4-01 | Install line | confirmed | `curl -fsSL https://claude.ai/install.sh` piped to `bash` is the recommended native installer (macOS, Linux, WSL); npm is the alternative | code.claude.com/docs/en/setup |
| R4-02 | `claude` in a repo starts a session | confirmed | `cd your-repo && claude` | code.claude.com/docs/en/setup |
| R4-03 | `/init` and CLAUDE.md | reworded | "/init writes a starter CLAUDE.md, and Claude reads that file at the start of every session" (docs: "Run /init to generate a starter CLAUDE.md"; "Claude reads them at the start of every session") | code.claude.com/docs/en/memory , code.claude.com/docs/en/commands |
| R4-04 | Plan mode | confirmed | Shift+Tab cycles permission modes including plan; plan mode "reads files, runs shell commands to explore, and writes a plan, but does not edit your source" | code.claude.com/docs/en/permission-modes |
| R4-05 | Commit and PR | confirmed | Prompts quoted from the docs: "commit my changes with a descriptive message", "create a pr" | code.claude.com/docs/en/quickstart , code.claude.com/docs/en/common-workflows |
| R4-06 | Chrome check | reworded | `claude --chrome`: "read console errors and DOM state directly, then fix the code". Needs the Chrome extension and a Claude plan login; not shown on the slide | code.claude.com/docs/en/chrome |
| R4-07 | Artifact types | reworded | "documents, code snippets, single-page websites, images, diagrams and flowcharts, dashboards, and small interactive tools"; "opens in its own window beside your conversation". Mermaid and React are not named, so not used | support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them |
| R4-08 | Artifacts as apps | confirmed | Can call Claude; "can store data between sessions"; "can connect to the apps you've connected to Claude" | same article |
| R4-09 | Artifact sharing gotcha | confirmed | "Artifacts start private to you"; usage of an AI-powered artifact "counts against each person's own plan limits rather than yours" | same article |
| R4-10 | Artifact use examples (regex tester, JSON diff, cron previewer, page mock) | confirmed as category | Examples of "small interactive tools" and "single-page websites"; illustrative, no capability beyond the listed types | same article |
| R4-11 | Scheduled tasks name and status | confirmed | Page "Automate work with scheduled tasks", "formerly routines", "in research preview"; Pro, Max, Ultra, Team, Enterprise ("Pro and up") | code.claude.com/docs/en/routines |
| R4-12 | Triggers | confirmed | Schedule, API (HTTP POST to the task's endpoint), GitHub (pull request, release, issue events) | code.claude.com/docs/en/routines |
| R4-13 | Try it | confirmed | `/schedule daily PR review at 9am` is the docs' own example; web UI at claude.ai/code/routines | code.claude.com/docs/en/routines |
| R4-14 | Scheduled tasks gotcha | confirmed | New session each run, repo cloned at the start; pushes to a `claude/` branch unless the prompt says otherwise; cloud minimum interval 1 hour. Not used: "no memory of previous runs" (not found) | code.claude.com/docs/en/routines , code.claude.com/docs/en/desktop-scheduled-tasks |
| R4-15 | Connectors are MCP servers, everywhere | reworded | "MCP servers you've added in claude.ai, known as connectors, are automatically available in Claude Code" (when logged in with a claude.ai account); web, desktop, mobile. "Built on MCP" as a sentence is not on the connectors page; "MCP servers" is the docs' wording | code.claude.com/docs/en/mcp , claude.com/docs/connectors/overview |
| R4-16 | Custom connector by URL | confirmed | Add a connector by URL, all plans (Free: one custom connector; Team and Enterprise: an Owner adds it) | claude.com/docs/connectors/custom/add-unlisted |
| R4-17 | Try it: `claude mcp add`, `/mcp` | confirmed | `claude mcp add --transport http <name> <url>`; `/mcp` shows status and authenticates OAuth servers | code.claude.com/docs/en/mcp |
| R4-18 | Project scope `.mcp.json` | confirmed | Project scope stores config in `.mcp.json` at the project root, shared through version control. The `--scope` flag spelling was not shown, so the slide says "project scope" in words | code.claude.com/docs/en/mcp |
| R4-19 | Connector gotcha | confirmed | "Verify you trust each server before connecting it. Servers that fetch external content can expose you to prompt injection risk"; per-tool Always allow, Needs approval, Blocked | code.claude.com/docs/en/mcp , claude.com/docs/connectors/overview |
| R4-20 | Plugin contents | reworded | Skills, commands, agents (subagents), hooks, MCP servers, LSP servers (the reference also lists monitors, executables, themes, channels; not shown) | code.claude.com/docs/en/plugins/components |
| R4-21 | Try it: plugin install | confirmed | `/plugin install commit-commands@claude-plugins-official`; the official marketplace is added the first time you start an interactive session. In a session the command opens the plugin's panel to confirm | code.claude.com/docs/en/plugins/install |
| R4-22 | Hooks after every edit | confirmed (round 1, row 7) | A hook runs a shell command at a lifecycle event, such as after every edit | code.claude.com/docs/en/hooks-guide |
| R4-23 | Plugin gotcha | confirmed | "can execute arbitrary code on your machine with your user privileges" | code.claude.com/docs/en/plugins/security |
| R4-24 | Team plugin sharing | **not used** | Docs: committing the `.claude/settings.json` entry turns it on but each teammate still installs with project scope; "teammates are prompted" was not found. Use dropped from the slide | code.claude.com/docs/en/plugins/install |
| R4-25 | Subagent basics | confirmed | Own context window; returns only the summary; files are Markdown with YAML frontmatter in `.claude/agents/` | code.claude.com/docs/en/sub-agents |
| R4-26 | Background | confirmed | Ctrl+B moves a running subagent to the background; `background: true` in frontmatter keeps it there | code.claude.com/docs/en/sub-agents |
| R4-27 | Explore, `tools`, `model` | confirmed | Built-in Explore is read-only; `tools` restricts tools; `model` takes sonnet, opus, haiku, an ID or inherit | code.claude.com/docs/en/sub-agents |
| R4-28 | Subagent gotcha | confirmed | Without `isolation: worktree` a subagent "starts in the main conversation's current working directory"; with it, a temporary git worktree. "Collide" is the consequence stated in plain words | code.claude.com/docs/en/sub-agents |
| R4-29 | Subagents cannot ask questions mid-run | **not used** | Not found as worded (permission prompts surface in the main session) | code.claude.com/docs/en/sub-agents |
| R4-30 | Artifact versions, in-place edit | **not used** | Not in the help article | support.claude.com/en/articles/9487310 |

Open flags in the image after round 4: **0**. Rows 1b and 1c from round 1 stay caption-only questions for Altaf.

# Fact check — round 5 (one screen, asks instead of commands)

Checked 2026-11-28 against public Anthropic pages only, by one read-only doc check (dexters-lab card,
round 5). Every new line of [02-carousel-copy-r5.md](./02-carousel-copy-r5.md) maps to a row here.
R4-01, R4-02, R4-03, R4-06, R4-17 and the subagent file in R4-25/26 leave the slides.

| # | Claim on the slide | Verdict | What the slide says | Source |
|---|---|---|---|---|
| R5-01 | "It replaced my editor. I moved my day into it." | **Altaf's first-person claim** | His call (2026-11-28), overriding row 1c's softening. It states what he did, not a product fact; the product still ships for VS Code and JetBrains | Altaf, round 5 feedback |
| R5-02 | Terminal pane | confirmed | "The integrated terminal lets you run commands alongside your session without switching to another app" | code.claude.com/docs/en/desktop |
| R5-03 | Browser pane | confirmed | "Claude can start a dev server and open it in the Browser pane to verify its changes" | code.claude.com/docs/en/desktop |
| R5-04 | Diff | reworded | Review "modifications file by file"; comment on a line. Accept/reject per change is only in Manual mode, so the slide does not say it | code.claude.com/docs/en/desktop |
| R5-05 | Context | reworded | Context usage in the Context card of the session details panel, with a breakdown by category. Slide: "See how full the session is", no exact count | code.claude.com/docs/en/desktop |
| R5-06 | Model | confirmed | Model picker; "You can change the model during the session" | code.claude.com/docs/en/desktop |
| R5-07 | Background tasks | confirmed | The tasks pane shows "subagents, background shell commands, and dynamic workflows" | code.claude.com/docs/en/desktop |
| R5-08 | Connectors | confirmed | "click Customize in the sidebar and open Connectors" | code.claude.com/docs/en/desktop |
| R5-09 | Past sessions | reworded | "The sidebar lists your sessions"; you open one. Slide: "Open one, see what happened" | code.claude.com/docs/en/desktop |
| R5-10 | One window | confirmed | "panes you can arrange in any layout: chat, diff, browser, terminal, file, plan, tasks, and subagent" (Desktop v1.2581.0+). Settles row 1b: one window, panes side by side; Connectors sit under Customize in the same window | code.claude.com/docs/en/desktop |
| R5-11 | Start as a UI step | reworded | Quickstart: Code tab, open the project folder, "Type what you want Claude to do". Needs Pro and up; no CLI install | code.claude.com/docs/en/desktop-quickstart |
| R5-12 | Scheduled tasks ask and click path | confirmed | `/schedule daily PR review at 9am` in a session; web: claude.ai/code/routines > "New task". Plain words in any desktop session also create a task, but may be local, so the slide keeps the cloud forms | code.claude.com/docs/en/routines , code.claude.com/docs/en/desktop-scheduled-tasks |
| R5-13 | Connectors click path | confirmed | Customize > Connectors; "Connect to Claude"; custom: "Add" > "Add custom connector", name and URL (Free to Ultra; Team and Enterprise via Organization settings) | claude.com/docs/connectors/overview , claude.com/docs/connectors/custom/add-unlisted |
| R5-14 | "Read the login-timeout ticket and make the change it asks for." | illustrative | Example ask, same use as R4 Connectors use 1; no capability beyond a connected ticket tool | code.claude.com/docs/en/mcp |
| R5-15 | Plugins click path | reworded | claude.ai and desktop: Customize > Plugins, "Discover" tab; Code tab: "+" next to the prompt box > "Add plugins" | claude.com/docs/plugins/overview , code.claude.com/docs/en/plugins/install |
| R5-16 | Subagent ask | confirmed | Docs' own example: "Use a subagent to run the test suite and report only the failing tests with their error messages"; subagents Claude starts run in the background by default; Ctrl+B in the terminal | code.claude.com/docs/en/sub-agents |
| R5-17 | "/agents > Generate with Claude", "run this in the background" | **not used** | Not found as worded | code.claude.com/docs/en/sub-agents |

Open flags in the image after round 5: **0**. R5-01 is Altaf's own claim, recorded as his.

# Fact check — round 6 (word budget, dashboard worked example)

Checked 2026-11-28 against the rows above; no new doc claim. Round 6 cuts words, so each shortened line
must still say only what its source row says.

| # | Claim on the slide | Verdict | What the slide says | Source |
|---|---|---|---|---|
| R6-01 | Shortened LEARN lines on 02, 06, 08, 10, 12 | confirmed by the earlier rows | Each cut line is a subset of R4-04, R4-05, R4-11 to R4-18, R4-20, R4-22, R4-25 to R4-27, R5-01; nothing added | rows above |
| R6-02 | Artifacts tiles (diagram, dashboard, regex tester, JSON diff, cron previewer, page mock, app that calls Claude) | confirmed as category | R4-07, R4-08, R4-10 | support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them |
| R6-03 | Dashboard ask: paste a CSV of CI builds, get an interactive dashboard with a trend, pass rate, slowest branches and a branch filter | confirmed as category | "dashboards" and "small interactive tools" are listed artifact types (R4-07); pasted data, not a file upload or a live source | same article |
| R6-04 | KPI values, chart shapes and branch names in the 05 mockup | sample data | Drawn for the mockup and labelled "sample data"; not a statistic | n/a |
| R6-05 | 06 `Preview` chip, no "formerly routines" prose | confirmed | R4-11: research preview. The old name leaves the slide (Altaf, round 6) | code.claude.com/docs/en/routines |
| R6-06 | 07 timeline: 09:00 the PR review runs in the cloud with the laptop closed; at standup the review is waiting | confirmed | R4-13 (daily at 9am), row 3 (runs on Anthropic's cloud, laptop can be closed), R4-14 (each run is its own session, opened afterwards). Example times, no stat. The gotcha (fresh clone, `claude/` branch, hourly minimum) leaves the slide | code.claude.com/docs/en/routines |
| R6-07 | 08 "Connectors are MCP servers: Claude reads and acts in your tools" | confirmed | "so Claude can find information there and take actions for you" (C4); R4-15 for MCP | claude.com/docs/connectors |
| R6-08 | 08 chips Jira, Sentry, Slack, Google Drive, Gmail, Descript | confirmed in the directory | Jira is listed as "Atlassian MCP"; Descript: "a video editor you can direct through conversation". Canva is listed but its actions were not checked, so it is out. Payoffs are read actions (C4) except Jira and Descript | claude.com/connectors , claude.com/marketplace/connectors/descript |
| R6-09 | 08 GitHub: "PRs and commits" | reworded in the source, accepted on the slide | The claude.ai GitHub integration is read-only sync. In Claude Code, commits and PRs go through git and `gh pr create` (R4-05). The chip is true for Claude Code, which is the deck's setting; GitHub was not found as a directory listing | support.claude.com/en/articles/10167454 , code.claude.com/docs/en/common-workflows |
| R6-10 | 08/09 Jira creates, updates, moves tickets; "Moves the ticket to In Review" | confirmed | Atlassian Rovo MCP: `createJiraIssue`, `editJiraIssue`, `transitionJiraIssue` ("Transition a work item to a new status"); needs write scope | support.atlassian.com/atlassian-rovo-mcp-server/docs/supported-tools/ |
| R6-11 | 09 chain across connectors in one Claude Code session | confirmed | Connectors added in claude.ai are available in Claude Code (R4-15); PR via `gh` (R6-09); Needs approval per tool (R4-19) | code.claude.com/docs/en/mcp |
| R6-12 | 10 plugin bundles commands, skills, subagents, hooks, MCP servers; team runs the same setup | confirmed with caveat | R4-20. Project scope is "enabled for everyone who works in this repository"; each teammate still installs once per clone, so the slide says "runs the same setup", not "gets it automatically" | code.claude.com/docs/en/plugins/install |
| R6-13 | 11 pr-review-toolkit | confirmed | Official marketplace: "bundles 6 expert review agents": comment-analyzer, pr-test-analyzer, silent-failure-hunter, type-design-analyzer, code-reviewer, code-simplifier. The slide's four lines map to pr-test-analyzer, silent-failure-hunter, comment-analyzer, code-simplifier. Claude delegates to a subagent by its description or when named, so a plain ask can reach them | github.com/anthropics/claude-plugins-official/tree/main/plugins/pr-review-toolkit , code.claude.com/docs/en/sub-agents |
| R6-14 | 12/13 hand off a side task, keep working, it reports back | confirmed | "Background subagents run concurrently while you continue working"; results arrive "as a completion notification"; the docs' phrasing "use a subagent to ..." | code.claude.com/docs/en/sub-agents |
| R6-15 | 12 interruption chips | sourced as common, except "Token expired" | CI failures (Widder et al., FSE '19), flaky tests and on-call (Microsoft "Bad Days", arXiv 2410.18379), review (GitHub Good Day), dependency alerts (He et al., arXiv 2206.07230), doc lookup (Atlassian State of DevEx 2025). "Token expired" is Altaf's own example, unsourced as common. No interruption-cost figure on the slide | par.nsf.gov/servlets/purl/10157108 , arxiv.org/html/2410.18379v1 , github.blog/news-insights/research/octoverse-spotlight-good-day-project/ , arxiv.org/abs/2206.07230 , atlassian.com/blog/developer/developer-experience-report-2025 |
| R6-16 | 13 scenario: the subagent renews an expired CI token while you build | illustrative, accepted risk | A subagent runs commands in your checkout (R4-28). The side task touches CI config, not the feature's files, so the two do not collide; the worktree note leaves the slide at Altaf's call | code.claude.com/docs/en/sub-agents |
| R6-17 | 14 close | n/a | No claim | n/a |
| R7-01 | Reel beat 2: the typed CSV rows (dates, branch, minutes, pass or fail) | sample data | Written for the Reel by design-lead on the 05 mockup's own branch names; the `sample data` tag is on screen whenever a value is. Extends R6-04; not a statistic | n/a |
| R7-02 | Reel lines: "Editor, terminal, browser. One window." · "Runs in the cloud. Laptop closed." · "One install. A whole skill set." · "Something breaks mid-feature. Hand it off. Keep building." · "Save it for the next time you open Claude." | confirmed by the earlier rows | Compressions of slides 02, 06, 10, 12 and 14 (R5-10, row 3, R6-06, R6-12, R6-14); nothing added | rows above |
| R8-01 | Reel v2 voiceover lines (vo-script.md): Claude Code's run > edit > rerun on a failing test; "you can use and share"; "a prompt plus a trigger, running in the cloud"; "every morning at 9 ... waiting at standup, even with the laptop closed"; "plug Claude into the tools you already use"; "reads the ticket, makes the change, opens the PR, moves the ticket to review"; "your whole team runs the same setup"; the subagent "reads the CI log, finds what broke, reruns the tests, and reports back" | confirmed by the earlier rows | Slide 02 use 2 (R6-01), row 2, row 3, R4-12, R6-06, R6-07, R6-10, R6-11, R6-12, R6-14. "finds what broke" replaces "renews the token": it claims less than R6-16 | rows above |

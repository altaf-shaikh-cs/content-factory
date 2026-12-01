# Carousel copy — round 4

Altaf on round 3 (2026-11-28): "it's good but content detailing on each slide is not enough." This is a
"save this" reference, so every feature slide now teaches: **what it is, why a developer should care,
what you can do with it, try it, pro tip or gotcha**. The round-3 limit of 2 to 3 bullets is dropped.

Unchanged from round 3: the look (B poster, TeachMeBro purple `#7C3AED` and white), the cover, the
slide order, the footer (`Altaf Shaikh`, `@teachmebro`, `n / N`, swipe arrow; SAVE IT on the last).
Every line below is checked in [04-fact-check.md](./04-fact-check.md) (rows 1 to 7 from round 1, rows
R4-01 onward for this round). No statistic anywhere: the only numbers are counts, a time of day in an
example, and the documented one-hour minimum.

How to read a slide block:
- **Name** and **one line** keep the round-3 slot (Futura Condensed caps, marker box on the key words).
- **What it is** sits under the one line, or replaces it if the layout needs the room. Design-lead's call.
- **Uses** are a list; each item is a short bold lead, then the detail.
- **Try it** is set in mono, exactly as written (commands are copied from the docs; `>` marks a prompt
  typed into a session).
- **Tip** is the callout.

Copy rules kept: no emoji, no em dash, no company or internal tool name. Public product names (GitHub,
VS Code, JetBrains, Chrome) appear only where they are the feature's own wording.

---

## 1 · Cover

Unchanged from round 3: "Claude is not a chat box." / 6 features every developer should learn before
2026 ends, the index band of 5 + "+1 Background subagents". If design-lead splits a feature into two
slides, the cover list stays at 6 items; only the footer count changes.

---

## 2 · Claude Code · FEATURE 01

**One line:** Reads the code, runs it and checks the page. *(key words on the marker: "runs it")*

**What it is:** An agent that works inside your repo, in the terminal, VS Code, JetBrains, desktop and web.

**Why you care:** You hand over the whole loop: read, change, run, check.

**What you can do with it**
1. **Learn a new repo.** Ask how a request flows through the code, file by file.
2. **Fix a failing test.** It runs the suite, reads the error, edits, runs it again.
3. **Plan first.** Plan mode (Shift+Tab) explores and writes a plan without editing your code.
4. **Ship it.** "Commit my changes with a descriptive message", then "create a pr".
5. **Check the UI.** With `claude --chrome` it reads console errors and the DOM, then fixes the code.

**Try it**
```
curl -fsSL https://claude.ai/install.sh | bash
cd your-repo && claude
> find the failing test, fix it, run the tests again
```

**Tip:** Run `/init` once. It writes a starter CLAUDE.md, and Claude reads that file at the start of
every session.

---

## 3 · Artifacts · FEATURE 02

**One line:** Ask for a thing, not an answer. It opens beside the chat. *(marker: "a thing")*

**What it is:** Something Claude builds in its own window beside the chat: a document, code, a
single-page site, a diagram, a dashboard or a small interactive tool.

**Why you care:** You get something you can use, keep and share.

**What you can do with it**
1. **Draw the system.** A diagram or flowchart from a plain description of your services.
2. **Read your data.** Paste the numbers, get a dashboard you can click through.
3. **Build the small tool.** A regex tester, a JSON diff, a cron previewer.
4. **Mock the page.** A single-page site to agree on before you build the real one.
5. **Make it an app.** Artifacts can call Claude, keep data between sessions and use your connectors.

**Try it**
```
> Build an interactive tool: I paste a cron
  expression, it shows the next 5 run times
```

**Gotcha:** Artifacts start private. Share one that calls Claude and the usage counts against each
viewer's own plan, not yours.

---

## 4 · Scheduled tasks · FEATURE 03

**One line:** A prompt plus a trigger. It runs in the cloud. *(marker: "runs in the cloud.")*

**What it is:** Formerly routines, now a research preview (Pro and up). Save it once and it runs without you.

**Why you care:** Recurring work keeps going with the laptop closed.

**Three triggers:** Schedule · API · GitHub *(the round-3 chips; keep them)*

**What you can do with it**
1. **Review PRs on a clock.** Every day at 9, before standup.
2. **Triage new issues.** A GitHub issue event starts the run.
3. **Draft release notes.** A GitHub release event starts it.
4. **Run it from your pipeline.** An HTTP POST to the task's API trigger.

**Try it**
```
/schedule daily PR review at 9am
```
or set one up at claude.ai/code/routines.

**Gotcha:** Every run is a new session on a fresh clone of the repo, and it pushes to a branch starting
`claude/` unless your prompt says otherwise. Cloud runs are at most once an hour.

---

## 5 · Connectors · FEATURE 04

**One line:** Your tools, wired into Claude. *(marker: "wired into Claude.")*

**What it is:** MCP servers that let Claude read and act in your tools. Add one in Claude and it works
on web, desktop, mobile and in Claude Code.

**Why you care:** Claude works from your live tickets, docs and data.

**What you can do with it**
1. **Start from the ticket.** Claude reads it, then makes the change it asks for.
2. **Bring the spec in.** Pull the design doc into the session before planning.
3. **Connect your own service.** Add a custom connector by its URL.
4. **Share the setup.** Project scope writes `.mcp.json`; commit it and the team gets the same servers.
5. **Feed an artifact.** An artifact can use your connectors for live data.

**Try it**
```
claude mcp add --transport http <name> <url>
/mcp
```
`/mcp` shows each server's status and signs you in.

**Gotcha:** Trust a server before you connect it: one that fetches outside content can carry prompt
injection. Set risky tools to Needs approval.

---

## 6 · Plugins · FEATURE 05

**One line:** Your whole setup in one install. *(marker: "one install.")*

**What it is:** A bundle of skills, commands, subagents, hooks and MCP servers (LSP servers too) that
installs in one step.

**Why you care:** Your setup, or your team's, installs in one step on every machine.

**What you can do with it**
1. **Start from the official marketplace.** Claude Code adds it on first launch.
2. **Package your team's workflow.** Review and commit commands, shipped as one plugin.
3. **Automate the boring step.** A hook runs a shell command after every edit, like your formatter.
4. **Carry the integrations.** Bundle the MCP servers the project needs.

**Try it**
```
/plugin install commit-commands@claude-plugins-official
```

**Gotcha:** A plugin runs code on your machine with your privileges. Read what it does, hooks first,
before you install it.

---

## 7 · Bonus: background subagents · BONUS

**One line:** A helper session inside yours. Hand it a long task, it reports back. *(marker: "reports back.")*

**What it is:** A subagent with its own context window, running in the background. Only its summary
comes back to you.

**Why you care:** Long, noisy work stays out of your context, and you keep working.

**What you can do with it**
1. **Run the full suite.** Get back only the failures.
2. **Search a big codebase.** The built-in Explore agent reads, it never edits.
3. **Review your diff.** A reviewer limited to read-only tools.
4. **Cheap jobs, cheaper model.** Set `model` per helper.

**Try it** *(a file at `.claude/agents/test-runner.md`)*
```
---
name: test-runner
description: Runs the tests, reports failures
tools: Bash, Read
background: true
---
Run the test suite. Report each failing test and its error.
```
Already running one? Ctrl+B moves it to the background.

**Gotcha:** It works in your checkout. Two helpers editing the same files collide, so add
`isolation: worktree` to give one its own copy.

---

## Fit notes for design-lead

- Longest slides: 2 (Claude Code, 5 uses, 3-line try-it) and 7 (bonus, 7-line file). If either cannot
  sit legibly on one 1080x1350 slide at phone size, split it into two (A: what, why, uses; B: try it,
  tip) and say which.
- The words are content-lead's. If a line does not fit, flag it back rather than rewording it; the
  shorter version must still be on the fact-check sheet.
- Mono blocks are literal: no smart quotes, no ligatures, keep `<name>` and `<url>` as written.

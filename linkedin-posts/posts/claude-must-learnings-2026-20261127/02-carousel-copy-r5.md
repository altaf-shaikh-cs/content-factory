# Carousel copy — round 5

Altaf on round 4 (2026-11-28), condensed:
- **Value first.** Read every slide as a developer whose day looks like his. A slide with no practical
  value they can connect to their own work does not get saved. Information alone is not enough.
- **Claude Code, LEARN:** say it boldly, as his own experience: it replaced his editor, he moved his day
  into it. Keep "What you can do". Drop the Chrome console-errors use.
- **Claude Code, TRY IT is wrong.** No install line, no `cd && claude`, no `/init`. Commands make the
  reader think they must run them, when the point is that Claude does the work in the same window.
  Replace it with a designed **one-screen** slide: the desktop app as the whole environment.
- **Every other TRY IT:** where a shell command sits, show what the reader actually does: a plain ask,
  or a short UI step.

Unchanged from round 4: the look (B poster, TeachMeBro purple `#7C3AED` and white), the cover, the order,
the LEARN/TRY IT pairs (13 slides), the footer, the r4 text sizes, and every slide not named below.
Every new line maps to a row R5-xx in [04-fact-check.md](./04-fact-check.md).

Copy rules kept: no emoji, no em dash, no company or internal tool name, no personal detail. Public
product names only where they are the feature's own wording.

---

## 2 · Claude Code · LEARN · FEATURE 01

**One line:** It replaced my editor. I moved my day into it. *(marker: "I moved my day into it.")*

This is Altaf's first-person claim (his call, 2026-11-28; it overrides round 1's row 1c softening).
It says what he did, not that the product is an editor.

**What it is:** An agent that works inside your repo: it reads the code, edits it, runs it and checks
the page.

**Why you care:** Editor, terminal and browser sit in one window. You ask, and the work happens there.

**What you can do with it** *(round 4's 1 to 4, word for word; 5 "Check the UI" is dropped)*
1. **Learn a new repo.** Ask how a request flows through the code, file by file.
2. **Fix a failing test.** It runs the suite, reads the error, edits, runs it again.
3. **Plan first.** Plan mode (Shift+Tab) explores and writes a plan without editing your code.
4. **Ship it.** "Commit my changes with a descriptive message", then "create a pr".

---

## 3 · Claude Code · ONE SCREEN · FEATURE 01 *(replaces the round-4 TRY IT)*

Tab label: keep the LEARN | TRY IT toggle with TRY IT lit, so the pair grammar holds. Design-lead may
rename the lit half to ONE SCREEN if it reads better; the words below do not change either way.

**Headline:** One window. [My whole dev day.] *(marker on "My whole dev day.")*

**Start (the UI step, not a command):** Open the desktop app, click the Code tab, open your repo folder, type
what you want.

**The mockup:** a clean, redrawn Claude desktop window, not a screenshot. Each component is an icon plus
a short label and one caption line:

| # | Icon label | Caption |
|---|---|---|
| 1 | Terminal | Run a command without leaving the session. |
| 2 | Browser | Your dev server loads right in the pane. |
| 3 | Diff | Review every change, file by file. |
| 4 | Context | See how full the session is. |
| 5 | Model | Switch the model mid-session. |
| 6 | Background tasks | Subagents and long commands keep running. |
| 7 | Connectors | Your tools, managed from Customize. |
| 8 | Past sessions | Every session in the sidebar. Open one, see what happened. |

**Close (the callout card):** Arrange the panes side by side. One window gives you all of it.

**Sample content inside the mockup** (neutral, nothing from the reference screenshots):
- Sidebar sessions: "Fix signup test", "Add rate limiter", "Review open PRs", "Draft release notes",
  "Migrate config to YAML".
- Repo `shop-api`, branch `main`. The prompt in the chat: "find the failing test, fix it, run the
  tests again". A diff on `src/signup.ts`. A browser pane on `localhost:3000`. A terminal line
  `npm test` with "tests passed". A model chip (a generic model name, no version string). A context
  ring or bar with no exact token count.
- No person's name, no org, no avatar, no real session or ticket title.

---

## 5 · Artifacts · TRY IT · FEATURE 02

Words unchanged (it was already an ask). Only the frame label changes: "claude.ai" becomes
**Just ask Claude**, so it reads as a message, not a terminal.

---

## 7 · Scheduled tasks · TRY IT · FEATURE 03

**Was:** a terminal frame with `/schedule daily PR review at 9am`, then "or set one up at
claude.ai/code/routines."

**Now:**

**Just ask Claude Code** *(set as a chat message, not a terminal; `/schedule` works only in a Claude Code session)*
```
/schedule daily PR review at 9am
```
**Or click:** claude.ai/code/routines > New task.

This stays the docs' cloud form on purpose: the gotcha (fresh clone, `claude/` branch, at most once an
hour) is about cloud tasks, and a plain request in the desktop app can make a local task instead.

**Gotcha:** unchanged.

---

## 9 · Connectors · TRY IT · FEATURE 04

**Was:** `claude mcp add --transport http <name> <url>` and `/mcp`, plus the `/mcp` note.

**Now:**

**Click:** Customize > Connectors, pick your tool, Connect to Claude.
**Your own server:** Add > Add custom connector, paste its URL.

**Then just ask Claude**
```
Read the login-timeout ticket and make the change it asks for.
```

**Gotcha:** unchanged.

---

## 11 · Plugins · TRY IT · FEATURE 05

**Was:** `/plugin install commit-commands@claude-plugins-official`.

**Now:**

**Click:** Customize > Plugins > Discover, open one and install it.
**In the Code tab:** the + next to the prompt box > Add plugins.

The "a plugin can bundle" panel stays. **Gotcha:** unchanged.

---

## 13 · Bonus: background subagents · TRY IT · BONUS

**Was:** a 7-line `.claude/agents/test-runner.md` file, then "Already running one? Ctrl+B moves it to
the background."

**Now:**

**Just ask Claude Code**
```
Use a subagent to run the test suite and report
only the failing tests with their error messages.
```
It runs beside you; only the summary comes back. Already running one in the terminal? Ctrl+B moves it
to the background.

**Gotcha:** unchanged (`isolation: worktree` stays: it is the fix for the collision, not a step to start).

---

## Fit notes for design-lead

- The new slide 3 is design-lead's: icon-led components drawn in the purple B system, readable at 360 px.
  The eight captions are the words; how they sit around the window (callouts, a legend, numbered pins)
  is the layout call.
- Every ask block is a chat message (a prompt box with a send arrow), never a terminal with a `$` or a
  `>` prompt. UI steps are set as a click path with `>` between labels, in the body face, not mono.
- The words are content-lead's. If a line does not fit, flag it back; do not reword it.
- Use the r4 text sizes unless the new layout allows larger. Do not trim uses to make text bigger.

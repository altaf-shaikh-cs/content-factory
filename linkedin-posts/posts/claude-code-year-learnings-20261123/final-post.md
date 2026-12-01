# claude-code-year-learnings

**Status:** DRAFT. Not published, not scheduled. Fill every `[[ALTAF: ...]]` before posting.
**Format:** Format 3, "Top N learnings from a year of {tool}" ([formats file](../../formats/year-end-listicle-formats.md#format-3--top-n-learnings-from-a-year-of-tool-or-practice))
**Series:** year-end format test, see [sequence](../../formats/year-end-series-sequence.md) and [comparison tracker](../../performance/year-end-format-comparison.md)
**Generated:** 2026-11-23 · **Post type:** text-only · **Placeholders:** 3

---

## Final Post

I used Claude Code [[ALTAF: how often and since when, e.g. "almost every day since <month>"]] this year.
Here are the 5 things I wish I had known on day one.

1. A bigger context window is not free.
The mistake: I made the 1M context my default, so auto-compact never fired.
The fix: drop the 1M default.
How I found out: in one week, 213 tokens were re-read for every token produced.

2. One session per task.
The mistake: long sessions that carried everything. A file read at call 200 of a 947-call session gets re-read 747 more times.
The fix: one session per task, /clear in between.
How I found out: one session turned five messages into 427 API calls over 12 hours.
[[ALTAF: confirm you have since made the fixes in 1 and 2; your records say they were not applied yet on Sep 5. If not, write "The fix I am making"]]

3. Stop approving every action by hand.
The mistake: clicking yes on every prompt. About 9 in 10 of those clicks were redundant.
The fix: auto mode while I am at the keyboard. More than two months in, no misuse.
The limit: auto mode for my repo, not for prod. Unattended agents still get hard guardrails.

4. Tips do not teach. Sessions do.
The mistake: bookmarking tip threads.
The fix: when I caught myself re-explaining the same decision, I wrote it down once as a skill.
What changed: [[ALTAF: one line on what saved skills changed for you]].

5. The one that surprised me most: the bottleneck moved to me.
Once agents could draft every day, they did. At one point 9 finished posts sat unpublished. Generating was never the hard part. Shipping was.

What would be your #6?

#ClaudeCode #AIEngineering #AIAgents

---

## Fact trace

| Line | Source |
|---|---|
| 1M default, auto-compact never fired | raw-ideas/token-usage-spike.md:15 · posts/token-usage-spike-20260905/final-post.md:55 |
| 213 tokens re-read per token produced (Aug 30 to Sep 5) | raw-ideas/token-usage-spike.md:9-11 |
| One read carried 747 more calls | raw-ideas/token-usage-spike.md:26 |
| 5 messages, 427 API calls | raw-ideas/token-usage-spike.md:32 |
| One session per task, /clear | posts/token-usage-spike-20260905/final-post.md:57-61 |
| ~90% of approvals redundant; 2+ months, no misuse; guardrails for unattended | raw-ideas/claude-autoclassifier.md:5,7 · posts/claude-auto-mode-authorization-20260826/final-post.md:51-52 |
| Bookmarked tips; re-explaining decisions | posts/25-claude-code-tips-20260809/final-post.md:23-29 |
| 9 finished posts sat unpublished | content-factory CLAUDE.md, "The LinkedIn ship gate" |

## Notes

- Lessons 1 and 2 cite the measurement that exposed the problem, not an after-fix result, because no after-fix measurement is recorded. If you have one, it is a stronger line.
- Text-only: the account's text-only post holds the highest rate on record (tracker, Format performance).

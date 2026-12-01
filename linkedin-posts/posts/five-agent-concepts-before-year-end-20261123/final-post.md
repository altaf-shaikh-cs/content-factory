# five-agent-concepts-before-year-end

**Status:** DRAFT. Not published, not scheduled. Fill every `[[ALTAF: ...]]` before posting.
**Format:** Format 2, "Top N concepts you should know by year end" ([formats file](../../formats/year-end-listicle-formats.md#format-2--top-n-concepts-you-should-know-by-year-end))
**Series:** year-end format test, see [sequence](../../formats/year-end-series-sequence.md) and [comparison tracker](../../performance/year-end-format-comparison.md)
**Generated:** 2026-11-23 · **Post type:** text + image (image not generated yet) · **Placeholders:** 0

---

## Final Post

5 AI agent concepts you should know before 2026 is over.
You do not need to build them. You need to stop nodding along when they come up.

1. Context window.
Everything the model can see at once.
You have seen it when a long chat starts forgetting what you decided an hour ago.

2. Compaction.
The tool summarises old turns to make room for new ones.
You have seen it when a long session suddenly loses details from earlier. Mine never fired, because of a 1M default. At API prices, that week would have cost about $1,050.

3. Skill.
Instructions written once that the model picks up when the task fits.
You have seen it when you stop pasting the same project context into every chat.

4. Loop.
A prompt plus three things: a verifier, state and a stop.
You have seen it when an agent keeps going until a test passes, not until it says it is done.

5. Non-deterministic output.
The same input can give a different result.
You have seen it when an agent that worked last week drifts after a model or setting change. Normal code you write once and forget. An agent you keep maintaining.

The one most people get wrong: multi-agent.
More agents is not a speed upgrade. It is a spending decision.

Save this for the next time someone says "agentic" in a meeting.

#AIAgents #AIEngineering #LLM

---

## Fact trace

| Line | Source |
|---|---|
| 1M default, compaction never fired, ~$1,050 at API rates | raw-ideas/token-usage-spike.md:9-15 · posts/token-usage-spike-20260905/final-post.md:55 |
| Skill = written once, picked up when it fits; pasting context every chat | posts/five-rung-ai-automation-ladder-20260809 slide 3 · posts/claude-four-building-blocks-20260805/final-post.md:30 |
| Loop = verifier, state, stop | posts/five-rung-ai-automation-ladder-20260809 slide 4 · raw-ideas/005-loops-explained-prompt-vs-loop-agent-anatomy.md |
| Agents drift after a model or effort change; must keep maintaining | raw-ideas/ai-non-deterministic-code-vs-program-deterministic-code.md:1 · posts/non-deterministic-vs-deterministic-20260614/final-post.md:43-47 |
| Multi-agent is a spending decision | posts/anthropic-multi-agent-research-system-20260903/final-post.md:25 |

## Notes

- No placeholders. The first-person proof sits in concepts 2 and 5, both from your own records.
- Image brief: one saveable card with the five terms and their one-line definitions. Save is the target metric for this format.

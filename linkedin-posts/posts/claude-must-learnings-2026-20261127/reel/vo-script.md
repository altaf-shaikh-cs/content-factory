# Voiceover script: Claude is not a chat box (Reel iteration 3)

Altaf on v1 (2026-11-29): too fast, things fly past. He wants a voiceover that explains it start to
end, captions that follow the voice word for word, music, and visuals that change only when the voice
does, so a viewer who listens and watches never misses a part. Longer is fine; rushed is not.

Words: content-lead, in Altaf's voice (first person, a developer talking to developers). Each line is
one sentence, and each sentence is one visual beat: the screen changes when a line starts and holds
until it ends, plus a short breath. Every line maps to a row in [../04-fact-check.md](../04-fact-check.md)
(R8 rows for the new wording). No emoji, no statistic, no company or internal tool name.

`spoken` is what the voice says; `caption` is what is burned in, word for word, where the two differ
only in how a name is written (`teach me bro` is spoken, `@teachmebro` is shown).

## The script

| Beat | Spoken line | Carousel slide (details: coverage-v3.md) | Fact rows |
|---|---|---|---|
| h1 | Claude is not a chat box. | 01 cover | title |
| h3 | Five features, plus one bonus, to learn before 2026 ends. | 01 cover | rows 1 to 6 |
| 1a | One: Claude Code. It replaced my editor, and I moved my day into it. | 02 | R5-10, R6-01 |
| 1w | It's an agent in your repo: it reads, edits, runs and checks. | 02 | R5-02, R5-03 |
| 1u | Learn a new repo, plan first with Shift Tab, then ship it as a PR. | 02 | R6-01 (uses 1, 3, 4) |
| 1b | Ask it to fix a failing test, and it runs the test, edits the code, and runs it again. | 02 | R6-01 (use 2) |
| 1s | The desktop app puts your terminal, browser and diffs in one window. | 03 | R5-10, R5-02, R5-03 |
| 2a | Two: Artifacts. Ask for a thing, not an answer. | 04 | row 2, R6-01 |
| 2w | Claude builds it beside the chat: a diagram, a dashboard, a regex tester, even an app that calls Claude. | 04 | R6-02, R4-07, R4-08, R4-10 |
| 2b | Paste a CSV of your CI builds, and get a dashboard you can filter and share. | 05 | R6-03, R6-04, R7-01 |
| 2g | Artifacts start private. Share one that calls Claude, and it runs on each viewer's own plan. | 05 | R4-09 |
| 3a | Three: Scheduled tasks. A prompt plus a trigger, running in the cloud. | 06 | row 3, R4-11, R6-05 |
| 3w | It fires on a schedule, an API call or a GitHub event, even with the laptop closed. | 06 | row 3, R4-12 |
| 3u | Review PRs, triage new issues, draft release notes, or trigger it from your pipeline. | 06 | row 3, R4-12, R4-13 |
| 3b | Type slash schedule, daily PR review at 9, and it's waiting at standup. | 07 | R4-13, R6-06 |
| 4a | Four: Connectors. Each one is another Infinity Stone: Claude knows your whole stack. | 08 | row 4, R6-07 |
| 4w | They're MCP servers, so you stop re-explaining context. | 08 | row 4, R6-07, R6-08 |
| 4b | Ask it to fix the login-timeout ticket: it reads it, changes the code, opens the PR, and moves the ticket to In Review. | 09 | R6-10, R6-11 |
| 5a | Five: Plugins. A connector gives Claude a tool; a plugin gives it a skill set. | 10 | row 5, R6-12 |
| 5w | Commands, skills, subagents, hooks and MCP servers, packed by someone who already solved it. | 10 | row 5, R6-12 |
| 5b | One install, and your whole team runs the same setup. | 10 | R6-12 |
| 5t | Install PR review toolkit, ask for a review before the PR, and it checks test coverage, hunts silent failures, and hands you one list to fix. | 11 | R6-13, R4-23 |
| 6a | And the bonus: background subagents. | 12 | row 6, R4-26 |
| 6w | A token expires, CI goes red, a test flakes? Hand it off to a subagent, and keep your train of thought. | 12 | R6-14, R6-15 |
| 6b | Ask Claude Code to fix it in the background while you stay on the feature. | 13 | R6-14 |
| 6c | It reads the CI log, finds the expired token, renews it, reruns the tests, and reports back. | 13 | R6-14, R8-01 |
| o1 | That's the list. Save this for your next Claude session. | 14 | R6-17 |
| o2 | Send it to the friend who still pastes stack traces into chat. | 14 | R6-17 |
| o3 | Follow teach me bro for more AI content. | 14 | R6-17 |

Each beat's on-screen details are listed per slide in [coverage-v3.md](coverage-v3.md), the
slide-by-slide audit this script was rebuilt from (Altaf on storyboard v3: details were dropped).

Caption for o3: `Follow @teachmebro for more AI content.` It is the only voiced follow line. No credit line ("Made with ...") appears anywhere in the Reel, the cover or the caption.

Voiced: 212 words over 18 beats, 83.0 s of speech at 153 words a minute (Kokoro `am_michael`,
speed 0.9), 95.2 s with the breaths. Iteration 3 cut "Here are" from h2 and "use and" from 2b, gives
the follow line once, and shortens the breath before a new feature from 0.70 to 0.60 s, because the
header is born at its final size instead of landing big and docking. The length is set by the voice:
the clock (P1) and the cuts change what is on screen, not how long a line takes to say. The timings
per beat are in `vo/timeline.json`, built by `vo/build-vo.py`.

## Sound cues (iteration 3)

Light, and only where something on screen happens. Times are the beat's own; design-lead's key hits
set the exact frame, and `audio/mix.py` places them in phase 2.

| Beat | SFX | When |
|---|---|---|
| h1 | `pop` | the bubble cracks, just before "chat box." ends |
| 1a, 2a, 3a, 4a, 5a, 6a | `whoosh-short` | as the feature header is born |
| 1b, 2b, 3b | `key-press` | the press on the ask's send arrow (P7), before the working pulse |
| o1, o2 | `pop`, quiet | the Save, then the Send icon appears over the dimmed payoff |
| o3 | `click-soft` | the Follow button is pressed and flips to "Following ✓" |

No sound on the clock: it moves with the voice and would crowd it. No sparkle on the logo; the finishing touch is silent.

## What changed from v1, and why

| v1 | v2 | Why |
|---|---|---|
| "6 features" and 01 to 05 + BONUS | "five features, plus one bonus" | viewers stopped to count (round-3 blind critics) |
| Beat 1 showed no Claude action | 1b: an ask and the run > edit > rerun loop | the beat showed a window, not Claude doing anything |
| Scheduled tasks: the timeline only | "every morning at 9"; no Slack trigger | the caption's "slack mention" is not a scheduled-task trigger (04-fact-check rows 3, R4-12) |
| "renews the token" | "reads the CI log, finds what broke, reruns the tests" | the token line worried junior readers about an agent touching credentials; the calm version claims less |
| "Save it for the next time you open Claude" on an end card | Save, then Send, then Follow, icons pointing at the right-hand buttons | Altaf: the old close did not feel like Instagram. Saves and sends are what Reels reward (instagram-reels/PLAYBOOK.md §1, §7); a send line with a reason ("still uses Claude like a chat box") beats a bare "share" |
| End on the logo | End on the logo, then the bubble | a loop restarts the hook (PLAYBOOK.md §1, "design for the loop") |
| No "comment KEYWORD" | still none | it needs a DM automation, which does not exist |

## What changed from v2, and why

| v2 | v3 | Why |
|---|---|---|
| "Send it to a dev who still uses Claude like a chat box." | "Send it to the friend who still pastes stack traces into chat." | names a habit every dev has had, not a type of person, so it reads as a nudge rather than a jab (inspiration-r3 P4); one word shorter |
| "And follow teach me bro for more." on a logo card with a name | "Follow teach me bro for more AI content.", spoken once, on the final card with a pressed Follow button | Altaf's close (notes, iteration 3) |
| Save and Send each on their own outro scene | both over the last payoff, dimmed | one scene change fewer in the tail (P5) |
| "Here are five features ..." | "Five features ..." | two words fewer at the hook, same count wording |

## The voice

Kokoro-82M (open weights, Apache-2.0), run locally through `hyperframes tts` with `kokoro-onnx` in the
factory's `.venv-media`. No account, no key, no network after the first model download. Altaf's own
recorded voice can replace it later: record each beat as its own file with the same ids, and the
timeline is rebuilt from the new lengths without touching the visuals.

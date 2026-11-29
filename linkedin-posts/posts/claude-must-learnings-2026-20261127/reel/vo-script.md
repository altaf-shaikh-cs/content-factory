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

| Beat | Spoken line | On screen (the visual this line holds) | Fact rows |
|---|---|---|---|
| h1 | Claude is not a chat box. | The chat bubble with typing dots lands; the title slams in on "chat box". This line is the hook, and it is done inside 2 s | title |
| h2 | Five features, plus one bonus, to learn before 2026 ends. | The bubble's pieces become six chips: five numbered 1 to 5, the sixth tagged BONUS (not "6"), each with a preview of its payoff (P3) | rows 1 to 6 |
| 1a | One: Claude Code puts your editor, terminal and browser in one window. | Label 01 CLAUDE CODE; three panels fly in and snap into one window on "one window" | R5-10, R5-02, R5-03 |
| 1b | Ask it to fix a failing test, and it runs the test, edits the code, and runs it again. | An ask chip `Fix the failing test.` types in; the terminal shows run (fail) > edit (a diff line) > rerun (pass, a white tick), each step lighting on its verb | R6-01 (slide 02, use 2) |
| 2a | Two: Artifacts. Ask for a thing, not an answer. | Label 02 ARTIFACTS and the line on a marker | row 2, R6-01 |
| 2b | Paste a CSV of your CI builds, ask for a dashboard, and get one you can share. | The CSV types in under `Make it a dashboard`; it folds and the dashboard builds itself (tiles, line, bars), `sample data` tag on screen; a Share button lights on "share" | R6-03, R6-04, R7-01, row 2 |
| 3a | Three: Scheduled tasks. A prompt plus a trigger, running in the cloud. | Label 03 SCHEDULED TASKS and the `Preview` chip; a prompt card gets a trigger (clock) and lifts into a cloud | row 3, R4-12 |
| 3b | Schedule a PR review every morning at 9, and it's waiting at standup, even with the laptop closed. | `/schedule daily PR review at 9am` types in; the morning strip: 08:00 laptop shut, the clock reaches 09:00 on "9" and the cloud card runs, 09:30 the laptop opens on "review waiting" with a tick | R4-13, R6-06 |
| 4a | Four: Connectors plug Claude into the tools you already use. | Label 04 CONNECTORS; tool chips (GitHub, Jira, Sentry, Slack, Google Drive, Gmail) snap in one by one as the meter fills | row 4, R6-07, R6-08 |
| 4b | It reads the ticket, makes the change, opens the PR, and moves the ticket to review. | Slide 09's chain: four steps light in order on their verbs, each tagged with its tool (Jira, Claude Code, GitHub, Jira) | R6-10, R6-11 |
| 5a | Five: Plugins. A connector gives Claude a tool; a plugin gives it a skill set. | Label 05 PLUGINS; one tool chip, then a kit: Commands, Skills, Subagents, Hooks, MCP servers lock on at once | row 5, R6-01, R6-12 |
| 5b | One install, and your whole team runs the same setup. | The same kit copies onto three team seats | R6-12 |
| 6a | And the bonus: background subagents. | Label BONUS · BACKGROUND SUBAGENTS | row 6, R4-26 |
| 6b | Something breaks mid-feature? Hand it off to a subagent, and keep building. | Two lanes. "You: building the checkout feature" keeps moving; a `CI went red` card drops in and slides down into the Subagent lane on "hand it off" | R6-14, R6-15 |
| 6c | It reads the CI log, finds what broke, reruns the tests, and reports back. | The Subagent lane ticks its four steps on their verbs; "reports back" lands on its words while the top lane never stopped | R6-14, R8-01 |
| o1 | Save this for your next Claude session. | Save plays over the last payoff (6c), dimmed; no new scene, no arrow (P5) | R6-17 |
| o2 | Send it to the friend who still pastes stack traces into chat. | Send plays over the same dimmed payoff; the line names a habit, not a type of person (P4) | R6-17 |
| o3 | Follow teach me bro for more AI content. | The final card: the TeachMeBro logo and "Follow @teachmebro for more AI content"; a Follow button is pressed (a small dip), flips to "Following ✓" with a soft click; one finishing touch (design-lead's call); then the loop back to the hook | R6-17 |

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

No sound on the progress-line markers, the clock or the recap: they move with the voice and would
crowd it. No sparkle on the logo; the finishing touch is silent.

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

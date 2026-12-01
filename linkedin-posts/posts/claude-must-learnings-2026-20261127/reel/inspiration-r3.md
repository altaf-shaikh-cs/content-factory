# Reel iteration 3: inspiration picks, must-fix spec, gap check

design-lead, 2026-11-29. Altaf: "pick inspirations what goes best with us, no need to pick everything".
These are learning notes and a spec only. Nothing is rendered and the Reel is unchanged. The voice is
locked to Kokoro `am_michael` at 0.9, so every pick either adds no spoken words or trades words one
for one. Reference frames are in [inspiration-r3/](inspiration-r3/) (local PNGs, gitignored).

## The references

| # | Reference | Seen | What it is |
|---|---|---|---|
| R1 | instagram.com/p/DfWyU-MSq0m (devmonk.preetam) | fully: every frame plus the post caption | 118 s, how ChatGPT reads a 500-page PDF: RAG in 6 steps, Hinglish VO, dark 3D scene, one running example |
| R2 | instagram.com/reels/DaK3GfSJMQU (dev.gotmoney) | fully: signed-in page | 57 s talking head and an AI-editor screen recording; 2-line white captions that move to avoid the face, keyword in orange; "comment magic" CTA |
| R3 | youtube.com/shorts/yfj_XzbGcHw (Reliablesoft Academy) | fully | 48 s, Claude motion graphics with HyperFrames: result-first hook, pastel per section, karaoke captions, "tap the related video" outro |
| R4 | instagram.com/reels/DgSm2zDPdWz (nick_saraev) | fully: every frame plus the post caption | 38 s, talking head under a proof panel on grid paper, one word at a time on a blue marker, "comment MOTION"; the post caption is the whole VO, one sentence per line |
| R5 | youtube.com/shorts/CTCQa1hUqCU (Miles Holden) | fully | 13 s, no VO: a small "Drawing" input panel stays beside a large "Opus 5.5" output panel |
| R6 | youtube.com/shorts/j03DsSVIjDQ (zolth.a) | fully | 19 s, cream and serif: "✳ Claude Code" lockup fixed top-left, "STEP 01 OF 02" kicker, a ghost numeral, closes with "This video was made with it." |
| R7 | youtube.com/shorts/VSBhD5x8Kn8 (motiondesignerarun) | fully | 12 s Gemini app promo (After Effects): logo reveal, prompt bar with a pulse on send, capability tiles, a "Thinking" state, "Ask. Create. Explore." |
| R8 | instagram.com/p/DasapdCt6-A (hemantkadam.ai) | fully: signed-in page, frames measured | 71 s, "Get paid for waiting": talking head plus screen recording, **Altaf's caption-placement reference** |
| R9 | instagram.com/p/Dfr3U8ntN0w (hemantkadam.ai) | fully: signed-in page | 60 s n8n "Nod" launch: talking head bookends, real product UI in floating windows, a phrase headline per beat at the top; used as the gap check |

Already done in v2, so not proposed again: a docked feature label on the b-beat (R1, R6 kickers),
the ask pinned above its result (R5), the outro arrow pointing at Instagram's buttons (R3), the
"sample data" tag (R1's "illustrative numbers").

## Picks

| # | Pick | From | Changes | Why it fits us |
|---|---|---|---|---|
| P1 | **One running day from 3b onward.** The 09:00 clock from the morning strip stays small at the right end of the docked header and moves forward: 09:00 the PR review is waiting (3b), late morning the ticket becomes a PR (4b), afternoon the team's setup matches (5b), and later CI goes red mid-feature and the subagent takes it (6b-6c) | R1: one PDF and one question carried from the hook to the last frame | visuals of 3b, 4b, 5b, 6b, 6c; no new words | **Fixes the drag from Scheduled tasks onward.** Each beat from 3a currently resets to a new example, which reads as a list. A clock that keeps moving gives the back half a direction, and the workday is something every developer knows |
| P2 | **The bonus lifts out of the plugin kit.** On 6a the Subagents tile from 5a's kit lifts out and grows into the BONUS label | R1: objects stay in the scene and come back instead of being redrawn | 5a, the 5a to 6a transition, 6a | **Fixes "subagents appears twice."** The repeat becomes a deliberate callback ("that one, but in the background"). No words change |
| P3 | **h2 previews each payoff.** Each of the six chips carries a thumbnail of its payoff (one window, dashboard, 09:00, ticket chain, kit, two lanes); the cover can use the same fan | R3: opens on the finished outputs before any explanation | h2, cover | It proves range in the first 3 s, and a viewer who has glimpsed the 09:00 and the two lanes waits for them. That also helps hold the back half |
| P4 | **The Send line names a habit, not a type of person.** R1 asks you to send it to the friend who dumps a 500-page PDF into ChatGPT the night before an exam: specific and affectionate, so the target laughs along. Direction for content-lead: a habit every dev has had, or a positive pick ("the teammate who'd set this up first") | R1 outro | o2 words (content-lead), same length or shorter | **Fixes "the Send line may read as a jab."** Same word count, so am_michael's pacing doesn't change |
| P5 | **Save and Send play over the last payoff, dimmed, with no new scene.** Follow keeps its logo beat | R1: Follow and the send line pop over the answer frame | o1, o2 | It cuts one scene change from the tail, which is where the drag is |
| P6 | **"Made with Claude Code" on the end card**, small, under @teachmebro, not voiced | R6: "This video was made with it." | o3 end card | The Reel is its own proof for a dev audience, and it's true (built in Claude Code with HyperFrames). It needs a row in the fact check |
| P7 | **A press on the ask's send arrow, then a 0.3 s working pulse** before the result lands, on the verb | R7: send-button ripple and "Thinking" state | 1b, 2b, 3b; motion pass only, never the first build | The result reads as caused by the ask, not swapped in. It fits inside the existing breath, so it adds no time |

The caption numbering (the post caption counts bonus as 6) is a copy fix for content-lead: "five
features, plus one bonus". No reference fixes it. R4 adds a cheap idea for the same copy pass: put
the VO script in the post caption, one sentence per line, so the caption is the transcript.

**Skipped:** face cam and talking head (R2, R4, R8, R9), because we're a voice-led faceless explainer.
Comment-keyword CTAs (R2, R4), because there's no DM automation and the playbook rules them out.
Pastel per section and gradients (R3, R5, R7), because our palette is two colours with no gradient.
Captions that move to dodge the subject (R2), because Altaf wants one fixed band. R1's 3D camera and
Hinglish, because they cost a lot for little gain. R4's 1.5 s cuts, because v1 showed that fast
loses this audience. R6's serif and cream, because they're off-brand.

## Must fix (Altaf, iteration 3)

### R8 measured: the caption reference

Measured from R8's frames at 1440x2560 and scaled to 1080x1920 (about ±15 px):

| | R8 | Our v2 |
|---|---|---|
| Band | box y 1427-1517 (74.3-79.0 %), centre y 1472 (76.7 %) | text y 1316-1404 (68.5-73 %), no box |
| Type | about 56 px, regular-weight geometric sans, sentence case | Avenir Next Bold 64 px |
| Words | one line, 3-5 words, ≤ 22 characters ("Guys, these days", "Paid for Waiting That") | 2-4 words, ≤ 24 characters |
| Highlight | phrase karaoke: spoken words white, coming words grey | the spoken word on a white marker in page purple |
| Background | solid black box hugging the line, near-square corners, no stroke or shadow | none (on the page colour) |
| Horizontal | centred on the frame, box about 465 px wide for 21 characters | band x 72-940 |
| Relation to visual | sits on the visual's lower part (screen recording or chest); no empty band; between phrases there's no box at all | a reserved empty band under the scene |

### The frame layout spec (every beat, 1080x1920)

| Band | y (px) | x (px) | Holds |
|---|---|---|---|
| Instagram top UI | 0-260 | full | background only |
| **Logo** | 292-356 (64 px) | from 72 | the mark (`brand/teachmebro/teachmebro-mark.png`) on its 64 px white tile, with "TeachMeBro" in Avenir Next Bold 40 px white, 16 px gap; on every beat, still after the hook |
| Feature header | 380-444 docked (380-560 on a label beat) | 72-940 | `03 SCHEDULED TASKS` / `BONUS`, with P1's clock at the right end |
| Key visual | 470-1384 | 72-940 | the beat's visual |
| **Progress line** | centre 1400, 8 px (1396-1404); head dot 22 px (1389-1411) | 72-924 | horizontal, fills left to right, linear, white on `#6527D6`; it's also the visual's floor |
| **Captions** | box 1424-1512, centre 1468 (76.5 %) | centred on 540, box ≤ 760 wide (x 160-920) | R8's band. 56 px Avenir Next Demi Bold on an 88 px box; 3-5 words, ≤ 24 characters, one line |
| Instagram bottom UI | 1530-1920 | full | background only |

1. **Caption placement: best shown by R8.** Move from 1316-1404 down to R8's band (box 1424-1512,
   centre 76.5 % against R8's 76.7 %). Put the words on a solid box in our dark frame colour
   `#2E1065` (R8's black, in our palette), with 8 px radius, 12/24 px padding, and no stroke. Spoken
   words are white and coming words are `#A27CF3`, phrase karaoke like R8. That replaces the white
   marker, so playbook §12 Captions changes. The box exists only while a phrase is spoken. We keep
   Demi Bold rather than R8's regular weight, because 56 px is 18.7 px on a 360 px phone. The box
   tops out at 920 px, clear of the right rail. The coming-word colour has to pass
   `design-contrast.py` against `#2E1065`.
2. **Progress line, horizontal, at y 1400.** It runs x 72-924, between the visual and the captions,
   as the visual's floor. That keeps it off the top (the logo is there), clear of the rail, and inside
   both the 4:5 and the 3:4 crops. Optional: five small ticks at item starts and a diamond at the
   bonus, so the line counts 5 + 1. **No reference draws one; R1's step dots are the closest.**
   `components/progress-line.js` needs an orientation option, and playbook §12's position row gets
   rewritten.
3. **Proper Reel format: best shown by R5, with R8's band as the depth limit.** Export at exactly
   1080x1920, 9:16, 30 fps (R1, R4, R9 upload at 720 or 1080 wide; ours stays 1080x1920). Every word
   and key visual goes inside x 72-940, y 292-1512, which sits under the top UI, left of the rail and
   above the bottom overlay. The cover keeps words inside y 300-1620 for the 3:4 grid. `probe.mjs`
   should assert these bands on every beat. R5 is the model: one fixed frame for the whole video,
   with nothing near an edge.
4. **Logo at the top, every beat: best shown by R6.** R6 uses a small horizontal mark-plus-name
   lockup top-left, in the same place on every slide. Build that from the mark and set type: the
   `teachmebro-logo-wordmark.png` file is a square stacked lockup (figure over "TEACH ME BRO"), and at
   64 px its type is unreadable. At y 292 it clears the top UI and sits inside the feed's 4:5 crop
   (which starts at 285).

## Gap check (R9 against reel-v2)

- **(a) Take:** one real product moment. R9 shows the real UI in a floating window with a small
  "FOOTAGE: …" source line. For a dev audience, one real Claude Code terminal in 1b, captured by us,
  would earn more trust than another redrawn panel. Also take R9's headlines, which state the
  payoff ("It remembers", "Pick any model."), not only the feature name.
- **(b) Gaps:** every screen in v2 is redrawn, with no real UI anywhere. And v2 stacks three text
  layers on a b-beat (header, ask chip, captions) where R9 runs one.
- **(c) Could cut:** the separate big-label state that then docks (y 300-560 then 380-444). R9's
  header is born at its final size with the visual already in place, which saves about 0.5 s per item
  and a layout jump. Also the tail: R8 and R9 spend no screen time on CTAs. With P5, trim the outro to
  one voiced ask plus Follow, about 3-4 s shorter.

## Reference frames

| File | Shows |
|---|---|
| `inspiration-r3/ref8-hemantkadam-08s-caption-box-full-frame.png` | R8's full frame: the caption box at 76.7 %, over the visual, under a top title card |
| `inspiration-r3/ref8-hemantkadam-11s-caption-closeup.png` | R8's caption close-up: weight, box, padding, one line |
| `inspiration-r3/ref6-zolth-09s-brand-lockup-top-left.png` | the small horizontal lockup top-left, plus the step kicker (Must fix 4) |
| `inspiration-r3/ref3-reliablesoft-04s-result-first-hook.png` | the result-first hook (P3) |
| `inspiration-r3/ref1-devmonk-116s-send-follow-over-payoff.png` | Follow and the habit-named send line over the payoff (P4, P5) |
| `inspiration-r3/ref9-hemantkadam-25s-headline-over-real-ui.png` | R9's payoff headline over real product UI (gap check) |

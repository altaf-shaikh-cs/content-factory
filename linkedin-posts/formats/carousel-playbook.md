# Carousel playbook

How a TeachMeBro carousel is planned, written, drawn and packed, so Altaf's first look starts at
round-6 quality. The Strategist reads it before planning a carousel, and the Image Designer and
design-lead read it before building a slide. If it disagrees with `linkedin-posts/CLAUDE.md`
§ Carousels, CLAUDE.md wins and this file gets fixed.

**Worked example:** `posts/claude-must-learnings-2026-20261127/`, locked 2026-11-28 after six rounds:
`refine-loop.md` (every verdict), `exports/round-6/`, `deck-r6.py`, `teachmebro-theme.md`, `ready/`.

## 1. When a post is a carousel

- **A collection is a carousel.** Any "save this" post, listicle, "N things to learn", toolkit,
  roundup, step-by-step or checklist: a designed cover, then one item per slide (or per slide pair).
- **A list squeezed into one text-heavy image is rejected.** Round 1 shipped a cheat-sheet image
  and Altaf turned it down outright ("Just putting it in text, no one does like that.").
- **Altaf's format call beats the tracker.** The tracker holds a single carousel, which is too few
  to judge the format by. When he names a format, build that one. Don't argue back with numbers.
- Not a carousel: a single reframe, a story with one moment, a joke. Those are text, or text and
  one image (growth-agent skill, Format Selection).

## 2. Slide structures by post type

Every structure opens on a cover and ends on a close (§7). Pick by the idea's shape, not slide count.

| Post type | Arc | Notes |
|---|---|---|
| **Feature collection** (the worked example) | cover → for each item a LEARN slide then a TRY IT slide → close | 6 items made 14 slides. Group the pair in the progress bar so the reader feels 6 steps, not 14 |
| **How-to** | cover (the end state) → what you will have at the end → one step per slide, each showing its result → the usual mistake → the checklist → close | The checklist is the slide people save, so make it complete enough to stand alone |
| **Before / after** | cover naming both sides → one workflow per slide, before above and after below in the same frame → the rule behind it → close | Keep the before in muted type and the after in white, at the same layout every time |
| **Myth vs fact** | cover → one myth per slide: the myth struck through, the fact, one line of proof → close | The proof is a fact-check row, never a number you can't source |
| **Tool stack** | cover → the stack on one map (slide 2, the slide people save) → one tool per slide: its job, the payoff, when not to use it → close | Tool names are plain wordmarks (§9) |
| **Comparison** | cover → the dimensions side by side → "pick A when…, pick B when…" → close | End on a choice that depends on the reader's situation, never on a single winner |

Saveable content goes early: in a collection the cover is the index; elsewhere the map or checklist is slide 2.

## 3. The cover

The cover is there to stop the scroll and to tell the reader the post is a collection worth
keeping. It does not explain anything.

**Locked example:** `CLAUDE IS / NOT A / CHAT BOX.` in display caps on three lines, with the
last words in white on the purple speech bubble, all on the tint surface. Under it: "6 features
every developer should learn before 2026 ends." A white card band lists the items in 2 columns x 3 rows, numbers in teal Space Grotesk,
01 to 05 then "+1 Background subagents". Top left: a bookmark glyph and "SAVE FOR LATER" in tracked
caps; top right: "2026 EDITION" on the tint pill. The cover carries the footer and `1 / N`.
`cover()` is capped at 6 items with the "+1" hard-coded for the 6th; a 7th item means editing it.

Title patterns that stop the scroll and get saved:
- **The reframe:** "<Tool> is not a <smaller thing>." It flatters the reader who already suspects it.
- **Count + audience + deadline:** "6 features every developer should learn before 2026 ends."
  The count tells them how deep it goes, and the deadline gives them a reason to act now.
- **The ladder:** bad / good / great, or levels 1 to 4. Promises a progression.
- **The outcome,** only when it's true: a result Altaf saw himself, with a number that has a source.

Rules: the cover's count equals the deck's items (5 + 1 bonus = "6"), every item listed. Display
type is the picture; a cover that reads as a contents page is the round-1 failure dressed up. No
question as the title, nothing ad-like, no gradient or glow (the default AI look).

## 4. The LEARN slide

What the reader takes in at a glance, then comes back to find again.

- **Word budget: about 50 words of prose.** That covers the one line, the what, the why and any
  detail after a use's bold lead. Names, tags, chip labels, tile labels and icons don't count.
  Round 5 slides ran 63 to 100 words and Altaf said nobody would spend minutes on them. Round 6
  cut them to 23 to 50 words.
- **The examples carry the slide.** Draw them as chips or tiles (icon + 1 to 4 words), not as
  sentences. 04 Artifacts: 7 tiles (Diagram, Dashboard, Regex tester, JSON diff, Cron previewer,
  Page mock, App that calls Claude). 08 Connectors: 7 tool chips, each with its payoff ("Sentry:
  reads the error").
- **The one line says it boldly**, in Altaf's own voice when it's his experience: "It replaced my
  editor. I moved my day into it." Put the key words on the white marker box, once per slide.
- **No status lines the reader can't use:** "Formerly routines, now a research preview" was cut
  in favour of a small Preview chip. Space freed goes to bigger type, never to more words.

## 5. The TRY IT slide

It shows the payoff and the pain it removes. **It never shows setup:** no install line, no
`cd && tool`, no config or agent file, no worktree. When the tool does the work, a command on the
slide reads like homework (round 4). The one exception is a single slash command that *is* the ask
(07's `/schedule daily PR review at 9am`). End most TRY IT slides on a slim before/after line.

| Pattern | Use it when | Round-6 example |
|---|---|---|
| **Just ask + the result** | the tool makes a thing | 05: "Here's a CSV of 90 days of CI builds… Make it a dashboard", then a redrawn dashboard (KPI tiles, trend, slowest branches), labelled sample data |
| **A chain across tools** | one ask touches several tools | 09: "Fix the login-timeout ticket." → reads the ticket (Jira) → changes the code (Claude Code) → opens the PR (GitHub) → moves the ticket to In Review (Jira) |
| **Before / after line** | the gain is effort not spent | 11: Before: "your own checklist, prompted every time, rebuilt by each teammate." After: "installed once, shared with the team." |
| **Two-lane focus timeline** | the gain is staying on task | 13: your lane keeps "Building the checkout feature…"; "CI went red: auth token expired" drops into a background lane that reads the log, renews the token, reruns the tests and reports back |
| **Morning timeline** | the gain is work done while you're away | 07: 08:00 laptop closed · 09:00 the PR review runs in the cloud · 09:30 standup, the review is waiting |

One pattern per slide. Name a real thing (one plugin, one ticket) over a category. A footnote
("Set write tools to Needs approval") gets one small line.

## 6. The value test

Read each slide as a developer whose day looks like Altaf's: **can I connect this to my own day
tomorrow?** "That's interesting" means information, and information doesn't get saved (round 4).
Fixes that worked: a superpower that removes a named pain (re-explaining context, pasting tickets,
losing the thread) instead of a feature list; the moment the reader gets something back instead
of an edge-case gotcha; one concrete scene (a red CI run mid-feature, the review ready by standup)
instead of a generic use.

## 7. The visual system (TeachMeBro)

One system across every carousel, so the account reads as one author. The working copy is the
theme dicts in the newest deck script. `teachmebro-theme.md` holds the reasons and the contrast.

**The look.** Light, on two surfaces. **The surface rule:** the cover, every section opener (each
item's LEARN slide, the bonus included) and the close sit on a light purple tint; every slide inside
a section (TRY IT, a result) sits on white. The template applies it by role (`tint_surface`), so the
feed alternates from slide 2 and no three slides in a row share a colour. Near-black type, greys, and the logo purple
only as an accent. **No full purple or bold colour fill behind content.** No gradient, no glow, no
grid, no background shapes.

| Role | `logo` (LinkedIn, default) |
|---|---|
| Page: cover, section opener (LEARN), close | tint `#F1EDFD` |
| Page: TRY IT, result | white `#FFFFFF` |
| Cards, the cover band | `#F6F3FE` on white, `#FFFFFF` on the tint; 2px edge `#E2DBF5` / `#DAD2F0` |
| UI frames | white, 2px edge `#E2DBF5`, title bar `#F3F0FB` |
| Reading type | text `#1B1630` |
| Quiet type (handle, captions, BEFORE, frame labels) | grey `#5C5675` |
| Accent: the bubble, key words, numbers, section rules, the "Why you care" bar, bars, labels on cards, buttons | purple `#2900B5` |
| Key-word marker, tag pill, this slide's half of the split pill | pale tint `#E9E4FF` (on the tint surface `#DED6FF`), purple type |
| Index numbers: cover band, BONUS | teal `#0B6B63` |
| A result: ticks, Active, the winning row | green `#1D7A3D`, tint `#E3F3E6`; meter cells `#CDEBD3` with a 2px green edge |
| Progress current / read / unread | `#1B1630` / `#2900B5` / `#E1DBF2` |

Purple plus at most one meaning colour per slide. Meters, progress cells and chips use a meaning
colour's tint with a 2px edge; chips are white with the line edge, hand-off arrows purple, done ticks
green. The speech bubble, white type on purple, is the only solid fill. The `classic` theme (`DECK_THEME=classic`) is the Instagram image pack and
keeps its own palette and faces. Values, contrast and reasons: `teachmebro-theme.md`.

**Type** (Homebrew casks `font-space-grotesk`, `font-inter`, `font-jetbrains-mono`): Space Grotesk 700
for names, display and numbers, Inter 400 for prose and 600 for leads and labels, JetBrains Mono 500
for anything typed or shown as code. Section labels are tracked Inter 600 caps with a 3 px purple
rule out to the margin. "Why you care:" hangs on a 6 px purple bar. Use numbers 01 to 04 are Space
Grotesk in purple. Inline code is JetBrains Mono on a small tint chip.

**Grid and the name.** 1080x1350, 80 px margin, no background grid. LEARN sets the name as the
poster (96 px) **in the same place every time**; TRY IT repeats it as a 68 px running head; an
all-picture slide (03) puts a keyed headline in that slot.

**Numbering and progress.** A segmented bar at the top, one segment per slide: the current one in
text colour, read ones purple, future ones the line colour. Read and current must be different
colours. The cover stands alone; each LEARN/TRY pair sits closer together (6 px) than groups do
(18 px). Top right of every feature slide is a LEARN | TRY IT split pill with a line edge, this
slide's half on the pale tint in purple, the other half grey. The tag (FEATURE 01 to 05 on the pale
tint; BONUS white with a line edge, in teal) can carry an outlined status chip, like "Preview".

**Footer.** A line-colour rule, "Altaf Shaikh @teachmebro" (handle grey), `n / N` in Space Grotesk
44, a swipe arrow. On the close: SAVE IT plus a bookmark replace the arrow, `14 / 14` stays.

**The close** reuses the cover's bubble, so the deck opens and closes on one shape: kicker "THAT'S
THE LIST" in purple over a purple rule, `SAVE IT. / SHARE IT.` in Space Grotesk, `FOLLOW FOR MORE.`
in the bubble, three rows with bare 40px purple icons (Save / Share / Follow @teachmebro), the footer
bookmark as a purple outline, then the logo mark on its white tile
with clear space, name and handle beside it. Rows invite, never dig ("Share with a dev on your team.").

**UI frames** are redrawn white with a line edge, never screenshots; window dots only outlined in
grey (03), never coloured. No robot or brain glyphs, no third-party logos, sample data labelled.

**Phone-size floors** (canvas px ÷ 3 = px on a 360 px phone):

| Text | Canvas | Phone |
|---|---|---|
| LEARN prose | 39 px or more (round 6: 41) | 13 px or more |
| The one line | a step above the body (round 6: 49, can drop to 40) | 13 to 16 px |
| TRY IT body | 32 px | about 11 px, the minimum, not a goal |
| Before/after line, result cards | 28 to 29 px | about 9.5 px, one or two lines only |
| Mono in a frame | 30 px | 10 px |
| Footnotes | 27 px | 9 px, one line at most |
| Furniture inside a drawn window (axes, tabs, pills) | 15 to 26 px | a picture, not reading text: anything the reader must read goes in a legend at the floors above |

Contrast is 4.5:1 or better on every text pair (lowest locked: 4.67, green on its tint). Judge renders on a 360 px sheet.

## 8. Platform specs

| | LinkedIn | Instagram |
|---|---|---|
| Upload | one PDF document (Start a post > Add a document) | separate images, in order |
| Size | 1080x1350 pages, 4:5 | 1080x1350 PNG, 4:5. The first image sets the ratio for all of them, so tap expand in the picker |
| Build | `builder/post.mjs build <post folder> --as carousel`; for LEARN / TRY IT pairs, `DECK_OUT=exports/round-N python3 deck.py` | `DECK_THEME=classic DECK_OUT=exports/round-N-classic`, copied as is into `ready/instagram/` |
| Title | name the PDF with the post title in plain words (`Claude is not a chat box - 6 features to learn before 2026 ends.pdf`) and type the same title when LinkedIn asks for it. It shows on the post | none |
| Safe zone | the whole page | the profile grid crops a 4:5 post to 3:4, so the cover's critical content stays inside the centre 1012 px (x 34 to 1046) |
| Alt text | slide 1, in POSTING.md | slide 1 at least, per image under Advanced settings > Accessibility |

**Captions are not the same text.** On LinkedIn the caption makes the whole argument on its own
(most readers never swipe): the hook, an optional real moment, one line per item matching its
slide, Save and Share, and 3 to 5 CamelCase hashtags. On Instagram it's short: the hook, "Swipe:
each one shows what it does, then shows it working", Save / Send / Follow @teachmebro, and 3 to 5
niche lowercase hashtags. Neither caption restates the slides word for word.

The locked pack posts 14 slides on Instagram. Check the current slide cap at posting time, because
the reference pages quote caps that have since changed.

## 9. Facts

- **Every post has a fact-check file** (`04-fact-check.md`) with one row per claim: verdict
  (confirmed / reworded / flagged), what the slide says instead, and a public source. Each round adds
  its own rows (R4-xx, R5-xx…). The image ships with 0 open flags.
- **Products go by the name their maker uses now:** "scheduled tasks", not the old "routines";
  "background subagents", not "nested sessions". Get the surface right too: "Just ask Claude Code"
  where only a Claude Code session can do it.
- **No invented stats.** If a number can't be traced to a primary source, it stays out (the
  popular "23 minutes" interruption cost failed that test). A sample morning or a sample dashboard
  is labelled as a sample.
- **Don't oversell:** "one screen" stayed "the same app" until the docs showed side-by-side panes.
  A first-person claim ("It replaced my editor") is Altaf's to make, and it's recorded as his.
- **Brand names are plain wordmarks** with neutral icons, no logos or look-alikes; a franchise nod
  gets original art only (08's power meter). Name a connector or plugin only where the official
  directory lists it, with actions you checked.

## 10. Round-1 checklist (run it before Altaf sees anything)

Every line here is something he caught in rounds 1 to 6.

- [ ] Collection → carousel, and the board in `<post>/inspiration/` was read before any slide was drawn
- [ ] Theme, layout, UI frames and copy read as one system, in the TeachMeBro palette for the platform
- [ ] The cover count matches the deck, every item is listed, and no feature numbers sit where slide numbers belong
- [ ] Every LEARN slide is at 50 words of prose or fewer, with the examples drawn as chips or tiles
- [ ] Every slide teaches something: what it is, why it matters, concrete uses, a way to try it. No teaser-and-two-bullets
- [ ] No TRY IT shows an install, a `cd`, a config file, an agent file or a worktree
- [ ] Every TRY IT names a real thing (one plugin, one ticket) and shows the payoff, ideally with a before/after
- [ ] No status or gotcha line the reader can't act on ("formerly X", "research preview" in prose)
- [ ] The value test passes on every slide (§6)
- [ ] Jargon is defined or cut (MCP, hooks, "own context"). Counts in copy match what is drawn ("a kit", not "Six" above five lines)
- [ ] A metaphor the slide never develops gets cut, or the slide is built around it
- [ ] Type floors hold on a 360 px sheet, and contrast is 4.5:1 or better
- [ ] Frames are sized to their content (no empty bands), initials and icons aren't duplicated or misread, and marker boxes don't touch neighbouring words
- [ ] The close slide is there with the logo, and no row reads as a dig at the reader
- [ ] The fact-check file has 0 open flags, there are no invented stats, and product names are the makers' current names
- [ ] No emoji, no em dash, no company or internal tool name, no third-party logo
- [ ] The caption is written for the carousel (not reused from a text draft), and any real-moment line is marked optional
- [ ] Both packs are built: LinkedIn PDF with its title, Instagram PNGs in `classic` with the centre-1012 cover check

## 11. The build tool: the shared builder, or deck-r6.py

**The shared builder is the default** ([`../builder/README.md`](../builder/README.md)). It draws each slide from the
argument, runs the first-glance check and writes the PDF. It has no LEARN / TRY IT furniture (the split pill, the grouped
progress bar) and no `classic` Instagram theme.

**Use `deck-r6.py` when every item needs a LEARN and a TRY IT slide**, or the same deck also goes to Instagram as
images. The steps below are for that case only.

1. Copy `deck-r6.py` from the worked example into the new post folder as `deck.py`. Keep
   `TEACHMEBRO`, `TEACHMEBRO_TINT` and `CLASSIC` unchanged: they are the account's palette.
2. Replace the copy: `TITLE`, `SUB`, `SAVE_CUE`, `EDITION`, `COVER_ITEMS`, `ASK`, `CLOSE`, the
   `FEATURES` list, the SVG titles hard-coded in `cover()` and `close()`, and the PDF name in
   `main()`.
3. **The `FEATURES` model.** Each item: `slug`, `tag`, `name`, then LEARN fields `line`, `what`,
   `why` and one example form (`uses`, `tiles`, `chips`, or a device `power` / `loadout` /
   `handoff`, which routes LEARN to `learn_device`). The TRY IT side takes one of three:
   `try_`, a list of tuples (`("ask", label, message, result)`, `("click", text)`, `("note", text)`,
   `("device", result)`, `("bundle", label, items)`), with an optional `tip`, `morning` or `status`;
   `flow` (keys such as `ask`, `chain`, `plugin`, `does`, `main`, `pop`, `lane`, `done`,
   `before`, `after`, `foot`); or `screen`, which draws the one-window slide.
4. Copy markup: `**lead**` sets bold, `` `code` `` sets mono, `" > "` draws a chevron. `[words]`
   puts words on the marker box **only** in `line` and the one-window `headline` (one run, two lines
   at most); anywhere else the brackets print as typed.
5. `N` follows from the list (cover + 2 per item + close). The progress bar and footer renumber
   themselves. Devices drawn for this post (`r_dashboard`, `power_block`, `loadout_block`, the window)
   are patterns, not fixtures. Reuse the ones that fit and replace the rest, in the same frame style.
6. **Trim `LEARN_PRESETS` to `(41, 40, 39)`.** The script tries the largest LEARN preset first,
   but as shipped it keeps falling through to 36 (12 px on a phone) and only stops when 36 fails,
   so a build can pass below §7's floor. Trimmed, any overflow stops the build: cut copy or split
   the slide.
7. Run `DECK_OUT=exports/round-N python3 deck.py` (LinkedIn), then
   `DECK_THEME=classic DECK_OUT=exports/round-N-classic python3 deck.py` (Instagram). `DECK_OUT` is
   required and a non-empty folder under `exports/` is refused, so a published export is never
   overwritten. It needs ImageMagick (`magick`), `rsvg-convert` and the fonts in §7. Text widths are
   cached in `$TMPDIR/deck-r6-measure-<theme>.json`.
8. Render, look at every PNG on a 360 px sheet, run the §10 checklist, then hand the PNGs to
   design-lead for critique. Only then does Altaf see round 1.

## 12. Reels: the carousel as a voiced Reel

**Base v1 (2026-11-30).** This section is the single source for making an Instagram Reel from a
carousel, from zero to the quality of the approved worked example
(`posts/claude-must-learnings-2026-20261127/reel/`, `exports/reel-v3b.mp4`: 29 beats, 178 s, Altaf
"Ready to post"). Later iterations refine this flow; they don't restart it. Skills point here and
never copy it.

### The flow, in order

1. **Coverage audit.** Write `reel/coverage-<v>.md` before the script, one table per slide. Each table
   lists every detail the slide carries (use, example, chip, icon, payoff line, LEARN point, TRY IT
   payoff) and the beat that carries it. Every detail goes into the Reel. It goes on screen, and it is
   voiced where it carries meaning. The only exception is a row with a written reason. Add or extend
   beats rather than drop a detail. Lists go on screen, and only their point is voiced, so the Reel
   stays under Instagram's 3-minute limit. v3's first storyboard covered 32 of 112 details fully, and
   Altaf rejected it ("you have skipped it").
2. **Reference learning.** Watch YouTube references through the lab's `/watch` (transcript plus frame
   sheets). Open Instagram references in the built-in browser with Altaf signed in, and watch each
   one through, frame by frame. Keep only the picks that fit us, each with what it changes and why,
   in `reel/inspiration-<v>.md`. Measure positions from frames (v3's caption band came from IG
   DasapdCt6-A). Learning changes nothing in the Reel until Altaf has seen the picks.
3. **Script and voice.** Write `reel/vo-script.md` and `vo/lines.json`, then run `vo/build-vo.py` to
   get `vo/timeline.json` (Voiceover below). Every new line maps to a `04-fact-check.md` row, and the
   fact-check gate applies.
4. **One-beat pilot.** Render one beat in 2-3 variants (`pilot.sh`, one sheet). Pick one, and make it
   the components' default.
5. **Storyboard review gate.** `node reel/storyboard-review.mjs` builds `storyboard-<v>.html`: one still
   per beat at its key hit (two where a beat changes state), taken from the real composition. Each
   still has the safe-zone bands drawn over it, a cue table (VO, caption, SFX, time), and Approve /
   Reject / Notes that save `review-<v>.json`. It also builds the timeline sheet. Use `--serve` to
   serve it on :4173. Altaf reviews it, and his notes are applied and rebuilt in place. Nothing
   renders in full before he says so.
6. **Render once.** Make the bed at least as long as the Reel (`synth_audio.py bgm --duration`), run
   `node audio/cues.mjs`, then `audio/mix.py`, then `V=<v> bash reel/render.sh`.
7. **Check.** `render.sh` runs the probe (bands, overlaps, the 36 px floor, every exit; it stops the
   render on a failure), ffprobe and ebur128 (target -14 LUFS), and adds a row to
   `renders/render-log.tsv` (version, length, render seconds, date, guess). Look at a few frames
   before saying it's done.
8. **Posting pack.** Copy the approved render and its cover into `ready/instagram/` under clear names.
   These copies are gitignored; the tracked file stays in `reel/exports/`. Add the final `caption.md`,
   and the Reel steps in `ready/POSTING.md`: upload as a Reel, set the cover, check the 3:4 grid crop,
   paste the caption, and the music note. Altaf posts it himself; nothing is ever posted from here.

### Gates

- **Fact-check gate.** Every spoken or shown claim maps to a `04-fact-check.md` row checked against
  public docs. A feature is never given an undocumented trigger or ability. If Altaf's own wording
  claims one, it is flagged back to him with the documented options, never shipped. The case: "PR
  review runs on a Slack mention". Scheduled tasks fire on a schedule, an API call or a GitHub event,
  so the Reel says "every morning at 9".
- **Storyboard gate.** Altaf approves the storyboard before the full render. A review render he asks
  for is not approval.
- **No credit line, ever.** "Made with Claude Code" or anything like it never appears in the Reel, the
  cover or the caption.

### Altaf's taste rules

- **Payoff over setup.** Show what the reader gets (a dashboard, a review waiting at standup), not
  install steps or commands the tool runs for you.
- **Glanceable.** Chips, tiles, meters and lanes, not paragraphs. If a line won't fit, it gets shorter;
  the type never gets smaller.
- **He decides the format.** Past numbers inform the call; they never overrule his.
- **Length follows the idea, and nothing is rushed.** The limit is 3 minutes
  (`instagram-reels/PLAYBOOK.md` §1); a 178 s Reel was approved. Each beat holds until its line
  finishes, and a detail on screen for under about 2 s gets moved, not squeezed.
- **Simpler wins.** If something only adds a thing to read (v3's progress line), it comes out.

### Toolkit (paths relative to the worked example's `reel/`)

| Path | What it does |
|---|---|
| `coverage-<v>.md` | the slide-by-slide audit: the input to the script |
| `vo/lines.json`, `vo/build-vo.py` | voices each changed line with Kokoro, gets whisper word timings, writes `vo/timeline.json` |
| `vo-script.md` | the script, each beat mapped to its slide and fact rows, plus the sound cues |
| `capture/` (`ansi2html.py`, `README.md`) | the one real Claude Code screen, captured with `tmux capture-pane -e` from a demo repo with user settings skipped |
| `prep.sh` | builds the generated assets (`assets/timeline.js`, the capture, the logo) from tracked sources |
| `index.html` | the HyperFrames composition (WAAPI, paused, timeline-driven). It exposes `REEL_CUES`, `REEL_BANDS` and `REEL_CAPTIONS` |
| `components/word-captions.js` | the phrase-karaoke caption box, with `holdOut` and `skip` |
| `components/progress-line.js`, `.css` | the optional horizontal line with markers and a recap; off by default |
| `cover.html` | the cover still, safe for the 3:4 crop |
| `pilot.sh` | one beat in 2-3 variants, one sheet (`hyperframes compare`) |
| `storyboard-review.mjs` | the storyboard page, `review-<v>.json`, and `exports/timeline-sheet-<v>.png`; `--serve` serves it on :4173 |
| `shots.mjs`, `frames.sh` | stills straight from the composition, or key-hit grabs from a render, at 360 px |
| `probe.mjs` | the band, overlap, floor and exit checks; `render.sh` stops on a failure |
| `audio/cues.mjs` -> `audio/cues.json` | the SFX times, read from the composition's own cues |
| `audio/mix.py` | voice, a ducked bed and the SFX, with two-pass loudnorm to -14 LUFS / -1 dBTP |
| `.claude/skills/remotion-video/scripts/synth_audio.py bgm` | the original music bed, with no third-party rights (factory root) |
| `render.sh` | runs prep, lint, probe, render, mux, the cover, ffprobe, loudness and the render-log row |
| `audio-credits.md` | every sound, with its source and licence |

**Next refinements (not done):** move the toolkit into one shared reel kit instead of a copy per post;
measure reference style profiles; align music downbeats; write a delivery report; add a toolchain
health check.

### Defaults (locked by Altaf in v3)

**Pacing rule.** One spoken sentence is one visual beat. The screen changes only when a new sentence
starts and holds until it ends, plus a breath (0.45 s, or 0.6 s before a new item). Every key hit lands
on its word (a panel snaps on "window", the clock reaches 09:00 on "9"). An item's header is born at its
final size with the visual already in place; no big label that then docks. v1 gave each payoff about
2.5 s and lost viewers. The length is the voice's: cut words, not holds.

**The frame (1080x1920, every beat).** Nothing that matters at y 0-260 (Instagram's top UI), below
y 1530 (its bottom UI) or past x 940 (the right-rail buttons).

| Band | y | Holds |
|---|---|---|
| Logo | 292-356, from x 72 | the mark on its 64 px white tile plus "TeachMeBro" in set type, on every beat; never scales |
| Header | 380-444 | the item number and name, born in place |
| Visual | 470-1400, x 98-914 | the beat's scene; inset 26 px so the punch-in still lands inside x 72-940 |
| Captions | 1424-1512 | below |

**One text layer per b-beat.** Header plus captions is the most a b-beat stacks; an ask chip over a
visual that already says it is cut. A word shown as a title or label is not captioned again
(`holdOut` in `word-captions.js`); a beat whose whole line is on screen has no caption.

**Draw what HTML motion draws well.** Chips, meters, clocks, counters and lanes. Detailed app UI
becomes chips, or the one real capture: a Claude Code session run and captured locally
(`tmux capture-pane -e`, user settings skipped so no plugin or path enters the frame), framed by a
camera on the lines the verbs name. Never a redrawn screen. One running example can carry the back
half (v3: a 09:00 clock moves through one workday), so the items read as a story, not a list.

**Punch-in.** On a beat's key word the scene layer alone scales 1.00 to 1.06 over 6 frames
(ease-out-cubic) and releases over its last 6. The logo, header, line and captions never scale.

**Exits.** Every element belongs to one beat (`data-own`) and is gone one frame after that beat ends.

**Voiceover.** Write `reel/vo-script.md` in Altaf's voice: hook done in 2 s, items counted the way the
carousel counts them ("five features, plus one bonus", never "6" over a 5 + 1 list), 140-160 words a
minute. Voice it with Kokoro-82M (open weights, local) through `hyperframes tts`: `uv venv .venv-media
--python 3.12` then `uv pip install --python .venv-media/bin/python kokoro-onnx soundfile numpy` at the
factory root. Lines go in `vo/lines.json`; `python3 vo/build-vo.py` voices each beat, gets whisper word
timings (`hyperframes transcribe`), aligns them to the script's own words and writes `vo/timeline.json`.
Default voice `am_michael` at speed 0.9. Altaf's own recording replaces any beat's wav; the timeline
follows. No paid or keyed TTS; that is an account Altaf makes himself.

**Captions.** `components/word-captions.js`, placed like Altaf's reference (IG DasapdCt6-A): one line
of 3-5 words, at most 24 characters, broken at phrases, in a `#2E1065` box that hugs the phrase,
centred on x 540, y 1424-1512, 8 px radius, no stroke. Avenir Next Demi Bold 56 px (53 px at 24
characters). Phrase karaoke: spoken words white, coming words `#A27CF3` (4.87:1 on the box). No box
between phrases. The words are `timeline.json`'s, verbatim. Spoken and shown can differ only in how a name is written (`teach me
bro` / `@teachmebro`).

**Music and SFX.** A bed 20 dB under the voice while anyone speaks, 11 dB under at the hook, 7 dB under
after the last line, 0.3 s ramps, gaps under 1.2 s kept ducked. SFX about 16 dB under the voice: a soft
whoosh as each item's header is born, a key press on each ask's send arrow, a quiet pop on Save and
Send, one soft click on the Follow press. Nothing on the clock. Two-pass loudnorm to -14 LUFS,
-1 dBTP (`audio/mix.py`). Music is either the factory's own synth (`synth_audio.py bgm`) or a track
with a clean licence; every layer goes in `reel/audio-credits.md` with its source URL and licence.

**Progress line: optional, off by default for an explainer Reel.** Simpler wins: the voice already
counts the items, and a line with markers and a recap is one more thing to read (Altaf, v3
storyboard). `components/progress-line.js` + `.css` stay for a Reel that needs one (a long tutorial,
a countdown): horizontal at y 1400, x 72-924, filling left to right, icon markers at each item and a
recap strip on the end card. Wire it in only when the brief asks for it.

**Outro (Instagram).** No new scene for the asks: Save and Send play over the last payoff, dimmed.
1. **Save** with a reason: "Save this for your next Claude session."
2. **Send** naming a habit, not a type of person: "Send it to the friend who still pastes stack traces
   into chat."
3. **Follow**, spoken once, on the final card: the logo and "Follow @teachmebro for more AI content".
   A Follow button is pressed (a small dip), flips to "Following ✓" with a soft click; one quiet
   finishing touch (v3: the logo settles with a soft glow).
While the follow card is on screen, the top-band logo fades out (0.3 s as the card opens) and stays
hidden, so the logo is never doubled. The Reel ends on the follow card, held to the last frame: the
close never brings back the hook's visual (Altaf, v3: the loop-back bubble read as a stray frame).
No arrows, pointers or drawn Instagram buttons. No credit line ("Made with ...") anywhere: the Reel,
the cover or the caption. Never "comment KEYWORD": the ask is the send
(`instagram-reels/PLAYBOOK.md` §7).

**Specs.** 1080x1920, 30 fps, H.264 High yuv420p, AAC 48 kHz, `+faststart`; words inside the frame
bands above; the cover is a separate still with every word inside y 300-1620 (the 3:4 grid crop).
`bash reel/render.sh` rebuilds it end to end (HyperFrames on its WAAPI clock, `probe.mjs --beats` checks the
bands, overlaps, the 36 px floor and every exit, and stops the render on a failure).

**Running it off this Mac.** The faces are macOS system fonts (Futura Condensed ExtraBold, Avenir
Next, Menlo) and Apple's licence does not allow vendoring them, so a cloud run swaps them silently.
Render on a Mac, or replace them with open faces first (for example League Gothic or Oswald for the
display face, Inter for the body, JetBrains Mono for code) and re-run the probe. The other tools are
npm and PyPI installs: the hyperframes CLI (npx), `.venv-media` above, ffmpeg.

**Sources:** the worked example's `refine-loop.md` and `inspiration/` (27 carousels, local only);
`linkedin-posts/CLAUDE.md` § Carousels; Photofy (2026-09-10) and WaveGen (2026-10-09) carousel
articles, used for structures only, their engagement figures unchecked and unused.

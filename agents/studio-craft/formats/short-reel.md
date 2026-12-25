<!-- GENERATED, read-only. Source: ai-cue-graph-studio/formats/short-reel.md at commit fbf74a1.
     Change the studio's file, then run: python3 scripts/studio-craft.py
     Links to files outside this folder do not open here. -->

# Format: short reel

A vertical video drawn by code, from the ask to the post. Evidence: one [experiment](../experiments/2026-12-24-i-love-you-3000/README.md),
three iterations, nothing posted yet. Numbers marked **(assumed)** are working values nobody has tested; replace them when a post shows better.

[The file](#the-file) · [Order of work](#order-of-work) · [1 The reference first](#1-the-reference-first) · [2 Key-frame directions](#2-key-frame-directions) · [3 The beat table](#3-the-beat-table) · [4 The storyboard gate](#4-the-storyboard-gate) · [5 Build and check](#5-build-and-check) · [6 The post](#6-the-post) · [Still missing](#still-missing)

## The file

| | |
|---|---|
| Picture | 1080 x 1920, 30 frames a second, H.264, yuv420p, bt709, silent |
| Length | follows the idea; the five references ran 12 to 25 s. Limits differ by [platform](../platforms/README.md) |
| Where words may sit | x 60 to 1020, y 250 to 1500 **(assumed)**. Below y 1500 only decoration, because the app's caption and buttons cover it |
| Cover | the grid shows 3:4: about y 240 to 1680 of the frame, if it crops from the middle **(assumed)** |
| In git | everything but the video and frame folders; the video is described in `MANIFEST.md` |

## Order of work

| Step | Do | Leaves |
|---|---|---|
| Start | Copy [templates/reel/](../templates/reel/) to `runs/<date>-reel-<name>/`. Name one platform and read its [playbook](../platforms/README.md) | `REEL-BRIEF.md` begun |
| 1 | Read the reference shot by shot | the reference table |
| 2 | Draw the directions as key frames; he picks | one picture per direction |
| 3 | Write the beat table | seconds, picture, words |
| 4 | Show the storyboard, get his yes, run the gate | his words in the brief |
| 5 | Build, check, critique in rounds | `source/`, `reel.mp4`, `contact-sheet.jpg`, `notes.md` |
| 6 | Cover, caption, sound | `post.md` |
| End | Manifest, experiment page, lessons | `MANIFEST.md`, `RUN.md` |

## 1 The reference first

When he points at something, that is the brief, and it is **followed in style and structure first**. Our own idea comes after, and only where he asked for a change.

- Fill the shot-by-shot table before anything else: seconds, layout, type, colour, camera, ending.
- **Name its tools.** Look in the window title, the caption, the code on screen. If it was made in Three.js, the brief says Three.js or says why not.
- What he asked to change changes; the rest stays. Every other difference is listed for him, with a reason.
- Following a style is not copying a work: the drawing, the words, the code and the sound are ours, and a stranger must not mistake one for the other ([R3](../WORKFLOW.md#standing-rules-apply-at-every-step)).

This was learned the hard way: iteration 0 borrowed the structure, replaced the look, and was refused.

## 2 Key-frame directions

Each direction is four stills in the real frame with the real words: the first frame, the reveal, the closest detail, the ending.

- **With a reference:** one direction that follows it, plus at most two that vary only the part he wants changed.
- **Without one:** three directions that differ in idea, not in colour. A light cue graph helps here; look for the pair of cues that gives the ending its reason.
- The first frame is judged alone, at phone size: is something already moving, and can its subject be named within a second?

## 3 The beat table

One row per beat; the times follow on with no gap. Six to eight beats suited 20 s.

| Rule | Value | Basis |
|---|---|---|
| Time to read new words | 1 s plus a third of a second per word, never under 1.5 s | **(assumed)**; the gate checks it. Iteration 0 had lines faster than this |
| One new thing at a time | words do not change while the camera makes its biggest move | **(assumed)** |
| The closing line | at least 3 s fully on | agreed in the approved storyboard; built at 3.4 s |
| A hold is alive | something small keeps moving, and the camera never stops dead | critique, both iterations |
| A line that stays | the story moves on under it; six seconds of the same words with nothing new failed | critique, iteration 0 |
| Smallest text | 40 px for words that must be read; 24 to 27 px is texture | iteration 1's sizes, unseen on a phone **(assumed)** |
| Contrast | 4.5 to 1 against the brightest patch behind the words, in every frame sampled | measured by `contrast.py` |
| The camera's biggest move | back away first, then travel. In iteration 1 the point looked at crossed 187 px in one frame and was noted as too fast; iteration 2 keeps it to 58 | measured with [camera-pace.mjs](../runs/2026-12-24-reel-sunflower-3000-i2/source/camera-pace.mjs); whether 58 feels right is **(assumed)** |
| Counts | what the counter shows is what is drawn in that frame, and it never goes down | both iterations |

## 4 The storyboard gate

No animation code before this passes:

```sh
python3 tools/reel/gate.py runs/<run>
```

It wants the platform, his ask quoted, the reference and its tools, a beat table with reading time, the storyboard shown, and **his yes in his own words**.
A storyboard is one picture per beat with the real words. If he changes something after that, write it in the brief's last table and change the storyboard first.

## 5 Build and check

The page draws any frame from its number alone: no clock, seeded randomness. Tools and the page's three names: [tools/reel/](../tools/reel/README.md).

1. Draw stills of every beat. Fix those before the first full video.
2. Make the video, then the facts table, the contact sheet, crops of the smallest text, and the contrast run.
3. With a reference, put its frames and ours side by side at the same moments.
4. Critique in rounds until a round finds nothing that matters; write what failed and what changed.
5. **Watch it play, at full speed, on a phone.** Stills cannot show pace, jerks or a tired eye. A tool cannot do this step: ask him, and until then the notes say "motion not judged".

## 6 The post

Nothing is posted by a tool. `post.md` holds what he needs to post it himself.

- **Cover:** a frame that says what it is at thumbnail size, inside the grid's crop. Rarely the first frame.
- **Caption:** one line about what it is, then **one** ask. Which ask fits is the platform's business: see its playbook.
- **Sound:** two or three moods, each with the second where it should lift. The track is chosen in the app from what the account may use, never taken from the film, song or reel that inspired it.
- **Afterwards:** the numbers go in the platform's results table, and what they teach goes in its playbook.

## Still missing

- `tools/cue_graph.py` has no source kind for a reference video, and its list of joins missed the pair that mattered in iteration 0.
- `tools/new-site` does not make a reel folder; the template is copied by hand.
- No check of motion itself. Frame-to-frame change can point at a passage; it cannot say whether it feels right.
- No library entries for reels, lettering made of objects, or camera flights.
- The [kits](../kits/README.md) for a spoken reel (captions, probe, mixer) came from a reel made elsewhere; no reel started here has used them yet.

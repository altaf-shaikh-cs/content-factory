# Audio credits: reel-v3b (the posted Reel)

Every sound in `exports/reel-v3b.mp4`, where it came from, and the licence it is used under. No
copyrighted music. Nothing here needs an account, a key or a payment.

| Layer | What | Source | Licence |
|---|---|---|---|
| Voice | Kokoro-82M, voice `am_michael`, speed 0.9, one take per beat (`vo/lines.json`) | open model weights, https://huggingface.co/hexgrad/Kokoro-82M , run locally through `hyperframes tts` with `kokoro-onnx` (https://github.com/thewh1teagle/kokoro-onnx ) in the factory's `.venv-media` | Apache-2.0 (model and kokoro-onnx). Synthetic voice; Altaf's own recording can replace it |
| Music bed | original, synthesized for this reel: `synth_audio.py bgm --mood playful --bpm 100 --key C --seed 7 --duration 180` | the factory's own script, `.claude/skills/remotion-video/scripts/synth_audio.py` (numpy oscillators, no samples) | made here; no third-party rights. Re-running the same command gives the same file |
| SFX | `whoosh-short.mp3` (each feature header), `key-press.mp3` (each ask's send press), `pop.mp3` (the bubble cracking; Save and Send, quieter), `click-soft.mp3` (the Follow press), placed from the composition's cues (`audio/cues.json`) | Pixabay sound effects, https://pixabay.com/sound-effects/ , bundled with the media-use skill (`.claude/skills/media-use/audio/assets/sfx/`, see its CREDITS.md; per-file URLs are not recorded upstream) | Pixabay Content License, https://pixabay.com/service/license-summary/ : free for commercial use, no attribution required |
| Word timings | whisper `small.en`, through `hyperframes transcribe`, aligned to the script's own words (`vo/build-vo.py`) | https://github.com/openai/whisper (via whisper.cpp) | MIT |

**Mix** (`audio/mix.py`): the bed sits 20 dB under the voice while anyone speaks, 11 dB under during
the hook line, and 7 dB under after the last line, with 0.3 s ramps and a 1 s fade out. SFX sit about
16 dB under the voice. A two-pass `loudnorm` brings the result to -14 LUFS integrated, -1 dBTP
(measured on reel-v3b: -14.2 LUFS, peak -0.8 dBFS after AAC, LRA 2.3 LU).

**Why not a Pixabay music track:** Pixabay's site returns 403 to automated requests, and its API needs a
key. If Altaf would rather have a Pixabay track, he downloads it himself, saves it as `audio/bgm.wav`,
re-runs `audio/mix.py`, and records the track's URL here. Trending audio added in the Instagram app is
still possible over this mix: set the original audio low there, or mute it.

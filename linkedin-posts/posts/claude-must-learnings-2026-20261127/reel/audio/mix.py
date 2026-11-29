#!/usr/bin/env python3
"""Mix the reel's soundtrack from the timeline: voice, a ducked music bed, light SFX on screen changes.

    ../../../../../.venv-media/bin/python audio/mix.py      (numpy + soundfile; ffmpeg on PATH)

Reads  ../vo/timeline.json, ../vo/wav/<id>.wav, bgm.wav (synth_audio.py, see audio-credits.md) and
       the media-use Pixabay SFX.
Writes mix-raw.wav (48 kHz stereo, before loudness) and mix.wav (-14 LUFS integrated, -1 dBTP),
       the file the video is muxed with.

Levels (Altaf, iteration 2): the bed sits about 20 dB under the voice while anyone speaks, swells
under the hook, and rises after the last line. Gaps shorter than MERGE_GAP stay ducked, so the bed
does not pump on every breath.
"""
import json
import os
import subprocess
import tempfile

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
REEL = os.path.dirname(HERE)
SRC = os.path.abspath(os.path.join(REEL, *[".."] * 4))
SFX_DIR = os.path.join(SRC, ".claude", "skills", "media-use", "audio", "assets", "sfx")
SR = 48000

DUCK_DB = -20.0      # bed under speech, relative to the voice
HOOK_DB = -11.0      # bed under the hook line
END_DB = -7.0        # bed after the last line
SFX_DB = -16.0       # SFX peak-ish level, relative to the voice
RAMP = 0.30          # seconds, every gain change
MERGE_GAP = 1.2      # speech gaps shorter than this stay ducked
FADE_OUT = 1.0


def load(path):
    """Any audio -> float32 stereo at 48 kHz, through ffmpeg."""
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ar", str(SR), "-ac", "2",
                        "-c:a", "pcm_f32le", t.name], check=True)
        x, _ = sf.read(t.name, dtype="float32", always_2d=True)
    return x


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def place(track, clip, at, gain=1.0):
    i = int(round(at * SR))
    if i < 0:
        clip, i = clip[-i:], 0
    n = min(len(clip), len(track) - i)
    if n > 0:
        track[i:i + n] += clip[:n] * gain


def main():
    tl = json.load(open(os.path.join(REEL, "vo", "timeline.json")))
    total = tl["total"]
    n = int(round(total * SR))
    beats = tl["beats"]

    # voice
    vo = np.zeros((n, 2), np.float32)
    for b in beats:
        place(vo, load(os.path.join(REEL, "vo", "wav", f"{b['id']}.wav")), b["vo_start"])
    speech = [(b["vo_start"], b["vo_end"]) for b in beats]
    active = np.concatenate([vo[int(a * SR):int(e * SR)] for a, e in speech])
    vo_db = rms_db(active)

    # bed: one gain curve in dB, ramped
    bed = load(os.path.join(HERE, "bgm.wav"))
    if len(bed) < n:
        bed = np.concatenate([bed, np.zeros((n - len(bed), 2), np.float32)])
    bed = bed[:n]
    bed_db = rms_db(bed)
    merged = []
    for a, e in speech:
        if merged and a - merged[-1][1] < MERGE_GAP:
            merged[-1][1] = e
        else:
            merged.append([a, e])
    t = np.arange(n) / SR
    target = np.full(n, END_DB)                    # open level outside speech
    for a, e in merged:
        target[(t >= a - RAMP) & (t < e)] = DUCK_DB
    hook_end = beats[0]["vo_end"]
    target[t < hook_end] = HOOK_DB
    k = int(RAMP * SR)                             # smooth the steps into ramps
    kernel = np.ones(k) / k
    smooth = np.convolve(np.pad(target, (k // 2, k - k // 2 - 1), mode="edge"), kernel, "valid")
    gain = 10 ** ((vo_db + smooth - bed_db) / 20)
    fade_in = np.clip(t / 0.15, 0, 1)
    fade_out = np.clip((total - t) / FADE_OUT, 0, 1)
    bed = bed * (gain * fade_in * fade_out)[:, None].astype(np.float32)

    # SFX: a soft whoosh into each new feature, a pop on each outro icon, a sparkle on the logo
    sfx = np.zeros((n, 2), np.float32)
    cues = []
    for b in beats:
        if b["label"] and not b["id"].startswith("o"):
            cues.append(("whoosh-short.mp3", b["start"] - 0.08))
        if b["id"] in ("o1", "o2"):
            cues.append(("pop.mp3", b["start"] + 0.05))
        if b["id"] == "o3":
            cues.append(("sparkle.mp3", b["start"] + 0.05))
    cues.append(("pop.mp3", beats[0]["vo_end"] - 0.1))   # the bubble cracks after the hook
    for name, at in cues:
        clip = load(os.path.join(SFX_DIR, name))
        peak_db = 20 * np.log10(np.max(np.abs(clip)) + 1e-9)
        place(sfx, clip, at, 10 ** ((vo_db + SFX_DB + 6 - peak_db) / 20))

    mix = vo + bed + sfx
    raw = os.path.join(HERE, "mix-raw.wav")
    sf.write(raw, mix, SR, subtype="FLOAT")

    # loudness: two-pass loudnorm to -14 LUFS, -1 dBTP
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af",
                        "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    af = ("loudnorm=I=-14:TP=-1:LRA=11:linear=true:"
          f"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}")
    out = os.path.join(HERE, "mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", str(SR),
                    "-c:a", "pcm_s16le", out], check=True)
    print(f"mix: {total:.2f} s, voice {vo_db:.1f} dBFS rms, bed under speech {DUCK_DB:+.0f} dB, "
          f"{len(cues)} sfx -> {out}")


if __name__ == "__main__":
    main()

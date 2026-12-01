#!/usr/bin/env python3
"""Voice every beat in lines.json, time every caption word, and write the reel's timeline.

    python3 vo/build-vo.py            # voice lines whose text changed, then rebuild timeline.json
    python3 vo/build-vo.py --force    # re-voice every line
    VOICE=af_heart python3 vo/build-vo.py --force   # another Kokoro voice

Writes, next to this file:
    wav/<id>.wav        one Kokoro take per beat (24 kHz mono), from `hyperframes tts`
    wav/<id>.words.json whisper word timings for that take, from `hyperframes transcribe`
    timeline.json       per beat: start, vo_start, vo_end, end (seconds on the reel clock) and the
                        caption words with absolute start/end; plus total length

Timing rule (Altaf, iteration 2): a beat holds until its line finishes, plus a breath. The screen
changes only when a new line starts. Label beats (a new feature) get a longer breath before them.

Needs: the hyperframes CLI (npx cache), and HYPERFRAMES_PYTHON pointing at a python with kokoro-onnx
and soundfile (the factory's .venv-media). Stdlib only here. A recorded human take can replace any
wav/<id>.wav: delete its .words.json and re-run without --force; the timeline follows the new length.
"""
import difflib
import json
import os
import re
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.abspath(os.path.join(HERE, *[".."] * 5))
LINES = os.path.join(HERE, "lines.json")
WAV = os.path.join(HERE, "wav")
OUT = os.path.join(HERE, "timeline.json")

LEAD = 0.08          # silence before a line starts, inside its beat
BREATH = 0.45        # after a line, before the next beat
LABEL_BREATH = 0.60  # before a beat that opens a new feature (v3: the header is born in place, no big-label dock)
FIRST_LEAD = 0.0     # the hook speaks on frame 0

HF = os.environ.get("HF") or os.path.expanduser(
    "~/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes")
ENV = dict(os.environ, DO_NOT_TRACK="1", HYPERFRAMES_TELEMETRY="0")
ENV.setdefault("HYPERFRAMES_PYTHON", os.path.join(SRC, ".venv-media", "bin", "python"))


def run(args):
    r = subprocess.run(args, env=ENV, capture_output=True, text=True)
    tail = (r.stdout or r.stderr).strip().splitlines()[-1:] or [""]
    if r.returncode != 0 or '"ok":false' in tail[0]:
        sys.exit(f"failed: {' '.join(args[:3])} ... -> {tail[0]}")
    return tail[0]


def seconds(path):
    with wave.open(path) as w:
        return w.getnframes() / w.getframerate()


def norm(t):
    t = t.lower().replace("’", "'")
    t = re.sub(r"[^a-z0-9']", "", t)
    return {"nine": "9", "twentytwentysix": "2026"}.get(t, t)


def align(script_words, heard, dur):
    """Give every script word a start/end from the heard words; interpolate the gaps."""
    a = [norm(w) for w in script_words]
    b = [norm(h["text"]) for h in heard]
    times = [None] * len(a)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            h = heard[blk.b + k]
            times[blk.a + k] = [h["start"], h["end"]]
    # unmatched runs: share the time between their known neighbours
    i = 0
    while i < len(a):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(a) and times[j] is None:
            j += 1
        lo = times[i - 1][1] if i > 0 else 0.0
        hi = times[j][0] if j < len(a) else dur
        step = max(hi - lo, 0.05 * (j - i)) / (j - i)
        for k in range(i, j):
            times[k] = [lo + step * (k - i), lo + step * (k - i + 1)]
        i = j
    for k, t in enumerate(times):           # whisper sometimes gives a 0.02 s final word
        if t[1] - t[0] < 0.12:
            t[1] = min(t[0] + 0.25, times[k + 1][0] if k + 1 < len(times) else dur)
    return times


def main():
    force = "--force" in sys.argv
    cfg = json.load(open(LINES))
    voice = os.environ.get("VOICE", cfg["voice"])
    os.makedirs(WAV, exist_ok=True)
    stamp_path = os.path.join(WAV, "stamps.json")
    stamps = json.load(open(stamp_path)) if os.path.exists(stamp_path) else {}

    clock, beats = 0.0, []
    for n, line in enumerate(cfg["lines"]):
        lid, text = line["id"], line["spoken"]
        wav = os.path.join(WAV, f"{lid}.wav")
        words_path = os.path.join(WAV, f"{lid}.words.json")
        key = f"{voice}|{cfg.get('speed', 1.0)}|{text}"
        if force or stamps.get(lid) != key or not os.path.exists(wav):
            run([HF, "tts", text, "-v", voice, "-s", str(cfg.get("speed", 1.0)), "-o", wav, "--json"])
            stamps[lid] = key
            if os.path.exists(words_path):
                os.remove(words_path)
        if not os.path.exists(words_path):
            tmp = os.path.join(WAV, f".t-{lid}")
            os.makedirs(tmp, exist_ok=True)
            res = json.loads(run([HF, "transcribe", wav, "--json", "-l", "en", "-d", tmp]))
            os.replace(res["transcriptPath"], words_path)
            os.rmdir(tmp)
        dur = seconds(wav)
        heard = json.load(open(words_path))
        heard = heard if isinstance(heard, list) else heard.get("words", [])

        spoken = text.split()
        times = align(spoken, heard, dur)
        # caption words: the spoken words, except where a name is written differently
        cap = (line.get("caption") or text).split()
        merge = line.get("merge", {})
        words, si = [], 0
        for c in cap:
            span = merge.get(c, 1)
            t0, t1 = times[si][0], times[si + span - 1][1]
            words.append({"w": c, "t0": t0, "t1": t1})
            si += span
        assert si == len(spoken), f"{lid}: caption does not cover the spoken words"

        lead = FIRST_LEAD if n == 0 else LEAD
        start = clock
        vo_start = start + lead
        vo_end = vo_start + dur
        nxt = cfg["lines"][n + 1] if n + 1 < len(cfg["lines"]) else None
        breath = line.get("tail", LABEL_BREATH if nxt and nxt.get("label") else BREATH)
        end = vo_end + breath
        beats.append({
            "id": lid, "start": round(start, 3), "vo_start": round(vo_start, 3),
            "vo_end": round(vo_end, 3), "end": round(end, 3), "label": bool(line.get("label")),
            "text": " ".join(cap),
            "words": [{"w": w["w"], "start": round(vo_start + w["t0"], 3),
                       "end": round(vo_start + w["t1"], 3)} for w in words],
        })
        clock = end

    json.dump(stamps, open(stamp_path, "w"), indent=1)
    total = round(clock, 3)
    json.dump({"voice": voice, "fps": 30, "total": total, "beats": beats},
              open(OUT, "w"), indent=1)
    nwords = sum(len(l["spoken"].split()) for l in cfg["lines"])
    speech = sum(b["vo_end"] - b["vo_start"] for b in beats)
    print(f"timeline: {len(beats)} beats, {total:.2f} s total, {speech:.1f} s speech, "
          f"{nwords / speech * 60:.0f} wpm, voice {voice}")


if __name__ == "__main__":
    main()

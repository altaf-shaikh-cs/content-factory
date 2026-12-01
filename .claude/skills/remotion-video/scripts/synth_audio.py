#!/usr/bin/env python3
"""Synthesize background music and sound effects for a Remotion video.

Needs only numpy + the standard library. Output is 48 kHz 16-bit stereo WAV,
written straight into the project's public/ folder so <Audio src={staticFile()}>
can play it.

  bgm   python3 synth_audio.py bgm --out public/audio/bgm.wav --duration 20 \
            --mood tech --bpm 112 --key A --seed 7
  sfx   python3 synth_audio.py sfx --type whoosh --out public/audio/sfx/whoosh.wav
  kit   python3 synth_audio.py kit --dir public/audio/sfx     (every sfx type)
  list  python3 synth_audio.py list

Moods: tech, calm, epic, playful, dark, corporate.
SFX:   whoosh, swish, pop, click, tick, riser, impact, ding, glitch, sparkle,
       typing, bass-drop.
"""
import argparse
import json
import math
import os
import sys
import wave

try:
    import numpy as np
except ImportError:  # pragma: no cover
    sys.exit("synth_audio.py needs numpy: python3 -m pip install numpy")

SR = 48000
NOTE = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
        "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}

# Chord progressions as scale-degree roots + quality, per mood.
MOODS = {
    "tech":      {"prog": [(0, "m"), (8, "M"), (3, "M"), (10, "M")], "bpm": 112, "drums": "four", "arp": True,  "bright": 0.55},
    "calm":      {"prog": [(0, "M7"), (5, "M7"), (9, "m7"), (7, "M")], "bpm": 80, "drums": None,   "arp": True,  "bright": 0.30},
    "epic":      {"prog": [(0, "m"), (8, "M"), (10, "M"), (7, "M")], "bpm": 96,  "drums": "epic", "arp": False, "bright": 0.45},
    "playful":   {"prog": [(0, "M"), (7, "M"), (9, "m"), (5, "M")], "bpm": 120, "drums": "pop",  "arp": True,  "bright": 0.65},
    "dark":      {"prog": [(0, "m"), (1, "M"), (0, "m"), (8, "M")], "bpm": 88,  "drums": "half", "arp": False, "bright": 0.25},
    "corporate": {"prog": [(0, "M"), (9, "m"), (5, "M"), (7, "M")], "bpm": 104, "drums": "four", "arp": True,  "bright": 0.50},
}
QUALITY = {"M": [0, 4, 7], "m": [0, 3, 7], "M7": [0, 4, 7, 11], "m7": [0, 3, 7, 10]}


def midi_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def t_axis(seconds):
    return np.arange(int(seconds * SR)) / SR


def env_adsr(n, a=0.01, d=0.1, s=0.7, r=0.2):
    a_n, d_n, r_n = int(a * SR), int(d * SR), int(r * SR)
    s_n = max(0, n - a_n - d_n - r_n)
    e = np.concatenate([
        np.linspace(0, 1, max(a_n, 1), endpoint=False),
        np.linspace(1, s, max(d_n, 1), endpoint=False),
        np.full(s_n, s),
        np.linspace(s, 0, max(r_n, 1)),
    ])
    return np.pad(e, (0, max(0, n - len(e))))[:n]


def one_pole_lp(x, cutoff):
    """Cheap low-pass; cutoff may be a scalar or a per-sample array (Hz)."""
    cutoff = np.broadcast_to(np.asarray(cutoff, dtype=float), x.shape)
    alpha = 1 - np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):  # tight loop is fine at these lengths
        acc += alpha[i] * (x[i] - acc)
        y[i] = acc
    return y


def lp_fast(x, cutoff):
    """Fixed-cutoff low-pass via FFT brick-wall with soft knee (fast for long buffers)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def hp_fast(x, cutoff):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (cutoff / np.maximum(f, 1e-6)) ** 4)
    return np.fft.irfft(X, len(x))


def saw(freq, t, rng, voices=3, detune=0.12):
    out = np.zeros_like(t)
    for v in range(voices):
        d = (v - (voices - 1) / 2) * detune
        f = freq * 2 ** (d / 12)
        ph = rng.random()
        out += 2 * ((f * t + ph) % 1.0) - 1
    return out / voices


def stereo(mono, width=0.0, rng=None):
    if width <= 0:
        return np.stack([mono, mono], axis=1)
    delay = int(0.012 * SR * width)
    left = mono
    right = np.concatenate([np.zeros(delay), mono[:-delay]]) if delay else mono
    return np.stack([left, right], axis=1)


def fit(buf, n):
    if len(buf) >= n:
        return buf[:n]
    pad = ((0, n - len(buf)),) + ((0, 0),) * (buf.ndim - 1)
    return np.pad(buf, pad)


def mix_at(dst, src, start):
    start = int(start)
    if start >= len(dst):
        return
    end = min(len(dst), start + len(src))
    dst[start:end] += src[: end - start]


# ---------------------------------------------------------------- drums
def kick(rng):
    t = t_axis(0.45)
    f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 7.5) * 0.9


def snare(rng):
    t = t_axis(0.25)
    noise = hp_fast(rng.standard_normal(len(t)), 1800) * np.exp(-t * 18)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25)
    return (noise * 0.35 + body * 0.4)


def hat(rng, open_=False):
    t = t_axis(0.18 if open_ else 0.05)
    n = hp_fast(rng.standard_normal(len(t)), 7000)
    return n * np.exp(-t * (14 if open_ else 70)) * 0.18


def tom(rng, f0=90):
    t = t_axis(0.9)
    f = f0 + 60 * np.exp(-t * 10)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4) * 0.8


# ---------------------------------------------------------------- music
def synth_bgm(duration, mood="tech", bpm=None, key="A", seed=7):
    rng = np.random.default_rng(seed)
    cfg = MOODS[mood]
    bpm = bpm or cfg["bpm"]
    beat = 60.0 / bpm
    bar = beat * 4
    n = int(duration * SR)
    out = np.zeros((n, 2))
    root_midi = 45 + NOTE[key]  # A2-ish
    minor_key = cfg["prog"][0][1].startswith("m")
    scale = [0, 2, 3, 5, 7, 8, 10] if minor_key else [0, 2, 4, 5, 7, 9, 11]

    bars = int(math.ceil(duration / bar)) + 1
    for b in range(bars):
        deg, qual = cfg["prog"][b % len(cfg["prog"])]
        chord_root = root_midi + deg
        start = b * bar * SR
        t = t_axis(bar + 0.6)
        # Pad: detuned saws, low-passed, slow attack.
        pad = np.zeros_like(t)
        for iv in QUALITY[qual]:
            pad += saw(midi_hz(chord_root + 12 + iv), t, rng, voices=3, detune=0.1)
        pad = lp_fast(pad, 600 + 2200 * cfg["bright"]) * env_adsr(len(t), a=0.35, d=0.4, s=0.8, r=0.6)
        mix_at(out, stereo(pad * 0.12, width=1.0), start)
        # Sub bass on the root, pulsing on beats.
        for k in range(4):
            tb = t_axis(beat * 0.95)
            bass = np.sin(2 * np.pi * midi_hz(chord_root - 12) * tb)
            bass += 0.3 * np.sin(2 * np.pi * midi_hz(chord_root) * tb)
            bass *= env_adsr(len(tb), a=0.005, d=0.15, s=0.6, r=0.08)
            mix_at(out, stereo(bass * 0.16), start + k * beat * SR)
        # Arp pluck in 16ths over chord tones.
        if cfg["arp"]:
            tones = [chord_root + 24 + iv for iv in QUALITY[qual]]
            for s16 in range(16):
                if rng.random() < 0.18:
                    continue
                note = tones[(s16 * 2 + (s16 // 4)) % len(tones)]
                tp = t_axis(beat / 4 * 1.6)
                pl = saw(midi_hz(note), tp, rng, voices=1) * np.exp(-tp * 16)
                pl = lp_fast(pl, 2500 + 4000 * cfg["bright"])
                pan = 0.5 + 0.35 * math.sin(s16 * 0.9)
                st = np.stack([pl * (1 - pan), pl * pan], axis=1) * 0.11
                mix_at(out, st, start + s16 * beat / 4 * SR)
        # Drums.
        d = cfg["drums"]
        if d and b > 0:  # leave bar 1 as an intro
            for k in range(4):
                pos = start + k * beat * SR
                if d in ("four", "pop") or (d == "epic" and k in (0, 2)) or (d == "half" and k == 0):
                    mix_at(out, stereo(kick(rng) * 0.55), pos)
                if d in ("four", "pop", "half") and k in (1, 3):
                    mix_at(out, stereo(snare(rng) * (0.5 if d != "half" else 0.35), width=0.4), pos)
                if d == "epic" and k == 3:
                    mix_at(out, stereo(tom(rng) * 0.5), pos)
                if d in ("four", "pop"):
                    mix_at(out, stereo(hat(rng, open_=(d == "pop")) * 0.8, width=0.6), pos + beat / 2 * SR)

    # Master: gentle glue + fades + loudness target.
    out = np.tanh(out * 1.4) / 1.4
    fade_in, fade_out = int(min(1.0, duration * 0.08) * SR), int(min(2.0, duration * 0.15) * SR)
    out[:fade_in] *= np.linspace(0, 1, fade_in)[:, None]
    out[-fade_out:] *= np.linspace(1, 0, fade_out)[:, None]
    return normalize(out, peak=0.7)


# ---------------------------------------------------------------- sfx
def sfx_whoosh(rng, dur=0.7):
    t = t_axis(dur)
    noise = rng.standard_normal(len(t))
    sweep = 300 + 5000 * np.sin(np.pi * t / dur) ** 2
    band = one_pole_lp(noise, sweep) - one_pole_lp(noise, sweep * 0.35)
    e = np.sin(np.pi * t / dur) ** 1.5
    pan = np.linspace(0.15, 0.85, len(t))
    m = band * e
    return np.stack([m * (1 - pan), m * pan], axis=1) * 2.2


def sfx_swish(rng):
    return sfx_whoosh(rng, dur=0.32)


def sfx_pop(rng):
    t = t_axis(0.12)
    f = 1400 * np.exp(-t * 30) + 380
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45)
    return stereo(s * 0.9)


def sfx_click(rng):
    t = t_axis(0.03)
    s = hp_fast(rng.standard_normal(len(t)), 3000) * np.exp(-t * 300)
    s += np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 220) * 0.5
    return stereo(s * 0.8)


def sfx_tick(rng):
    t = t_axis(0.025)
    s = np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 350)
    return stereo(s * 0.6)


def sfx_riser(rng, dur=1.6):
    t = t_axis(dur)
    f = 180 * 2 ** (t / dur * 3)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35
    noise = one_pole_lp(rng.standard_normal(len(t)), 400 + 7000 * (t / dur) ** 2) * 0.6
    e = (t / dur) ** 2.2
    e[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    return stereo((tone + noise) * e, width=1.0)


def sfx_impact(rng):
    t = t_axis(1.4)
    boom = np.sin(2 * np.pi * np.cumsum(38 + 90 * np.exp(-t * 12)) / SR) * np.exp(-t * 3.2)
    crack = lp_fast(rng.standard_normal(len(t)), 2500) * np.exp(-t * 22) * 0.6
    return stereo(np.tanh((boom + crack) * 1.6) * 0.9, width=0.5)


def sfx_ding(rng):
    t = t_axis(1.2)
    s = sum(a * np.sin(2 * np.pi * 1318.5 * r * t) * np.exp(-t * d)
            for a, r, d in [(1, 1, 3.5), (0.5, 2.0, 5), (0.25, 3.01, 7), (0.15, 4.2, 9)])
    s *= env_adsr(len(t), a=0.002, d=0.05, s=0.9, r=0.3)
    return stereo(s * 0.35, width=0.6)


def sfx_glitch(rng):
    out = np.zeros(int(0.45 * SR))
    pos = 0
    while pos < len(out) - 800:
        seg = int(rng.integers(300, 2400))
        kind = rng.integers(0, 3)
        tt = np.arange(seg) / SR
        if kind == 0:
            s = np.sign(np.sin(2 * np.pi * rng.integers(80, 1600) * tt))
        elif kind == 1:
            s = rng.standard_normal(seg)
        else:
            s = np.zeros(seg)
        out[pos:pos + seg] = s[: len(out) - pos] * 0.3
        pos += seg
    return stereo(out, width=0.8)


def sfx_sparkle(rng):
    out = np.zeros((int(1.0 * SR), 2))
    for k in range(9):
        t = t_axis(0.35)
        f = midi_hz(84 + [0, 4, 7, 11, 12, 16, 19, 23, 24][k])
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 14) * 0.2
        pan = rng.random()
        mix_at(out, np.stack([s * (1 - pan), s * pan], axis=1), k * 0.06 * SR)
    return out


def sfx_typing(rng):
    out = np.zeros((int(1.2 * SR), 2))
    pos = 0.0
    while pos < 1.1:
        mix_at(out, sfx_click(rng) * rng.uniform(0.4, 0.9), pos * SR)
        pos += rng.uniform(0.05, 0.13)
    return out


def sfx_bass_drop(rng):
    t = t_axis(1.6)
    f = 120 * np.exp(-t * 2.2) + 30
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6)
    return stereo(np.tanh(s * 2) * 0.8)


SFX = {
    "whoosh": sfx_whoosh, "swish": sfx_swish, "pop": sfx_pop, "click": sfx_click,
    "tick": sfx_tick, "riser": sfx_riser, "impact": sfx_impact, "ding": sfx_ding,
    "glitch": sfx_glitch, "sparkle": sfx_sparkle, "typing": sfx_typing,
    "bass-drop": sfx_bass_drop,
}


# ---------------------------------------------------------------- io
def normalize(buf, peak=0.8):
    m = np.max(np.abs(buf)) or 1.0
    return buf / m * peak


def write_wav(path, buf):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    if buf.ndim == 1:
        buf = stereo(buf)
    pcm = (np.clip(buf, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return {"path": path, "seconds": round(len(buf) / SR, 3)}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bgm")
    b.add_argument("--out", required=True)
    b.add_argument("--duration", type=float, required=True, help="seconds")
    b.add_argument("--mood", default="tech", choices=sorted(MOODS))
    b.add_argument("--bpm", type=float)
    b.add_argument("--key", default="A", choices=sorted(NOTE))
    b.add_argument("--seed", type=int, default=7)
    s = sub.add_parser("sfx")
    s.add_argument("--type", required=True, choices=sorted(SFX))
    s.add_argument("--out", required=True)
    s.add_argument("--seed", type=int, default=3)
    k = sub.add_parser("kit")
    k.add_argument("--dir", required=True)
    k.add_argument("--seed", type=int, default=3)
    sub.add_parser("list")
    a = p.parse_args()

    if a.cmd == "list":
        print(json.dumps({"moods": sorted(MOODS), "sfx": sorted(SFX)}))
        return
    if a.cmd == "bgm":
        res = write_wav(a.out, synth_bgm(a.duration, a.mood, a.bpm, a.key, a.seed))
        print(json.dumps({"type": "bgm", "mood": a.mood, **res}))
        return
    if a.cmd == "sfx":
        rng = np.random.default_rng(a.seed)
        res = write_wav(a.out, normalize(SFX[a.type](rng), 0.85))
        print(json.dumps({"type": "sfx", "name": a.type, **res}))
        return
    if a.cmd == "kit":
        for name, fn in sorted(SFX.items()):
            rng = np.random.default_rng(a.seed)
            res = write_wav(os.path.join(a.dir, f"{name}.wav"), normalize(fn(rng), 0.85))
            print(json.dumps({"type": "sfx", "name": name, **res}))


if __name__ == "__main__":
    main()

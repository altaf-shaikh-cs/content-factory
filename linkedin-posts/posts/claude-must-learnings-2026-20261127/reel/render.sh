#!/usr/bin/env bash
# The Reel, end to end: assets -> lint -> band probe -> HyperFrames render -> mux the final mix -> cover
# still -> ffprobe + loudness -> one row in renders/render-log.tsv. The one rebuild command.
# Output: exports/reel-$V.mp4 (H.264 high, yuv420p, 1080x1920, 30 fps, AAC 192k 48 kHz stereo, +faststart,
# exactly vo/timeline.json's total) and exports/cover-$V.png.
# Reads (never writes) vo/timeline.json and audio/mix.wav, which content-lead owns. If mix.wav is missing
# it runs audio/mix.py (which mixes the existing voice takes); it never regenerates the voice: a missing
# timeline.json stops the build (prep.sh).
# The probe gates the render: any band, overlap, floor or exit failure stops it before a frame is drawn.
# The log: version, Reel length, render seconds (the HyperFrames render alone), UTC date, and GUESS (the
# iteration brief's time guess in seconds, when given), so the next iteration can plan from real numbers.
# usage: V=v3 GUESS=600 bash render.sh
# Needs node, ffmpeg, the cached hyperframes CLI and the video-gen renderer's playwright-core (probe.mjs).
# Fonts are macOS system faces (Futura, Avenir Next, Menlo).
set -euo pipefail
cd "$(dirname "$0")"
export DO_NOT_TRACK=1 HYPERFRAMES_TELEMETRY=0
HF=${HF:-npx --yes hyperframes@0.8.128}
[ -x "$HOME/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes" ] && HF="$HOME/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes"
V=${V:-v3}
bash prep.sh
[ -f audio/mix.wav ] || ../../../../.venv-media/bin/python audio/mix.py
TOTAL=$(node -e 'process.stdout.write(String(require("./vo/timeline.json").total))')

$HF lint . 2>&1 | tail -1
node probe.mjs index.html reel --beats | tail -1
T0=$(date +%s)
$HF render . -o "renders/reel-$V-master.mp4" --fps 30 --quality delivery 2>&1 | grep -E "rendered in|rror" || true
T1=$(date +%s)

# mux the final mix as AAC; no loudnorm here, mix.wav is already -14 LUFS / -1 dBTP
ffmpeg -v error -y -i "renders/reel-$V-master.mp4" -i audio/mix.wav \
  -map 0:v:0 -map 1:a:0 -c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -crf 17 -r 30 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -t "$TOTAL" -movflags +faststart "exports/reel-$V.mp4"

SHOT="exports/cover-$V.png" node probe.mjs cover.html cover 0 | tail -1
ffprobe -v error -show_entries format=duration:stream=codec_name,profile,pix_fmt,width,height,r_frame_rate,sample_rate,duration -of compact "exports/reel-$V.mp4"
ffmpeg -nostats -i "exports/reel-$V.mp4" -map 0:a -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak|LRA):" | tr -s ' '

LEN=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "exports/reel-$V.mp4")
LOG=renders/render-log.tsv
[ -f "$LOG" ] || printf 'version\tlength_s\trender_s\tdate_utc\tguess_s\n' > "$LOG"
printf '%s\t%.2f\t%d\t%s\t%s\n' "$V" "$LEN" $((T1 - T0)) "$(date -u +%Y-%m-%dT%H:%MZ)" "${GUESS:-}" >> "$LOG"
tail -1 "$LOG"

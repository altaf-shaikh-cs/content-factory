#!/usr/bin/env bash
# Reel v1, end to end: lint -> safe-zone probe -> HyperFrames render -> delivery encode -> cover still.
# Output: exports/reel-v1.mp4 (H.264 high, yuv420p, 1080x1920, 30 fps, silent AAC, +faststart) and
# exports/cover-v1.png. Needs node, ffmpeg, the cached hyperframes CLI and the video-gen renderer's
# playwright-core (probe.mjs). Fonts are macOS system faces (Futura, Avenir Next, Menlo).
set -euo pipefail
cd "$(dirname "$0")"
export DO_NOT_TRACK=1 HYPERFRAMES_TELEMETRY=0
HF=${HF:-npx --yes hyperframes@0.8.128}
[ -x "$HOME/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes" ] && HF="$HOME/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes"
V=${V:-v1}
mkdir -p renders exports assets
# the mark comes from the tracked brand folder; the repo-wide *.png ignore keeps this copy out of git
cp ../../../../brand/teachmebro/teachmebro-mark.png assets/teachmebro-mark.png

$HF lint . 2>&1 | tail -1
node probe.mjs index.html reel 0.5 1.0 1.5 2.5 3.4 5.4 6.5 8.4 9.0 10.4 12 13.4 15.4 17 18.4 20.4 22 23.4 25.4 27 28.4 29.3 30.4 32 33.5 35.4 37.5 | tail -1
$HF render . -o "renders/reel-$V-master.mp4" --fps 30 --quality delivery 2>&1 | grep -E "rendered in|rror" || true

ffmpeg -v error -y -i "renders/reel-$V-master.mp4" -f lavfi -i "anullsrc=channel_layout=stereo:sample_rate=48000" \
  -map 0:v:0 -map 1:a:0 -c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -crf 17 -r 30 \
  -c:a aac -b:a 128k -shortest -movflags +faststart "exports/reel-$V.mp4"

SHOT="exports/cover-$V.png" node probe.mjs cover.html cover 0 | tail -1
ffprobe -v error -show_entries format=duration:stream=codec_name,profile,pix_fmt,width,height,r_frame_rate -of compact "exports/reel-$V.mp4"

#!/usr/bin/env bash
# analyze-reference.sh — break a reference video into evidence an agent can read:
# specs, cut timestamps, shot lengths, a keyframe grid per cut, and an audio check.
#
#   bash <SKILL_DIR>/scripts/analyze-reference.sh <video> [out-dir] [scene-threshold]
#
# Writes into out-dir (default reference/<basename>/):
#   specs.txt        resolution, fps, duration, audio presence
#   cuts.txt         one timestamp (s) per detected cut, scene score >= threshold (default 0.30)
#   shots.txt        shot lengths + average/min/max — the pacing to match
#   cuts-grid.jpg    one frame just after every cut (up to 24), 4 per row — layout + type study
#   timeline-grid.jpg evenly spaced frames (every ~duration/16 s) — motion continuity study
#   loudness.txt     integrated loudness, if the reference has audio
# Then Read the two grids and write STYLE.md (see references/reference-video.md).
set -euo pipefail

in="${1:?usage: analyze-reference.sh <video> [out-dir] [threshold]}"
name="$(basename "${in%.*}")"
out="${2:-reference/$name}"
thr="${3:-0.30}"
mkdir -p "$out"

dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
read -r w h fps <<<"$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$in" | tr ',' ' ')"
has_audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$in" | head -1)
fps_dec=$(python3 -c "n,d='$fps'.split('/') if '/' in '$fps' else ('$fps','1'); print(round(float(n)/float(d),3))")
{
  echo "file: $in"
  echo "resolution: ${w}x${h}"
  echo "fps: $fps_dec"
  echo "duration_s: $dur"
  echo "audio: $([ -n "$has_audio" ] && echo yes || echo no)"
} > "$out/specs.txt"

# Cut detection.
ffmpeg -hide_banner -nostats -i "$in" -vf "select='gt(scene,$thr)',showinfo" -an -f null - 2>&1 \
  | sed -n 's/.*pts_time:\([0-9.]*\).*/\1/p' > "$out/cuts.txt" || true

python3 - "$out" "$dur" <<'PY'
import sys
out, dur = sys.argv[1], float(sys.argv[2])
cuts = [float(x) for x in open(f"{out}/cuts.txt").read().split()]
bounds = [0.0] + cuts + [dur]
shots = [round(b - a, 3) for a, b in zip(bounds, bounds[1:]) if b - a > 0.04]
with open(f"{out}/shots.txt", "w") as f:
    f.write(f"cuts: {len(cuts)}\nshots: {len(shots)}\n")
    if shots:
        f.write(f"avg_shot_s: {sum(shots)/len(shots):.2f}\nmin_shot_s: {min(shots):.2f}\nmax_shot_s: {max(shots):.2f}\n")
    f.write("lengths_s: " + ", ".join(f"{s:.2f}" for s in shots) + "\n")
PY

# Grid 1: a frame shortly after each cut (plus the opening frame).
tmp="$(mktemp -d)"
i=0
for t in 0 $(head -23 "$out/cuts.txt"); do
  ts=$(python3 -c "print(min(float('$t')+0.25, float('$dur')-0.05))")
  ffmpeg -hide_banner -loglevel error -ss "$ts" -i "$in" -frames:v 1 -vf "scale=480:-2" "$tmp/c$(printf %03d $i).jpg"
  i=$((i+1))
done
cols=4; rows=$(( (i + cols - 1) / cols ))
ffmpeg -hide_banner -loglevel error -y -framerate 1 -pattern_type glob -i "$tmp/c*.jpg" -vf "tile=${cols}x${rows}:padding=4:color=black" -frames:v 1 "$out/cuts-grid.jpg"

# Grid 2: evenly spaced frames.
step=$(python3 -c "print(max(float('$dur')/16, 0.1))")
ffmpeg -hide_banner -loglevel error -y -i "$in" -vf "fps=1/$step,scale=480:-2,tile=4x4:padding=4:color=black" -frames:v 1 "$out/timeline-grid.jpg"
rm -rf "$tmp"

if [ -n "$has_audio" ]; then
  ffmpeg -hide_banner -nostats -i "$in" -af ebur128 -f null - 2>&1 | grep -A2 "Integrated loudness" > "$out/loudness.txt" || true
fi

echo "reference → $out"
cat "$out/specs.txt" "$out/shots.txt"
echo "grids: $out/cuts-grid.jpg  $out/timeline-grid.jpg"

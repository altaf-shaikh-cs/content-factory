#!/usr/bin/env bash
# One ffmpeg grab per key hit, scaled to a 360 px phone, tiled three to a sheet (each sheet < 50 KB).
# usage: bash frames.sh <video.mp4> <out-dir> [cover.png]
set -euo pipefail
vid=$1; out=$2; cover=${3:-}
mkdir -p "$out"
TIMES=(0.0 0.5 1.0 1.5 2.5 3.4 5.0 5.4 6.5 8.4 9.0 10.0 10.4 12.0 13.4 15.0 15.4 17.0 18.4 20.0 20.4 22.0 23.4 25.0 25.4 27.0 28.4 29.3 30.0 30.4 32.0 33.5 35.0 37.5)
for t in "${TIMES[@]}"; do
  ffmpeg -v error -y -ss "$t" -i "$vid" -frames:v 1 -vf "scale=360:-2:flags=lanczos" "$out/t$(printf '%05.1f' "$t").png"
done
[ -n "$cover" ] && magick "$cover" -resize 360x "$out/t-cover.png"
files=("$out"/t*.png)
i=0; n=0
while [ $i -lt ${#files[@]} ]; do
  chunk=("${files[@]:$i:3}")
  args=()
  for f in "${chunk[@]}"; do args+=(-label "$(basename "$f" .png | sed 's/^t//')" "$f"); done
  magick montage "${args[@]}" -tile 3x1 -geometry +6+6 -pointsize 18 -background '#111' -fill '#fff' "$out/sheet-$n.png"
  q=60; magick "$out/sheet-$n.png" -strip -quality $q "$out/sheet-$n.jpg"
  while [ "$(stat -f%z "$out/sheet-$n.jpg")" -gt 50000 ] && [ $q -gt 20 ]; do q=$((q-6)); magick "$out/sheet-$n.png" -strip -quality $q "$out/sheet-$n.jpg"; done
  i=$((i+3)); n=$((n+1))
done
ls -la "$out"/sheet-*.jpg

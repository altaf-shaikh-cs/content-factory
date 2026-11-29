#!/usr/bin/env bash
# The pilot: one beat of the real composition in 2-3 variants, side by side at phone scale, before any
# full render (learnings-video-hNloCGGXRi0 item 5). Variants are index.html with window.REEL_VARIANT set;
# index.html reads it (A is the default, the winner). Rendered by HyperFrames' own seek (hyperframes compare).
# usage: bash pilot.sh [t1 t2]   -> exports/pilot-3b-v3.png (360 px a column, one row per time)
set -euo pipefail
cd "$(dirname "$0")"
export DO_NOT_TRACK=1 HYPERFRAMES_TELEMETRY=0
HF=${HF:-npx --yes hyperframes@0.8.128}
[ -x "$HOME/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes" ] && HF="$HOME/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes"
bash prep.sh >/dev/null
T1=${1:-41.00}; T2=${2:-42.75}
L="A - hug box / phrase karaoke / icon markers,B - hug box / word marker / dot ticks,C - full-width bar / thick line / icon markers"
trap 'rm -f pilot-A.html pilot-B.html pilot-C.html renders/pilot-r*.png renders/pilot-hdr.png' EXIT
for v in A B C; do
  sed "s#<script src=\"assets/timeline.js\"></script>#<script>window.REEL_VARIANT=\"$v\";</script><script src=\"assets/timeline.js\"></script>#" index.html > "pilot-$v.html"
done
i=0
for t in "$T1" "$T2"; do
  i=$((i+1))
  $HF compare pilot-A.html pilot-B.html pilot-C.html --at "$t" --labels "$L" --cols 3 --out "renders/pilot-r$i-full.png" >/dev/null
  magick "renders/pilot-r$i-full.png" -resize 1104x "renders/pilot-r$i.png"
done
magick -size 1104x64 xc:'#111' -fill '#fff' -font Helvetica -pointsize 22 \
  -annotate +14+40 "Reel v3 pilot, beat 3b at phone scale (360 px a column). Rows: $T1 s, $T2 s. Winner: A" renders/pilot-hdr.png
magick renders/pilot-hdr.png renders/pilot-r1.png renders/pilot-r2.png -append +repage -depth 8 exports/pilot-3b-v3.png
echo "pilot: exports/pilot-3b-v3.png"

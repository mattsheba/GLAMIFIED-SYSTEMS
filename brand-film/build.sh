#!/usr/bin/env bash
# Rebuild the film after editing index.html:  SKILL=/path/to/motionmaxxing/skills/motionmaxxing ./build.sh [draft|final|plates]
# The "cut" plates are the film's own frames, frozen at each slice, so they must be re-baked when a scene changes.
set -euo pipefail; cd "$(dirname "$0")"; export SKILL; R="node $SKILL/scripts/render.mjs"; T=$(mktemp -d)
sed "s#<script>#<script>window.PLATES=1;#" index.html > .plates.html; trap 'rm -f .plates.html' EXIT
bake(){ $R .plates.html --still "$1" "$T" >/dev/null; ffmpeg -v error -y -i "$(ls -t "$T"/still_*.png | head -1)" -q:v 2 "assets/$2.jpg"; }
bake 2.3667 cut1; bake 9.5667 cut2; bake 14.9667 cut3; bake 22.7667 cut4
case "${1:-draft}" in
 plates) ;;
 draft) ./render_parallel.sh draft.mp4 audio/mix.wav --scale 0.5;;
 final) python3 score.py; python3 "$SKILL/scripts/mix.py" --duration 27.6 --music audio/score.wav --music-gain 0 --tp -2.5 --out audio/mix.wav
        ./render_parallel.sh glamified-blank-line.mp4 audio/mix.wav --shutter 180 --subframes 8;;
esac

#!/usr/bin/env bash
# render_parallel.sh out.mp4 audio.wav [render.mjs flags...]: renders segments side by side (cut at hard cuts), joins them, adds sound.
set -euo pipefail; cd "$(dirname "$0")"; OUT=$1; AUD=$2; shift 2; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
P=(0 9.6 19.8 22.8 24.2 25.8 27.6); pids=()
for i in 0 1 2 3 4 5; do node "$SKILL/scripts/render.mjs" index.html "$T/s$i.mp4" --from ${P[$i]} --to ${P[$((i+1))]} "$@" >"$T/$i.log" 2>&1 & pids+=($!); echo "file $T/s$i.mp4" >>"$T/l.txt"; done
for i in 0 1 2 3 4 5; do wait ${pids[$i]} || { tail -5 "$T/$i.log"; exit 1; }; done
ffmpeg -v error -y -f concat -safe 0 -i "$T/l.txt" -i "$AUD" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -t 27.6 "$OUT"
cp "$T/s0.mp4.events.json" "$OUT.events.json"; ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,width,height -of csv=p=0 "$OUT"

#!/usr/bin/env bash
# Owner's standing rule (2026-12-31): every final video opens on its 9:16 thumbnail for 0.4 s (12 frames)
# and carries it as embedded cover art, so it can be picked as the TikTok/IG cover.
#   prepend_cover.sh <project>/renders/<name>-final.mp4 <project>/thumbnail/cover_916.jpg
# Keeps the plain render next to it as <name>-final-nocover.mp4 (local only; commit just the final).
set -euo pipefail
V="$1"; C="$2"; HOLD="${3:-0.4}"
B="${V%.mp4}"; RAW="${B}-nocover.mp4"; TMP="${B}-tmp.mp4"
[ -f "$RAW" ] || cp "$V" "$RAW"
SR=$(ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate -of csv=p=0 "$RAW")
ffmpeg -loglevel error -y -loop 1 -framerate 30 -t "$HOLD" -i "$C" -f lavfi -t "$HOLD" -i anullsrc=r=$SR:cl=stereo -i "$RAW" \
  -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[c];[2:v]setsar=1,fps=30,format=yuv420p[m];[c][1:a][m][2:a]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 16 -preset slow -g 30 -pix_fmt yuv420p -c:a aac -b:a 256k -ar "$SR" -movflags +faststart "$TMP"
ffmpeg -loglevel error -y -i "$TMP" -i "$C" -map 0 -map 1 -c copy -disposition:v:1 attached_pic -movflags +faststart "$V"
rm -f "$TMP"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"

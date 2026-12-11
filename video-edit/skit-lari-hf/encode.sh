#!/bin/bash
# Encode a HyperFrames render: scale, 30 fps x264, loudness to about -14 LUFS (measured gain + limiter, no dynamic loudnorm).
# usage: encode.sh raw.mp4 out.mp4 WIDTH HEIGHT CRF [TARGET_LUFS_BEFORE_LIMITER, default -14.2]
IN=$1; OUT=$2; W=$3; H=$4; CRF=$5; TGT=${6:--14.2}
I=$(ffmpeg -hide_banner -i "$IN" -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round($TGT - ($I), 2))")
ffmpeg -v error -y -i "$IN" -vf "scale=$W:$H:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -crf $CRF -preset slow -profile:v high -movflags +faststart \
  -af "volume=${G}dB,alimiter=limit=0.75:attack=3:release=60:level=disabled" -ar 48000 -c:a aac -b:a 192k "$OUT"
echo "in $I LUFS gain $G -> $(ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E '^\s+(I:|Peak:)' | tail -2 | tr -s ' ' | tr '\n' ' ')"

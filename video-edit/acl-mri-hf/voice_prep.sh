#!/bin/bash
# Phone takes are recorded very quiet (-37..-39 LUFS). Lift each proxy's voice to -16 LUFS so takes match and the music
# and SFX sit under the voice: high-pass, light FFT denoise, gentle compression, then 2-pass loudnorm. Video is copied.
# usage: voice_prep.sh <footage_dir> CLIP...
D=$1; shift
for c in "$@"; do
  IN=$D/$c.mp4; TMP=$D/$c.voice.mp4
  PRE="highpass=f=80,afftdn=nf=-30,acompressor=threshold=-30dB:ratio=3:attack=5:release=120:makeup=8"
  J=$(ffmpeg -hide_banner -i $IN -af "$PRE,loudnorm=I=-16:TP=-1.5:LRA=9:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
  g(){ echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
  ffmpeg -v error -y -i $IN -c:v copy -af "$PRE,loudnorm=I=-16:TP=-1.5:LRA=9:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" \
         -ar 48000 -c:a aac -b:a 192k $TMP && mv $TMP $IN
  echo "$c $(ffmpeg -hide_banner -i $IN -af ebur128=peak=true -f null - 2>&1 | grep -E '^\s+(I:|Peak:)' | tail -2 | tr -s ' ' | tr '\n' ' ')"
done

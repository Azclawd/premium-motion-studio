#!/usr/bin/env bash
# Light sharpen for a soft (prepared) clip, plus a 100 % crop still to check for halos.
#   bash sharpen.sh in.mp4 out_s.mp4 [strength]      strength: cas amount, default 0.7
# Check the crop still at full size: halos around edges mean it is too strong; replace the shot instead.
set -euo pipefail
IN="$1"; OUT="$2"; K="${3:-0.7}"
ffmpeg -v error -y -i "$IN" -vf "cas=${K},unsharp=5:5:0.5:5:5:0" -c:v libx264 -preset slow -crf 13 -pix_fmt yuv420p -an "$OUT"
ffmpeg -v error -y -ss 1 -i "$OUT" -vf "crop=540:540:(iw-540)/2:(ih-540)/3" -frames:v 1 "${OUT%.*}_crop.jpg"
echo "wrote $OUT and ${OUT%.*}_crop.jpg (inspect at 100 % for halos)"

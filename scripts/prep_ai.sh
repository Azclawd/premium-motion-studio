#!/usr/bin/env bash
# AI clip prep: Real-ESRGAN x2 (realesr-animevideov3) -> RIFE v4.6 to 60 fps -> graded 1080x1920 master.
#
#   bash prep_ai.sh <source.mp4> <out.mp4> [start_s] [speed]
#     speed < 1 bakes in a slow-motion (e.g. 0.75). Default 1.
#   env: AI_TOOLS (default ~/.premium-motion-studio/aitools, holds esrgan/ and rife/)
#        GRADE=std|warm|none   W=1080 H=1920   SRC_FPS (auto-detected)
#
# Why: AI video tools often deliver 720p / 24 fps. Upscaling and interpolating to 60 fps means slowed
# playback never repeats frames and zooms stay sharp. Never use ffmpeg minterpolate for this (it warps).
set -euo pipefail
SRC="$1"; OUT="$2"; SS="${3:-0}"; SPEED="${4:-1}"
A="${AI_TOOLS:-$HOME/.premium-motion-studio/aitools}"
W_="${W:-1080}"; H_="${H:-1920}"; GRADE="${GRADE:-std}"
ESR="$A/esrgan/realesrgan-ncnn-vulkan"
RIFE_DIR="$(dirname "$(ls "$A"/rife/*/rife-ncnn-vulkan | head -1)")"
[ -x "$ESR" ] && [ -x "$RIFE_DIR/rife-ncnn-vulkan" ] || { echo "AI tools missing: run scripts/install_deps.sh"; exit 1; }

case "$GRADE" in
  std)  G="eq=contrast=1.04:saturation=0.92:gamma=1.02,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02,vignette=PI/5," ;;
  warm) G="eq=contrast=1.04:saturation=0.92:gamma=1.02,colorbalance=rs=0.05:gs=0.01:bs=-0.04:rm=0.04:bm=-0.03,vignette=PI/5," ;;
  *)    G="" ;;
esac
FPS="${SRC_FPS:-$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$SRC" </dev/null | python3 -c 'import sys;n,d=sys.stdin.read().strip().split("/");print(round(int(n)/int(d),3))')}"

T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
mkdir -p "$T/in" "$T/up" "$T/rife" "$(dirname "$OUT")"
ffmpeg -nostdin -v error -y -ss "$SS" -i "$SRC" -an -fps_mode passthrough "$T/in/%05d.png"
n=$(ls "$T/in" | wc -l | tr -d ' ')
(cd "$A/esrgan" && ./realesrgan-ncnn-vulkan </dev/null -i "$T/in" -o "$T/up" -n realesr-animevideov3 -s 2 -f png >/dev/null 2>&1)
target=$(python3 -c "print(round($n*60/$FPS/$SPEED))")
(cd "$RIFE_DIR" && ./rife-ncnn-vulkan </dev/null -i "$T/up" -o "$T/rife" -m rife-v4.6 -n "$target" -f %05d.png >/dev/null 2>&1)
ffmpeg -nostdin -v error -y -framerate 60 -i "$T/rife/%05d.png" \
  -vf "scale=${W_}:${H_}:force_original_aspect_ratio=increase,crop=${W_}:${H_},${G}cas=0.25,format=yuv420p" \
  -c:v libx264 -preset slow -crf 14 -tune film "$OUT"
echo "$(basename "$OUT")  src_frames=$n  out_frames=$target  $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT" </dev/null)s"

#!/usr/bin/env bash
# Finish a rendered film: loudness-normalise the master, make a phone-review copy and a contact sheet,
# and run the QA gate on both.
#
#   bash finish.sh raw.mp4 out_dir name [--ui] [--cbr KBPS]
#     --ui        pure UI / motion-graphics film (QA gate UI mode)
#     --cbr KBPS  re-encode the master video at constant bitrate (flat UI/stage films fall below
#                 10 Mbps at any crf; render a lossless/ProRes raw for best results)
#   env: LUFS (default -13.0), PHONE_MB (phone copy size cap, default 28)
# Output: out_dir/name.mp4, out_dir/phone/name_phone.mp4, out_dir/sheets/name.jpg
set -euo pipefail
RAW="$1"; DIR="$2"; NAME="$3"; shift 3
UI=""; CBR=""
while [ $# -gt 0 ]; do case "$1" in --ui) UI="--ui" ;; --cbr) CBR="$2"; shift ;; esac; shift; done
HERE="$(cd "$(dirname "$0")" && pwd)"
LUFS="${LUFS:--13.0}"; CAP="${PHONE_MB:-28}"
mkdir -p "$DIR/phone" "$DIR/sheets"
M="$DIR/$NAME.mp4"; P="$DIR/phone/${NAME}_phone.mp4"

if [ -n "$CBR" ]; then
  V=(-c:v libx264 -preset slow -tune film -b:v "${CBR}k" -minrate "${CBR}k" -maxrate "${CBR}k" -bufsize "$((CBR*2))k" -x264-params nal-hrd=cbr -pix_fmt yuv420p)
else
  V=(-c:v copy)
fi
ffmpeg -v error -y -i "$RAW" "${V[@]}" -af "loudnorm=I=${LUFS}:TP=-1.6:LRA=9" -c:a aac -b:a 256k -ar 48000 "$M"

dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$M")
kb=$(python3 -c "print(max(7200, min(10000, int($CAP*8192/$dur) - 200)))")
# phone copy: CBR video; the master's audio is copied (re-encoding AAC can push true peak back over)
ffmpeg -v error -y -i "$M" -map 0:v -map 0:a -c:v libx264 -preset slow -tune film -b:v "${kb}k" -minrate "${kb}k" -maxrate "${kb}k" \
  -bufsize "$((kb*2))k" -x264-params nal-hrd=cbr -pix_fmt yuv420p -c:a copy "$P"
ffmpeg -v error -y -i "$M" -vf "fps=1,scale=150:-1,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=13:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=13x6:padding=3:color=white" -frames:v 1 "$DIR/sheets/$NAME.jpg" 2>/dev/null \
  || ffmpeg -v error -y -i "$M" -vf "fps=1,scale=150:-1,tile=13x6:padding=3" -frames:v 1 "$DIR/sheets/$NAME.jpg"
python3 "$HERE/qa_gate.py" "$M" "$P" $UI

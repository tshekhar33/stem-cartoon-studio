#!/bin/sh
# Mux a v2 render with the ORIGINAL narration, untouched (no music bed, no effects, no loudness change), then run the checks.
# usage: sh finish_v2.sh <render.mp4> <out.mp4>
# (chasing_pi/finalize.py is not used: it adds the shorts_sound bed, which this version must not have.)
set -e
cd "$(dirname "$0")"
IN=$1; OUT=$2; QA=${OUT%.mp4}.qa.txt
ffmpeg -v error -y -i "$IN" -i audio/source/antigravity_vo.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 44100 \
       -shortest -movflags +faststart "$OUT"
{
echo "file: $OUT"
ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate,nb_frames -of compact "$OUT"
ffprobe -v error -show_entries format=duration -of compact "$OUT"
echo "decode errors: $(ffmpeg -v error -i "$OUT" -f null - 2>&1 | wc -l)"
echo "still holds >= 2.5 s: $(ffmpeg -nostats -i "$OUT" -vf freezedetect=n=0.00003:d=2.5 -map 0:v -f null - 2>&1 | grep -c freeze_start || true)"
echo "loudness (output):"; ffmpeg -nostats -i "$OUT" -map 0:a -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E "I:|LRA:|Peak:"
echo "loudness (source narration):"; ffmpeg -nostats -i audio/source/antigravity_vo.wav -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E "I:|LRA:|Peak:"
echo "border check:"; python3 ../../tools/border_check.py "$OUT" || true
echo "safe zone (whole frame, informational: the original's layout puts tick labels and the curve in the margins):"
python3 ../../tools/safe_zone_check.py "$OUT" --bg '#080C19' --fps 2 2>&1 | tail -6 || true
echo "sha256: $(sha256sum "$OUT" | cut -d' ' -f1)"
} | tee "$QA"

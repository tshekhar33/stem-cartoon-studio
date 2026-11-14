#!/usr/bin/env bash
# Render the narration-locked chapters, each into its own media dir.
#
#   RES=854,480 JOBS=4 tools/render_chapters.sh OUT_MEDIA_DIR [Scene ...]
#
# With no scenes listed, all seventeen are rendered. RES=1920,1080 for the master.
# Each chapter logs to OUT_MEDIA_DIR/<Scene>.log; the summary prints the
# CHAPTER-FRAMES check and every CUE-OVERRUN the chapter clock reported.
set -u
src="$(cd "$(dirname "$0")/../src" && pwd)"
mkdir -p "$1"
out="$(cd "$1" && pwd)"
shift
MANIM="${MANIM:-$HOME/.venv-manim/bin/manim}"
RES="${RES:-854,480}"
JOBS="${JOBS:-4}"
ALL="S01Hook S02Promise S03Euler S04Product S05Smooth S06Arrows S07Spiral S08Zeros S09Line
S10Waves S11Growth S12Strip S13Papers S14TwoWalls S15Buys S16Limits S17Gap"
scenes="${*:-$ALL}"

render() {
  local s="$1" m
  case "$s" in
    S0[1-5]*) m=scenes_a.py ;;
    S0[6-9]*) m=scenes_b.py ;;
    S1[0-3]*) m=scenes_c.py ;;
    *) m=scenes_d.py ;;
  esac
  local t0=$SECONDS
  (cd "$src" && "$MANIM" -r "$RES" --fps 30 --disable_caching --progress_bar none \
      --media_dir "$out/$s" -o "$s.mp4" "$m" "$s") > "$out/$s.log" 2>&1
  echo "EXIT $? after $((SECONDS - t0))s" >> "$out/$s.log"
}
export -f render
export src out MANIM RES

printf '%s\n' $scenes | xargs -P "$JOBS" -I{} bash -c 'render {}'

for s in $scenes; do
  printf '%-14s %s\n' "$s" "$(grep -hE 'CHAPTER-FRAMES|^EXIT' "$out/$s.log" | tr '\n' ' ')"
  grep -hE 'CUE-OVERRUN|CHAPTER-OVERRUN|Error' "$out/$s.log" | sed 's/^/    /'
done

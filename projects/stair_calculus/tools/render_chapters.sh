#!/usr/bin/env bash
# Render the narration-locked chapters, each into its own media dir.
#   RES=854,480 JOBS=4 tools/render_chapters.sh OUT_MEDIA_DIR [Scene ...]
set -u
src="$(cd "$(dirname "$0")/../src" && pwd)"
mkdir -p "$1"
out="$(cd "$1" && pwd)"
shift
MANIM="${MANIM:-$HOME/.venv-manim/bin/manim}"
RES="${RES:-854,480}"
JOBS="${JOBS:-4}"
ALL="S01Hook S02Area S03Graphics S04SuperE S05Doubling S06Limit S07Fibonacci S08Climb S09SumOne S10SumTwo S11Golden S12Narayana S13Family"
scenes="${*:-$ALL}"
render() {
  local s="$1" t0=$SECONDS
  (cd "$src" && "$MANIM" -r "$RES" --fps 30 --disable_caching --progress_bar none \
      --media_dir "$out/$s" -o "$s.mp4" scenes.py "$s") > "$out/$s.log" 2>&1
  echo "EXIT $? after $((SECONDS - t0))s" >> "$out/$s.log"
}
export -f render
export src out MANIM RES
printf '%s\n' $scenes | xargs -P "$JOBS" -I{} bash -c 'render {}'
for s in $scenes; do
  printf '%-12s %s\n' "$s" "$(grep -hE 'CHAPTER-FRAMES|^EXIT' "$out/$s.log" | tr '\n' ' ')"
  grep -hE 'CUE-OVERRUN|CHAPTER-OVERRUN|Error|Traceback' "$out/$s.log" | sed 's/^/    /'
done

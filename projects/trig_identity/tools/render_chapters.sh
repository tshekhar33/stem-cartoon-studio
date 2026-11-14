#!/usr/bin/env bash
# Render the narration-locked chapters, each into its own media dir.
#
#   RES=854,480 JOBS=4 tools/render_chapters.sh OUT_MEDIA_DIR [Scene ...]
#
# With no scenes listed, all sixteen are rendered. RES=1920,1080 for the master.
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
ALL="S01Hook S02Stakes S03Triangle S04Pythagoras S05Cut S06Rule S07Searched S08Board2016 S09Twin
S10Board2019 S11Rename S12TryIt S13Solution S14Board2015 S15Half S16Close"
scenes="${*:-$ALL}"

render() {
  local s="$1" m
  case "$s" in
    S0[1-6]*) m=scenes_a.py ;;
    S0[7-9]*|S1[01]*) m=scenes_b.py ;;
    *) m=scenes_c.py ;;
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

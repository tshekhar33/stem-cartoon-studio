#!/bin/bash
# Render every chapter, pad/trim each to its exact frame span, concatenate (+3-frame motion blur).
# usage: tools/build.sh proof|master   (proof = 960x540@30, master = 1920x1080@60)
set -e
cd "$(dirname "$0")/.."
MODE=${1:-proof}
if [ "$MODE" = master ]; then RES=1920,1080; FPS=60; else RES=960,540; FPS=30; fi
WORK=${WORK:-/tmp/geometry_rules_long_$MODE}; mkdir -p "$WORK"
CH=(Open Rule1 Rule2 Rule3 Rule4 Rule5 Rule6 Rule7 Finale)
render() { manim -r $RES --fps $FPS --disable_caching --media_dir "$WORK/m_$1" --progress_bar none -v WARNING scene.py $1 > "$WORK/log_$1.txt" 2>&1 || { echo "FAIL $1"; tail -5 "$WORK/log_$1.txt"; exit 1; }; }
export -f render; export RES FPS WORK
printf '%s\n' ${CHAPTERS:-${CH[@]}} | xargs -P ${JOBS:-3} -I{} bash -c 'render {}'
# exact frame counts from the chapter boundaries
python3 - "$FPS" "$WORK" <<'PY'
import sys, json
from pathlib import Path
fps=int(sys.argv[1]); work=Path(sys.argv[2])
tl=json.load(open('audio/timeline.json')); MF=60
q=lambda t: round(t*MF)/MF
B=[q(c['start']) for c in tl['chapters']]+[q(tl['lines'][-1]['end']+.95)]
names=['Open','Rule1','Rule2','Rule3','Rule4','Rule5','Rule6','Rule7','Finale']
inp=[]; fil=[]
for k,n in enumerate(names):
    f0=round(B[k]*fps); f1=round(B[k+1]*fps)
    res=f'{1080 if fps==60 else 540}p{fps}'
    inp+=['-i',str(work/f'm_{n}/videos/scene/{res}/{n}.mp4')]
    fil.append(f'[{k}:v]tpad=stop_mode=clone:stop_duration=2,trim=end_frame={f1-f0},setpts=PTS-STARTPTS[v{k}]')
fil.append(''.join(f'[v{k}]' for k in range(len(names)))+f"concat=n={len(names)}:v=1:a=0,tmix=frames=3:weights='1 2 1'[v]")
(work/'concat_args.json').write_text(json.dumps({'inputs':inp,'filter':';'.join(fil),'frames':round(B[-1]*fps),'duration':B[-1]}))
print('frames',round(B[-1]*fps),'duration',B[-1])
PY
python3 - "$WORK" <<'PY'
import json, subprocess, sys
w=sys.argv[1]; a=json.load(open(f'{w}/concat_args.json'))
cmd=['ffmpeg','-v','error','-y',*a['inputs'],'-filter_complex',a['filter'],'-map','[v]','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p',f'{w}/video.mp4']
subprocess.run(cmd,check=True); print('video ->',f'{w}/video.mp4')
PY

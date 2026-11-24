"""Assemble the 31 s dark-style test (S01Hook + S02Fold) with the reference post look.

    ~/.venv-manim/bin/python tools/assemble_dark_test.py MEDIA_DIR VOICE.mp3 OUT.mp4

Picture: the two chapters, then a soft bloom (blurred copy screened over the frame) and a radial
vignette, then the reference chapter change: a 0.45 s fade to the empty canvas and a 0.8 s rest.
Sound: the owner's delivered voice (pauses inserted by tools/edit_voice.py, the file itself is never
changed), dry, no music bed, only the bell, chime and whoosh cues, mastered to -14 LUFS / -1 dBTP.
"""
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
sys.path.insert(0, str(HERE))
from chapter import BOUNDS  # noqa: E402
import sfx as SFX  # noqa: E402

END = BOUNDS["S02Fold"][1]
FADE, REST = 0.45, 0.8
TOTAL = END + REST
BG = "0x08080B"


def run(cmd):
    subprocess.run(cmd, check=True)


def main(media, voice, out):
    media, out = pathlib.Path(media), pathlib.Path(out)
    clips = [sorted(media.glob(f"{s}/videos/*/*/{s}.mp4"))[0] for s in ("S01Hook", "S02Fold")]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        lst = tmp / "l.txt"
        lst.write_text("".join(f"file '{c}'\n" for c in clips))
        look = (f"format=gbrp,split[a][b];[b]gblur=sigma=7[g];[a][g]blend=all_mode=screen:all_opacity=0.55,"
                f"vignette=angle=PI/4.6,format=yuv420p,fade=t=out:st={END - FADE:.3f}:d={FADE}:color={BG},"
                f"tpad=stop_mode=add:stop_duration={REST}:color={BG}")
        video = tmp / "v.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-vf", look,
             "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-an",
             str(video)])
        wav = tmp / "voice.wav"
        run([sys.executable, str(HERE / "edit_voice.py"), voice, str(wav)])
        fx = tmp / "fx.wav"
        cues, _ = SFX.build(media, fx, TOTAL)
        print(f"{len(cues)} sound cues: " + ", ".join(f"{t:.2f}s {k}" for t, k, _, _ in cues))
        mix = (f"[0:a]atrim=0:{END:.4f},afade=t=out:st={END - 0.15:.4f}:d=0.15,"
               f"aformat=channel_layouts=mono,pan=stereo|c0=c0|c1=c0,apad=whole_dur={TOTAL:.4f}[v];"
               f"[1:a]atrim=0:{TOTAL:.4f}[s];[v][s]amix=inputs=2:normalize=0:duration=first,"
               f"loudnorm=I=-14:TP=-1.0:LRA=7,aresample=48000")
        audio = tmp / "a.m4a"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-i", str(fx), "-filter_complex", mix,
             "-c:a", "aac", "-b:a", "192k", str(audio)])
        out.parent.mkdir(parents=True, exist_ok=True)
        run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a",
             "-c", "copy", "-t", f"{TOTAL:.4f}", "-movflags", "+faststart", str(out)])
    print("wrote", out)


if __name__ == "__main__":
    main(*sys.argv[1:4])

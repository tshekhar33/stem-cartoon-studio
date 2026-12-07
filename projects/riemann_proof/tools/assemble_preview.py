"""Assemble the film: chapters + reference post look, the owner's voice, soft SFX, -14 LUFS.

    ~/.venv-manim/bin/python tools/assemble_preview.py MEDIA_DIR VOICE.wav OUT.mp4 [--no-sfx]

Picture: concat of the eight chapters, then bloom (blurred copy screened over, in RGB), vignette and
light grain (style_study/DESIGN_BOOK.md section 7). Sound: the delivered recording unchanged (mono to
both channels at unity), the synthesised cues from the scene logs (tools/sfx.py), no music bed,
loudness-normalised to -14 LUFS / -1 dBTP.
"""
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
sys.path.insert(0, str(HERE))
from chapter import NAMES, FILM_END, LAST_WORD  # noqa: E402
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402


def run(cmd):
    subprocess.run(cmd, check=True)


def main(media, voice, out, use_sfx=True, use_music=True):
    media, out = pathlib.Path(media), pathlib.Path(out)
    clips = [sorted(media.glob(f"{s}/videos/*/*/{s}.mp4"))[0] for s in NAMES]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        lst = tmp / "l.txt"
        lst.write_text("".join(f"file '{c}'\n" for c in clips))
        h = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=height",
                                "-of", "csv=p=0", str(clips[0])], capture_output=True, text=True).stdout.strip())
        sigma = 6 * h / 480        # same bloom radius relative to the frame at any resolution
        look = (f"format=gbrp,split[a][b];[b]gblur=sigma={sigma:.1f}[g];[a][g]blend=all_mode=screen:all_opacity=0.5,"
                "vignette=angle=PI/4.6,noise=alls=3:allf=t,format=yuv420p")
        # the moving grain (noise allf=t) makes CRF 16 at 1080p run ~16 Mbps (635 MB for 5:14, over the 500 MB
        # shared-folder limit); cap the master at about YouTube's 1080p30 upload bitrate
        rate = [] if h <= 480 else ["-maxrate", "9M", "-bufsize", "18M"]
        video = tmp / "v.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-vf", look,
             "-c:v", "libx264", "-crf", "18", *rate, "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-an",
             str(video)])
        fx = tmp / "fx.wav"
        if use_sfx:
            cues, _ = SFX.build(media, fx, FILM_END)
            print(f"{len(cues)} sound cues")
        else:
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                 "-t", f"{FILM_END:.3f}", str(fx)])
        bed = tmp / "music.wav"
        if use_music:
            MUSIC.build(str(voice), str(bed), FILM_END, LAST_WORD)
            print("music bed: original synthesised pads, ducked under the voice")
        else:
            run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                 "-t", f"{FILM_END:.3f}", str(bed)])
        mix = (f"[0:a]aresample=48000,aformat=channel_layouts=mono,pan=stereo|c0=c0|c1=c0,"
               f"apad=whole_dur={FILM_END:.4f}[v];[1:a]atrim=0:{FILM_END:.4f}[s];[2:a]atrim=0:{FILM_END:.4f}[m];"
               f"[v][s][m]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.6:LRA=11,aresample=48000,"
               f"alimiter=limit=0.85:level=false")
        audio = tmp / "a.m4a"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(voice), "-i", str(fx), "-i", str(bed), "-filter_complex", mix,
             "-c:a", "aac", "-b:a", "192k", str(audio)])
        out.parent.mkdir(parents=True, exist_ok=True)
        run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a",
             "-c", "copy", "-movflags", "+faststart", str(out)])
    print("wrote", out)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:3], use_sfx="--no-sfx" not in sys.argv, use_music="--no-music" not in sys.argv)

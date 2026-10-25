"""Cut the sign-off out of the live video's voice-and-music track.

    ~/.venv-manim/bin/python tools/make_soundtrack.py SOURCE.(m4a|mp4) OUT.wav

The track runs 0 -> VOICE_CUT unchanged, then the music resumes at MUSIC_RESUME (after "Neutron
and Numbers. Making the complex simple.") with an equal-power crossfade of XFADE seconds, and
continues to the track's own end. The result is lossless 48 kHz stereo WAV, FILM_END long.
"""
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from chapter import VOICE_CUT, MUSIC_RESUME, XFADE, FILM_END  # noqa: E402


def main(src, out):
    graph = (f"[0:a]aresample=48000,atrim=0:{VOICE_CUT + XFADE / 2:.4f},asetpts=N/SR/TB[a];"
             f"[0:a]aresample=48000,atrim={MUSIC_RESUME - XFADE / 2:.4f},asetpts=N/SR/TB[b];"
             f"[a][b]acrossfade=d={XFADE:.3f}:c1=qsin:c2=qsin,apad=whole_dur={FILM_END:.4f}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", graph,
                    "-t", f"{FILM_END:.4f}", "-c:a", "pcm_s16le", out], check=True)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out],
                       check=True, capture_output=True, text=True).stdout.strip()
    print(f"wrote {out}: {d} s (film {FILM_END:.4f} s); cut {VOICE_CUT} -> resume {MUSIC_RESUME}, xfade {XFADE}")


if __name__ == "__main__":
    main(*sys.argv[1:3])

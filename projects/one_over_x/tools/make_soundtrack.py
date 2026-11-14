"""Cut the sign-off out of the live video's voice-and-music track.

    ~/.venv-manim/bin/python tools/make_soundtrack.py SOURCE.(m4a|wav) OUT.wav [--tail TAIL --tail-db -12]

The track runs 0 -> VOICE_CUT unchanged, then the music resumes at MUSIC_RESUME (after "Neutron
and Numbers. Making the complex simple.") with an equal-power crossfade of XFADE seconds, and
continues to the track's own end. With --tail, the music after the cut comes from TAIL instead
(the unprocessed track, since tools/reduce_music.py would treat a bed with no voice as all pad),
turned by --tail-db to sit at the level of the reduced bed and faded out over the last 3 s.
The result is lossless 48 kHz stereo WAV, FILM_END long.
"""
import argparse
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from chapter import VOICE_CUT, MUSIC_RESUME, XFADE, FILM_END  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--tail", help="source of the music after the cut (default: SOURCE)")
    ap.add_argument("--tail-db", type=float, default=0.0)
    a = ap.parse_args()
    tail = a.tail or a.src
    fade = (f",afade=t=out:st={FILM_END - 3.0:.4f}:d=3" if a.tail else "")      # on the whole track
    graph = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{VOICE_CUT + XFADE / 2:.4f},"
             f"asetpts=N/SR/TB[a];"
             f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim={MUSIC_RESUME - XFADE / 2:.4f},"
             f"asetpts=N/SR/TB,volume={a.tail_db:.2f}dB[b];"
             f"[a][b]acrossfade=d={XFADE:.3f}:c1=qsin:c2=qsin,apad=whole_dur={FILM_END:.4f}{fade}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.src, "-i", tail, "-filter_complex", graph,
                    "-t", f"{FILM_END:.4f}", "-c:a", "pcm_s16le", a.out], check=True)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.out],
                       check=True, capture_output=True, text=True).stdout.strip()
    print(f"wrote {a.out}: {d} s (film {FILM_END:.4f} s); cut {VOICE_CUT} -> resume {MUSIC_RESUME}, "
          f"xfade {XFADE}, tail {tail} {a.tail_db:+.1f} dB")


if __name__ == "__main__":
    main()

"""Join the rendered chapters and lay the voiceover and the sound effects under them.

    ~/.venv-manim/bin/python tools/assemble_preview.py MEDIA_DIR VOICEOVER.wav OUT.mp4 [--no-sfx]

1. finds the chapter clips in MEDIA_DIR (as written by render_chapters.sh) and checks
   each one's frame count against the chapter clock;
2. concatenates them into one H.264 stream (CRF 18);
3. builds the sound-effect track from the scenes' SFX-CUE logs (tools/sfx.py, written next to
   OUT as <name>_sfx.wav);
4. masters the mix to -16 LUFS integrated with true peak <= -1.5 dBTP: the voice gets one static
   gentle compressor on the delivered level (2:1 above -16 dBFS, 5 ms attack, which takes the edge
   off the loudest syllables so the limiter has less to do) and one static gain, the effects are
   added at their own fixed
   levels, then a look-ahead limiter (5 ms attack, latency compensated so sync is untouched), all
   at 192 kHz so inter-sample peaks are caught; the voice gain is refined until the encoded result
   lands within 0.2 LU of the target. The mix is padded to the film length and encoded AAC 48 kHz
   stereo;
5. muxes both and prints the measured loudness of the result.
The voiceover file itself is never modified.
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from chapter import BOUNDS, FILM_END  # noqa: E402
from theme import FPS  # noqa: E402
import sfx as SFX  # noqa: E402

TARGET_I, TARGET_TP = -16.0, -1.5
LIMIT_DB = -2.3   # sample-peak ceiling at 192 kHz; leaves room for AAC overshoot


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)


def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a", "-af",
             "ebur128=peak=true", "-f", "null", "-"]).stderr
    i_lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    lra = float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
    return i_lufs, tp, lra


def master_audio(voice, out, gain_db, fx=None):
    # duplicate the mono voice into both channels at unity: an implicit "-ac 2" upmix puts it 3 dB
    # down in each channel, so the limiter would cut 3 dB deeper than the true-peak target needs
    v = (f"[0:a]aformat=channel_layouts=mono,pan=stereo|c0=c0|c1=c0,aresample=192000,"
         f"acompressor=threshold=0.158:ratio=2:attack=5:release=80:knee=6,volume={gain_db:.2f}dB,"
         f"apad=whole_dur={FILM_END:.4f}[v]")
    lim = (f"alimiter=limit={10 ** (LIMIT_DB / 20):.4f}:attack=5:release=60:level=false:latency=true,"
           f"aresample=48000")
    if fx is not None:
        graph = f"{v};[1:a]aresample=192000[s];[v][s]amix=inputs=2:normalize=0:duration=first,{lim}"
        ins = ["-i", str(voice), "-i", str(fx)]
    else:
        graph = f"{v};[v]{lim}"
        ins = ["-i", str(voice)]
    run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", graph,
         "-c:a", "aac", "-b:a", "192k", "-t", f"{FILM_END:.4f}", str(out)])
    return loudness(out)


def frames(clip):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
               "-show_entries", "stream=nb_read_frames,width,height,r_frame_rate",
               "-of", "json", str(clip)]).stdout
    s = json.loads(out)["streams"][0]
    return int(s["nb_read_frames"]), (s["width"], s["height"], s["r_frame_rate"])


def main(media, voice, out, use_fx=True):
    media, voice, out = pathlib.Path(media), pathlib.Path(voice), pathlib.Path(out)
    clips, total, fmt0 = [], 0, None
    for scene, (a, b) in BOUNDS.items():
        hits = sorted(media.glob(f"{scene}/videos/*/*/{scene}.mp4"))
        if len(hits) != 1:
            sys.exit(f"{scene}: expected one clip under {media / scene}, found {len(hits)}")
        n, fmt = frames(hits[0])
        want = round(b * FPS) - round(a * FPS)
        fmt0 = fmt0 or fmt
        status = "ok" if n == want and fmt == fmt0 else "MISMATCH"
        print(f"{scene:14s} {n:5d} frames (clock {want:5d}) {fmt[0]}x{fmt[1]} @ {fmt[2]}  {status}")
        if status != "ok":
            sys.exit("frame count or format mismatch")
        clips.append(hits[0])
        total += n
    film = round(FILM_END * FPS)
    print(f"total {total} frames, film clock {film} ({FILM_END:.4f} s)")
    if total != film:
        sys.exit("total frame count does not match the film clock")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        lst = tmp / "list.txt"
        lst.write_text("".join(f"file '{c}'\n" for c in clips))
        video = tmp / "video.mp4"
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
             "-r", str(FPS), "-an", str(video)])

        i0, tp0, lra0 = loudness(voice)
        print(f"voiceover as delivered: {i0:.1f} LUFS, true peak {tp0:.1f} dBTP, LRA {lra0:.1f} LU")
        fx = None
        if use_fx:
            fx = out.with_name(out.stem + "_sfx.wav")
            out.parent.mkdir(parents=True, exist_ok=True)
            cues, _ = SFX.build(media, fx, FILM_END)
            fi, ftp, _ = loudness(fx)
            print(f"sound effects: {len(cues)} cues, {fi:.1f} LUFS, peak {ftp:.1f} dBTP -> {fx.name}")
        audio = tmp / "audio.m4a"
        gain = TARGET_I - i0
        for _ in range(5):
            i1, tp1, lra1 = master_audio(voice, audio, gain, fx)
            print(f"  gain {gain:+.2f} dB -> {i1:.1f} LUFS, true peak {tp1:.1f} dBTP, LRA {lra1:.1f} LU")
            if abs(i1 - TARGET_I) <= 0.2:
                break
            gain += TARGET_I - i1
        if tp1 > TARGET_TP:
            sys.exit(f"true peak {tp1} dBTP is above {TARGET_TP}")

        out.parent.mkdir(parents=True, exist_ok=True)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(audio),
             "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-t", f"{FILM_END:.4f}",
             "-movflags", "+faststart", str(out)])

    i2, tp2, lra2 = loudness(out)
    print(f"final mix: {i2:.1f} LUFS integrated, true peak {tp2:.1f} dBTP, LRA {lra2:.1f} LU")
    print(f"wrote {out}")


if __name__ == "__main__":
    main(*sys.argv[1:4], use_fx="--no-sfx" not in sys.argv)

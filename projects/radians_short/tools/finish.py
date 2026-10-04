"""Finish the Short: glow, lens vignette and chromatic split on the hits, then mux the soundtrack.

    ~/.venv-manim/bin/python tools/finish.py RAW.mp4 AUDIO.m4a OUT.mp4

RAW.mp4 is Manim's silent render (any 9:16 size). Effects scale with the frame height:
  glow       pixels brighter than ~55% are blurred and screened back over the frame
  split      red and blue channels pulled apart for a few frames on each hit (switch flip,
             the break, the answer, the 57x stamp, the stretch, the call to action)
  vignette   a gentle lens falloff toward the corners
Encodes H.264 High (CRF 16, closed 1 s GOP, yuv420p, BT.709) with AAC copied from AUDIO, and
moves the index to the front for streaming. No -shortest: the AAC stream starts at -21 ms
(encoder priming), and -shortest would cut the last 3 video frames.
"""
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import short_scene as sc  # noqa: E402

HITS = [(1 / 60, 0.12), (sc.T_BREAKS - 0.02, 0.16), (sc.T_HIT, 0.18), (sc.T_STAMP, 0.10),
        (sc.T_NOTOTHER, 0.12), (sc.T_CTA, 0.10)]


def probe_height(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=height", "-of", "csv=p=0", str(path)], capture_output=True, text=True,
                         check=True).stdout
    return int(out.strip())


def filtergraph(height):
    k = height / 1920
    sigma = 16 * k
    shift = max(1, round(6 * k))
    enable = "+".join(f"between(t,{t:.3f},{t + d:.3f})" for t, d in HITS)
    return (f"[0:v]format=gbrp,split=2[base][hl];"
            f"[hl]curves=all='0/0 0.6/0 1/1',gblur=sigma={sigma:.2f}:steps=3[glow];"
            f"[base][glow]blend=all_mode=screen:all_opacity=0.45,"
            f"rgbashift=rh=-{shift}:bh={shift}:enable='{enable}',"
            f"format=yuv444p,vignette=angle=0.42,format=yuv420p[v]")


def main(raw, audio, out):
    h = probe_height(raw)
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-i", str(audio),
           "-filter_complex", filtergraph(h), "-map", "[v]", "-map", "1:a",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
           "-g", "60", "-keyint_min", "60", "-sc_threshold", "0", "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-c:a", "copy", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print(out)


if __name__ == "__main__":
    main(*sys.argv[1:4])

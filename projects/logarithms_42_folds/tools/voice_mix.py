#!/usr/bin/env python3
"""Voice-first mix used by make_audio.py (long video) and make_short_audio.py (Short).
The voice is the reference. Stem loudness is measured (ffmpeg ebur128) and each stem is set relative to the voice:
music -20 dB / SFX -14 dB under speech, -12 / -8 dB in pauses; 150 ms look-ahead, gaps < 0.45 s bridged, 120 ms
down / 450 ms up with cosine-shaped ramps; per-hit ceilings 18 dB (music) and 12 dB (SFX) under the voice's 300 ms
level. Then two-pass loudnorm to the target (true-peak target sits below -1.5 dBTP because AAC adds ~0.8 dB)."""
import json, re, subprocess, wave
import numpy as np

SR = 48000

def lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])

def read_wav(p):
    with wave.open(str(p)) as w_:
        x = np.frombuffer(w_.readframes(w_.getnframes()), "<i2").astype(np.float32) / 32768
        return x.reshape(-1, w_.getnchannels()), w_.getframerate()

def write_wav(path, l, r):
    arr = np.clip(np.stack([l, r], 1), -1, 1)
    with wave.open(str(path), "wb") as w_:
        w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((arr * 32767).astype("<i2").tobytes())

def finalize(l, r, peak=0.92):
    m = max(1e-9, float(np.max(np.abs(np.concatenate([l, r])))))
    g = peak / m if m > peak else 1.0
    return l * g, r * g

def mix(vpath, bed_path, sfx_path, out_raw, out_final, n=None, target_lufs=-16.0, target_tp=-2.4):
    v, sr = read_wav(vpath); assert sr == SR and v.shape[1] == 1, "voice must be 48 kHz mono WAV"
    bst, _ = read_wav(bed_path); sst, _ = read_wav(sfx_path)
    N = n or len(bst)
    voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N, 0]
    VO_T, MUS_SPEECH, MUS_GAP, SFX_SPEECH, SFX_GAP = -16.0, -20.0, -12.0, -14.0, -8.0
    g = lambda db: 10 ** (db / 20)
    gv = g(VO_T - lufs(vpath))
    gb = g(VO_T + MUS_GAP - lufs(bed_path))
    gs = g(VO_T + SFX_GAP - lufs(sfx_path))
    bst = np.pad(bst, ((0, max(0, N - len(bst))), (0, 0)))[:N]; sst = np.pad(sst, ((0, max(0, N - len(sst))), (0, 0)))[:N]
    win = int(0.01 * SR); nw = N // win
    rms = np.sqrt(np.mean((voice[:nw * win] * gv).reshape(nw, win) ** 2, axis=1) + 1e-12)
    act = (20 * np.log10(rms) > -42.0).astype(np.float32)
    idx = np.flatnonzero(act)
    for a_, b_ in zip(idx[:-1], idx[1:]):
        if 1 < b_ - a_ <= 45: act[a_:b_] = 1.0
    la = 15; act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, np.float32)]))
    env = np.zeros(nw, np.float32); e = 0.0
    up, dn = 1 - np.exp(-1 / 12.0), 1 - np.exp(-1 / 45.0)
    for k in range(nw):
        e += (up if act[k] > e else dn) * (act[k] - e); env[k] = e
    env = 0.5 - 0.5 * np.cos(np.pi * np.clip(env, 0, 1))
    env = np.pad(np.repeat(env, win), (0, N - nw * win))
    bed_g = g((MUS_SPEECH - MUS_GAP) * env)
    sfx_g = g((SFX_SPEECH - SFX_GAP) * env)
    vl = voice * gv
    def ceiling(stem_mono, voice_mono, ceil_db, active):
        w2 = int(0.02 * SR); n2 = N // w2
        sdb = 10 * np.log10(np.mean(stem_mono[:n2 * w2].reshape(n2, w2) ** 2, 1) + 1e-12)
        vpow = np.mean(voice_mono[:n2 * w2].reshape(n2, w2) ** 2, 1)
        k = 15; vdb = 10 * np.log10(np.convolve(vpow, np.ones(k) / k, "same") + 1e-12)
        act2 = active[:n2 * w2].reshape(n2, w2).max(1)
        need = np.minimum(0.0, (vdb - ceil_db) - sdb) * act2
        gr = np.zeros(n2); e2 = 0.0
        for j in range(n2):
            e2 += (0.86 if need[j] < e2 else 0.065) * (need[j] - e2); gr[j] = e2
        gr = np.minimum(gr, np.convolve(need, np.ones(3) / 3, "same"))
        return np.pad(np.repeat(10 ** (gr / 20), w2), (0, N - n2 * w2), constant_values=1.0)
    bed_g = bed_g * ceiling(bst.mean(1) * gb * bed_g, vl, 18.0, env)
    sfx_g = sfx_g * ceiling(sst.mean(1) * gs * sfx_g, vl, 12.0, env)
    L_ = bst[:, 0] * gb * bed_g + sst[:, 0] * gs * sfx_g + vl
    R_ = bst[:, 1] * gb * bed_g + sst[:, 1] * gs * sfx_g + vl
    write_wav(out_raw, *finalize(L_, R_, 0.95))
    bgd = bst.mean(1) * gb * bed_g + sst.mean(1) * gs * sfx_g
    w3 = int(0.3 * SR); m = N // w3
    pv = np.sqrt(np.mean(vl[:m * w3].reshape(m, w3) ** 2, 1) + 1e-12); pb = np.sqrt(np.mean(bgd[:m * w3].reshape(m, w3) ** 2, 1) + 1e-12)
    sp = 20 * np.log10(pv) > -36
    marg = 20 * np.log10(pv[sp] / pb[sp])
    print(f"voice gain {20*np.log10(gv):+.1f} dB; bed {20*np.log10(gb):+.1f} dB; sfx {20*np.log10(gs):+.1f} dB")
    print(f"voice-over-background during speech: median {np.median(marg):.1f} dB, 5th percentile {np.percentile(marg, 5):.1f} dB, worst {marg.min():.1f} dB")
    tgt = f"loudnorm=I={target_lufs}:TP={target_tp}:LRA=11"
    r1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(out_raw), "-af", tgt + ":print_format=json", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    js = json.loads(r1[r1.rindex("{"):r1.rindex("}") + 1])
    flt = (f"{tgt}:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
           f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_raw), "-af", flt, "-ar", str(SR), "-c:a", "pcm_s16le", str(out_final)], check=True)
    print(f"mix written: {out_final} (loudnorm {target_lufs} LUFS, {target_tp} dBTP pre-AAC)")

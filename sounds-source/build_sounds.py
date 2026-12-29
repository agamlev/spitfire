#!/usr/bin/env python3
"""Prepare the game's sound assets from the original recordings in data/sounds/original/.

    python3 tools/build_sounds.py

For each engine loop: take a steady stretch of the recording, remove DC and rumble below 20 Hz, measure
the engine's cycle frequency (a V12 four-stroke: one cycle = two crank revolutions), cut a loop whose
length is a whole number of cycles where the end best matches the start, and crossfade the seam so it
loops without a click. All loops are levelled to the same loudness so the
game can crossfade between them by rpm. Writes data/sounds/*.wav plus data/sounds/sounds.txt (the
native rpm of each loop; audio.cpp reads it).
"""
import os
import subprocess
import wave

import numpy as np
from scipy.signal import butter, resample_poly, sosfiltfilt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.join(ROOT, "data", "sounds", "original")
OUT = os.path.join(ROOT, "data", "sounds")
SR = 44100


def load(name):
    """A source recording as mono float at 44.1 kHz. WAV is read directly; anything else (the Ogg and
    MP3 sources) is decoded by ffmpeg, which must be installed for those."""
    path = os.path.join(SRC, name)
    if name.endswith(".wav"):
        with wave.open(path, "rb") as w:
            n, ch, sr = w.getnframes(), w.getnchannels(), w.getframerate()
            x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768
        if ch > 1:
            x = x.reshape(-1, ch).mean(axis=1)
        if sr != SR:
            g = np.gcd(SR, sr)
            x = resample_poly(x, SR // g, sr // g)
    else:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                             check=True, capture_output=True).stdout
        x = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768
    x = sosfiltfilt(butter(2, 20, "highpass", fs=SR, output="sos"), x - x.mean())
    return x


def save(name, x):
    y = np.clip(x, -1, 1)
    with wave.open(os.path.join(OUT, name), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((y * 32767).astype(np.int16).tobytes())


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def level(x, target_db):
    return x * 10 ** ((target_db - rms_db(x)) / 20)


def cycle_freq(x, lo, hi):
    """Engine cycle frequency (Hz; one cycle = two crank revolutions, so rpm = 120 x this). A V12 heard
    from outside is a comb of lines at multiples of it (firing = the 12th). Searched in [lo, hi]."""
    N = 1 << 18
    S = np.abs(np.fft.rfft(x[:N] * np.hanning(min(len(x), N)), N))
    df = SR / N
    best, bf = 0, 0
    for c in np.arange(lo, hi, 0.01):
        k = np.arange(1, int(650 / c))
        v = S[np.round(k * c / df).astype(int)].sum() / np.sqrt(len(k))
        if v > best:
            best, bf = v, c
    return bf


def make_loop(x, cycle_s, fade_s=0.12, skip_s=0.08):
    """Loop of a whole number of engine cycles, seam chosen by correlation, crossfaded."""
    a, F = int(skip_s * SR), int(fade_s * SR)
    head = x[a:a + F]
    best, bestL = -2, None
    n_cycles = int((len(x) - a - F) / SR / cycle_s)
    for k in range(max(n_cycles - 6, 1), n_cycles + 1):
        L0 = int(round(k * cycle_s * SR))
        for L in range(L0 - 40, L0 + 41):  # a few samples of slack for the measured rpm
            if a + L + F > len(x):
                continue
            tail = x[a + L:a + L + F]
            c = np.dot(head, tail) / (np.linalg.norm(head) * np.linalg.norm(tail) + 1e-12)
            if c > best:
                best, bestL = c, L
    L = bestL
    loop = x[a:a + L].copy()
    t = np.linspace(0, 1, F)
    fin, fout = np.sin(0.5 * np.pi * t), np.cos(0.5 * np.pi * t)  # equal power
    loop[:F] = x[a:a + F] * fin + x[a + L:a + L + F] * fout
    return loop, best


# The engine loops: (output, source, from s, to s, cycle-frequency window Hz). Each is a stretch of a display
# flight where the note stands still (the aircraft neither closing nor turning away) and nobody speaks.
# The native rpm is what is HEARD there (Doppler included): the game only needs each loop's own pitch.
HAHN_SPIT, HAHN_109 = "hahnweide_2011_spitfire_xvi.ogg", "hahnweide_2011_bf109_g4.ogg"
ENGINES = [
    ("merlin_low.wav", HAHN_SPIT, 118.5, 126.5, 16.5, 18.5),
    ("merlin_mid.wav", HAHN_SPIT, 93.0, 97.0, 17.5, 19.5),
    ("merlin_high.wav", HAHN_SPIT, 101.0, 105.0, 19.0, 21.0),
    ("db605_low.wav", HAHN_109, 49.5, 52.5, 13.0, 14.5),
    ("db605_mid.wav", HAHN_109, 5.5, 10.0, 14.2, 15.5),
    ("db605_high.wav", HAHN_109, 60.3, 64.2, 16.2, 17.6),
]


def one_shot(x, t0, length, fade, peak_db):
    """One report: from just before its peak (searched from t0), `length` s long, faded out over `fade` s."""
    a = int(t0 * SR)
    pk = a + int(np.argmax(np.abs(x[a:a + int(0.25 * SR)])))
    on = pk
    while on > a and np.abs(x[on - 220:on]).max() > 0.05 * np.abs(x[pk]):  # back to the start of the report
        on -= 44
    y = x[max(on - 88, 0):on + int(length * SR)].copy()
    y[:88] *= np.linspace(0, 1, 88)
    f = int(fade * SR)
    y[-f:] *= np.linspace(1, 0, f) ** 2
    return y * 10 ** (peak_db / 20) / np.max(np.abs(y))


def main():
    lines = []
    cache = {}
    for out, src, t0, t1, lo, hi in ENGINES:
        if src not in cache:
            cache[src] = load(src)
        x = cache[src][int(t0 * SR):int(t1 * SR)]
        # the aircraft comes nearer or goes away while it is heard: even the loudness out over the
        # stretch, or the loop would swell and sink once every turn
        env = np.sqrt(sosfiltfilt(butter(2, 1.5, "lowpass", fs=SR, output="sos"), x ** 2).clip(1e-9))
        x = x * (env.mean() / env)
        c = cycle_freq(x, lo, hi)
        rpm = c * 120
        loop, corr = make_loop(x, 1.0 / c, fade_s=0.25, skip_s=0.05)
        loop = level(loop, -16.0)
        save(out, loop)
        print(f"{out:16s} from {src} {t0:.1f}-{t1:.1f} s: cycle {c:5.2f} Hz -> {rpm:5.0f} rpm, loop {len(loop)/SR:5.2f} s "
              f"({len(loop)/SR*c:5.1f} cycles), seam correlation {corr:+.2f}")
        lines.append(f"{out} {rpm:.0f}")

    # guns: the last round of a burst, so its tail is its own
    ac = load("autocannon_25mm_burst.mp3")
    save("cannon.wav", one_shot(ac, 0.50, 0.75, 0.35, -1.0))
    save("cannon109.wav", one_shot(ac, 0.22, 0.27, 0.10, -1.0))   # the Messerschmitt's: the round before it, cut short (the game plays it slower: a 30 mm)
    save("mg.wav", one_shot(load("browning_50cal.mp3"), 34.55, 0.45, 0.20, -1.0))
    print("cannon.wav, mg.wav")

    # buffet rumble loop (no engine note: plain seam search over ~0.5 s periods)
    x = load("stall-a.wav")
    loop, corr = make_loop(x, 0.05, fade_s=0.15)
    save("buffet.wav", level(loop, -16.0))
    print(f"buffet.wav loop {len(loop)/SR:.2f} s, seam correlation {corr:+.2f}")

    # one-shots: peak-normalised, trimmed silence, short fade-out
    for out, src, peak_db in [("flaps.wav", "flaps.wav", -3.0)]:
        x = load(src)
        nz = np.nonzero(np.abs(x) > 10 ** (-50 / 20))[0]
        x = x[nz[0]:nz[-1] + 1]
        f = min(int(0.03 * SR), len(x) // 4)
        x[-f:] *= np.linspace(1, 0, f)
        x *= 10 ** (peak_db / 20) / np.max(np.abs(x))
        save(out, x)
        print(f"{out:16s} {len(x)/SR:5.2f} s")

    with open(os.path.join(OUT, "sounds.txt"), "w") as f:
        f.write("# engine loop  native-rpm   (written by tools/build_sounds.py)\n")
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

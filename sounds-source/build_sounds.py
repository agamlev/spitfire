#!/usr/bin/env python3
"""Prepare the game's sound assets from the original recordings in data/sounds/original/.

    python3 tools/build_sounds.py

For each engine recording: remove DC and rumble below 20 Hz, resample to 44.1 kHz, measure the
firing note (V12 four-stroke: 6 firing pulses per crank revolution, plus a strong half-order), cut a
loop whose length is a whole number of engine cycles where the end best matches the start, and
crossfade the seam so it loops without a click. All loops are levelled to the same loudness so the
game can crossfade between them by rpm. Writes data/sounds/*.wav plus data/sounds/sounds.txt (the
native rpm of each loop; audio.cpp reads it).
"""
import os
import wave

import numpy as np
from scipy.signal import butter, resample_poly, sosfiltfilt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.join(ROOT, "data", "sounds", "original")
OUT = os.path.join(ROOT, "data", "sounds")
SR = 44100


def load(name):
    with wave.open(os.path.join(SRC, name), "rb") as w:
        n, ch, sr = w.getnframes(), w.getnchannels(), w.getframerate()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    if sr != SR:
        g = np.gcd(SR, sr)
        x = resample_poly(x, SR // g, sr // g)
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


def firing_freq(x, lo, hi):
    """Firing frequency (Hz) by harmonic sum, searched in [lo, hi]. A V12's note has a strong
    half-order (firing / 2), so an unconstrained search is ambiguous by an octave: the window comes
    from what each recording is (idle / cruise / full power, as FlightGear's own sound file maps them)."""
    N = len(x)
    S = np.abs(np.fft.rfft(x * np.hanning(N)))
    best, bf = 0, 0
    for c in np.arange(lo, hi, 0.05):
        v = sum(S[int(round(c * k * N / SR))] / k ** 0.5 for k in range(1, 7))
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


def main():
    lines = []
    # engine loops: (output, source); the native rpm comes from the measured note
    # (output, source, firing-frequency window Hz): idle ~1000-1300 rpm, cruise ~1300-1700, power ~1900-2500
    for out, src, lo, hi in [("merlin_low.wav", "merlin_rpm1.wav", 95, 130), ("merlin_mid.wav", "spita.wav", 130, 170),
                             ("merlin_high.wav", "merlin_rpm4.wav", 190, 250)]:
        x = load(src)
        h = firing_freq(x, lo, hi)
        rpm = h * 10  # V12 four-stroke: 6 firings per crank revolution -> firing Hz = rpm / 60 * 6
        cycle = 120.0 / rpm  # one full firing cycle = two crank revolutions
        loop, corr = make_loop(x, cycle)
        loop = level(loop, -16.0)
        save(out, loop)
        print(f"{out:16s} from {src:16s} firing {h:6.2f} Hz -> {rpm:6.0f} rpm, loop {len(loop)/SR:5.2f} s "
              f"({len(loop)/SR/cycle:4.1f} cycles), seam correlation {corr:+.2f}")
        lines.append(f"{out} {rpm:.0f}")

    # buffet rumble loop (no engine note: plain seam search over ~0.5 s periods)
    x = load("stall-a.wav")
    loop, corr = make_loop(x, 0.05, fade_s=0.15)
    save("buffet.wav", level(loop, -16.0))
    print(f"buffet.wav loop {len(loop)/SR:.2f} s, seam correlation {corr:+.2f}")

    # one-shots: peak-normalised, trimmed silence, short fade-out
    for out, src, peak_db in [("gunshot.wav", "gunshot.wav", -1.0), ("flaps.wav", "flaps.wav", -3.0)]:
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

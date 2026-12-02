#!/usr/bin/env python3
"""
Time-stretch a music track to a target tempo and phase-lock it to a film's cuts.

Usage:
    python sync_track.py <track.mp3> <native_bpm> <entry_seconds> <out.wav>

Prints the delay (in seconds) at which to place the resulting file so its beats
land on the film's beat grid, plus the residual error at each structural cut.

Why this exists
---------------
AI-generated films have cut intervals chosen by the video model, so they sit on no
musical grid and no track will ever sync by chance. Rather than hunting for a track
whose tempo happens to fit, find the tempo that fits the film (see find_tempo below)
and bend any track you like to it. Stretches under about 2% are inaudible.

Edit TARGET_BPM, FILM_PHASE and CUTS for a new film — or run find_tempo() to derive
the first two from the cut list.
"""

import os
import subprocess
import sys
import wave

import numpy as np

# ---- per-film settings -------------------------------------------------------
TARGET_BPM = 119.25   # from find_tempo()
FILM_PHASE = 0.10     # seconds; from find_tempo()
ENTRY_TARGET = 14.30  # roughly where the track should come in; snapped to the grid

# The structural cuts — the 4-6 that carry story, not every cut in the film.
CUTS = [
    (10.665, "her expression changes"),
    (14.174, "she presses the phone"),
    (22.215, "into the drink-making"),
    (30.340, "the handoff"),
    (32.257, "endcard"),
]
# ------------------------------------------------------------------------------


def find_tempo(cuts, lo=70.0, hi=150.0, step=0.25):
    """Scan tempos and return those whose beat grid best fits the cuts.

    Returns a sorted list of (worst_error_seconds, bpm, phase). Run this once per
    film, then hard-code the winner above. Beat alignment matters more than bar
    alignment — a beat landing on the cut is what reads as synced.
    """
    times = [c[0] for c in cuts]
    out = []
    bpm = lo
    while bpm < hi:
        period = 60.0 / bpm
        best = None
        phase = 0.0
        while phase < period:
            worst = max(
                abs(t - (phase + round((t - phase) / period) * period)) for t in times
            )
            if best is None or worst < best[0]:
                best = (worst, phase)
            phase += period / 400.0
        out.append((best[0], bpm, best[1]))
        bpm += step
    out.sort()
    return out


def _load_mono(path):
    w = wave.open(path, "rb")
    sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    if w.getnchannels() == 2:
        a = a.reshape(-1, 2).mean(axis=1)
    w.close()
    return a, sr


def detect_phase(samples, sr, period, window_s=45.0):
    """Find the track's own beat phase by comb-filtering its onset envelope."""
    hop = int(sr * 0.01)
    env = np.array(
        [np.sqrt((samples[i:i + hop] ** 2).mean()) for i in range(0, len(samples) - hop, hop)]
    )
    onset = np.diff(env)
    onset[onset < 0] = 0
    seg = onset[: int(window_s / 0.01)]
    period_frames = period / 0.01
    best = None
    phase = 0.0
    while phase < period_frames:
        idx = np.round(np.arange(phase, len(seg), period_frames)).astype(int)
        idx = idx[idx < len(seg)]
        score = seg[idx].sum() if len(idx) else 0.0
        if best is None or score > best[0]:
            best = (score, phase * 0.01)
        phase += 0.2
    return best[1]


def main():
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(1)

    src, native_bpm, entry, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    period = 60.0 / TARGET_BPM
    ratio = TARGET_BPM / native_bpm

    if not 0.5 <= ratio <= 2.0:
        print(f"atempo only accepts 0.5-2.0; ratio would be {ratio:.3f}")
        sys.exit(1)
    if abs(ratio - 1) > 0.05:
        print(f"warning: {abs(ratio-1)*100:.1f}% stretch may be audible")

    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(entry),
         "-i", src, "-af", f"atempo={ratio}", "-ac", "2", "-ar", "44100",
         "-c:a", "pcm_s16le", out],
        check=True,
    )

    samples, sr = _load_mono(out)
    track_phase = detect_phase(samples, sr, period)

    k = round((ENTRY_TARGET - FILM_PHASE) / period)
    snap = FILM_PHASE + k * period
    delay = snap - track_phase

    print(f"stretch ratio   {ratio:.5f}   ({(ratio-1)*100:+.2f}%)")
    print(f"track phase     {track_phase:.3f}s")
    print(f"snapped entry   {snap:.4f}s")
    print(f"\nPLACE FILE AT   {delay:.4f}s   (adelay={int(delay*1000)})\n")
    print("resulting alignment:")
    for t, label in CUTS:
        n = round((t - FILM_PHASE) / period)
        grid = FILM_PHASE + n * period
        print(f"  {label:<26}{t:7.3f}s   beat {grid:7.3f}s   off {abs(t-grid)*1000:5.1f}ms")

    with open(out + ".delay", "w") as f:
        f.write(f"{delay:.4f}")


if __name__ == "__main__":
    main()

"""Generate an original ambient music bed (no samples, no licences needed).

Slow detuned pads over a chord cycle, a soft drone, gentle shimmer and a
long synthetic reverb. The mood comes from style.json "music":
  key      : root note name, e.g. "D" (default "D")
  mode     : "major", "minor", "lydian", "dorian" (default "lydian")
  bpm      : sets chord length; 40-70 is calm (default 52)
  bright   : 0..1 amount of upper shimmer (default 0.4)

Usage:
  python tools/ambient_music.py --style style.json --dur 600 --out music.wav
"""
import argparse
import json
import wave

import numpy as np

SR = 48000
NOTES = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6,
         'Gb': 6, 'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
MODES = {'major': [0, 2, 4, 5, 7, 9, 11], 'minor': [0, 2, 3, 5, 7, 8, 10],
         'lydian': [0, 2, 4, 6, 7, 9, 11], 'dorian': [0, 2, 3, 5, 7, 9, 10]}
# scale-degree triads with added 9ths, a slow, unresolved cycle
PROGRESSION = [(0, [0, 2, 4, 8]), (5, [0, 2, 4, 6]), (3, [0, 2, 4, 8]), (4, [0, 2, 4, 6])]


def midi_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def degree_midi(root, mode, deg):
    sc = MODES[mode]
    octave, idx = divmod(deg, 7)
    return root + 12 * octave + sc[idx]


def reverb(x, seconds=4.5, mix=0.45, seed=3):
    rng = np.random.default_rng(seed)
    n = int(SR * seconds)
    t = np.arange(n) / SR
    out = np.empty_like(x)
    for ch in range(x.shape[1]):
        ir = rng.normal(0, 1, n) * np.exp(-t * 6.9 / seconds)
        ir[: int(SR * 0.02)] *= np.linspace(0, 1, int(SR * 0.02))
        ir /= np.sqrt(np.sum(ir ** 2))
        L = len(x) + n - 1
        nfft = 1 << (L - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x[:, ch], nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
        out[:, ch] = x[:, ch] * (1 - mix) + wet * mix
    return out


def generate(style, dur, seed=11):
    m = style.get('music', {})
    root = 48 + NOTES.get(m.get('key', 'D'), 2)
    mode = m.get('mode', 'lydian')
    bpm = float(m.get('bpm', 52))
    bright = float(m.get('bright', 0.4))
    chord_len = 8 * 60.0 / bpm  # two slow bars per chord
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    out = np.zeros((n, 2), np.float64)

    # drone on the root, very quiet, slowly breathing
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.03 * t)
    for det in (-0.15, 0.15):
        ph = 2 * np.pi * midi_hz(root - 12) * (1 + det / 100) * t
        out[:, 0] += 0.05 * lfo * np.sin(ph)
        out[:, 1] += 0.05 * lfo * np.sin(ph + 0.4)

    # pads: each chord fades over the next (long crossfades)
    k = 0
    start = 0.0
    while start < dur:
        deg, voices = PROGRESSION[k % len(PROGRESSION)]
        a = int(start * SR)
        b = min(n, int((start + chord_len * 1.6) * SR))
        seg = np.arange(b - a) / SR
        L = seg[-1] if len(seg) else 1
        env = np.sin(np.pi * np.clip(seg / L, 0, 1)) ** 1.5
        for v in voices:
            mid = degree_midi(root, mode, deg + v)
            f = midi_hz(mid)
            pan = rng.uniform(0.25, 0.75)
            for det in (-0.12, 0.0, 0.12):
                ph = 2 * np.pi * f * (1 + det / 100) * seg + rng.uniform(0, 6.28)
                tone = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph)
                out[a:b, 0] += 0.022 * env * tone * (1 - pan)
                out[a:b, 1] += 0.022 * env * tone * pan
        start += chord_len
        k += 1

    # shimmer: sparse soft high notes
    sc_hi = [degree_midi(root + 24, mode, d) for d in (0, 1, 2, 4, 5)]
    tt = 2.0
    while tt < dur - 4:
        if rng.random() < 0.35 + 0.4 * bright:
            f = midi_hz(rng.choice(sc_hi))
            a = int(tt * SR)
            ln = int(SR * 4)
            b = min(n, a + ln)
            seg = np.arange(b - a) / SR
            env = (1 - np.exp(-seg * 8)) * np.exp(-seg * 0.9)
            tone = np.sin(2 * np.pi * f * seg) * env * 0.03 * (0.4 + bright)
            pan = rng.uniform(0.1, 0.9)
            out[a:b, 0] += tone * (1 - pan)
            out[a:b, 1] += tone * pan
        tt += rng.uniform(1.5, 4.0)

    out = reverb(out)
    # fade in/out
    fi = int(SR * 4)
    out[:fi] *= np.linspace(0, 1, fi)[:, None]
    out[-fi:] *= np.linspace(1, 0, fi)[:, None]
    peak = np.max(np.abs(out)) + 1e-9
    return (out / peak * 0.5).astype(np.float32)


def write_wav(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--style', required=True)
    ap.add_argument('--dur', type=float, required=True)
    ap.add_argument('--out', required=True)
    args = ap.parse_args()
    write_wav(args.out, generate(json.load(open(args.style)), args.dur))


if __name__ == '__main__':
    main()

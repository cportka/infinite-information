"""Check the whole pipeline works, without a real recording.

Makes a fake "voice" (speech-like noise bursts, one per sentence, with the
pauses the recording guide asks for), builds a preview, and checks that the
alignment found every section within 0.3 s.

  python tools/selftest.py [--script episodes/_template/script.md] [--keep]
"""
import argparse
import json
import os
import shutil
import sys
import tempfile
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_episode  # noqa: E402
from script_parse import parse  # noqa: E402

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fake_voice(parsed, path, seed=5):
    rng = np.random.default_rng(seed)
    parts, truth, t = [], [], 0.0

    def sil(sec):
        parts.append(np.zeros(int(sec * SR)))

    sil(0.5)
    t = 0.5
    for si, sec in enumerate(parsed['sections']):
        truth.append(t)
        for j, s in enumerate(sec['sentences']):
            n = int(len(s['text'].split()) * 0.36 * SR)
            x = rng.normal(0, 1, n)
            # syllable-rate amplitude modulation, smooth edges
            tt = np.arange(n) / SR
            env = (0.55 + 0.45 * np.sin(2 * np.pi * 4.2 * tt + rng.uniform(0, 6))) * np.minimum(1, tt / 0.05)
            env *= np.minimum(1, (tt[-1] - tt) / 0.05)
            x = np.convolve(x, np.ones(12) / 12, mode='same') * env * 0.25
            parts.append(x)
            t += n / SR
            if j < len(sec['sentences']) - 1:
                gap = rng.uniform(0.35, 0.6)
                sil(gap)
                t += gap
        if si < len(parsed['sections']) - 1:
            sil(2.0)
            t += 2.0
    sil(0.8)
    y = np.concatenate(parts) + rng.normal(0, 0.0008, sum(len(p) for p in parts))
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    return truth


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--script', default=os.path.join(ROOT, 'episodes', '_template', 'script.md'))
    ap.add_argument('--keep', action='store_true')
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix='ii-selftest-', dir=os.getcwd())
    ep = os.path.join(tmp, 'ep')
    shutil.copytree(os.path.join(ROOT, 'episodes', '_template'), ep)
    shutil.copy(a.script, os.path.join(ep, 'script.md'))
    parsed = parse(os.path.join(ep, 'script.md'))
    os.makedirs(os.path.join(ep, 'audio'), exist_ok=True)
    truth = fake_voice(parsed, os.path.join(ep, 'audio', 'voice.wav'))
    build_episode.build(ep, preview=True)
    tm = json.load(open(os.path.join(ep, 'transcript', 'timings.json')))
    errs = [abs(s['start'] - (tr + build_episode.LEAD)) for s, tr in zip(tm['sections'], truth)]
    print('\nsection start errors (s):', ', '.join(f'{e:.2f}' for e in errs))
    ok = len(tm['sections']) == len(parsed['sections']) and max(errs) < 0.3 and not tm['warnings']
    for f in ['renders/preview.mp4'] + [f'shorts/{n}' for n in os.listdir(os.path.join(ep, 'shorts')) if n.endswith('.mp4')]:
        p = os.path.join(ep, f)
        print(f'  {f}: {os.path.getsize(p) / 1e6:.1f} MB')
    print('SELFTEST', 'PASSED' if ok else 'FAILED')
    if a.keep:
        print('kept in', tmp)
    else:
        shutil.rmtree(tmp)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()

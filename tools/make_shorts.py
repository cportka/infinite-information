"""Cut vertical short-form clips (YouTube Shorts, Reels, TikTok) from an episode.

Each clip re-renders the visuals at 1080x1920 for its time window (so the
art is composed for vertical, not cropped), takes the finished audio mix from
the full episode, and burns in large captions.

Clips are chosen in shorts.md, one per line:
    clip1: S2            (a whole script section)
    clip2: 61.5-104.0    (a time window in seconds)

Usage:
  python tools/make_shorts.py --episode episodes/ep001-x [--preview]
"""
import argparse
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align_voiceover import fmt_srt  # noqa: E402
from render_visuals import load_overlay, render  # noqa: E402

MAX_LEN = 59.0


def parse_srt(path):
    blocks = open(path, encoding='utf-8').read().strip().split('\n\n')
    out = []
    for b in blocks:
        lines = b.splitlines()
        if len(lines) < 3:
            continue
        a, c = lines[1].split(' --> ')

        def sec(x):
            h, m, s = x.replace(',', '.').split(':')
            return int(h) * 3600 + int(m) * 60 + float(s)
        out.append((sec(a), sec(c), ' '.join(lines[2:])))
    return out


def clip_windows(shorts_md, timings):
    wins = []
    for line in open(shorts_md, encoding='utf-8'):
        m = re.match(r'\s*[-*]?\s*(clip\w*)\s*:\s*(\S+)', line)
        if not m:
            continue
        name, spec = m.group(1), m.group(2)
        if re.match(r'^[\d.]+-[\d.]+$', spec):
            a, b = map(float, spec.split('-'))
        else:
            sec = next((s for s in timings['sections'] if s['id'] == spec), None)
            if not sec:
                print(f'skip {name}: no section {spec}', file=sys.stderr)
                continue
            a, b = sec['start'] - 0.3, sec['end'] + 0.6
        if b - a > MAX_LEN:
            print(f'{name}: {b - a:.0f}s is over {MAX_LEN:.0f}s, trimming the end', file=sys.stderr)
            b = a + MAX_LEN
        wins.append((name, max(0.0, a), b))
    return wins


def make(ep, preview=False):
    timings = json.load(open(os.path.join(ep, 'transcript', 'timings.json')))
    style = json.load(open(os.path.join(ep, 'style.json')))
    final = os.path.join(ep, 'renders', 'preview.mp4' if preview else 'final.mp4')
    caps = parse_srt(os.path.join(ep, 'transcript', 'captions.srt'))
    outdir = os.path.join(ep, 'shorts')
    os.makedirs(outdir, exist_ok=True)
    w, h = (540, 960) if preview else (1080, 1920)
    made = []
    for name, a, b in clip_windows(os.path.join(ep, 'shorts.md'), timings):
        vis = os.path.join(outdir, f'{name}_visuals.mp4')
        ov = load_overlay(ep, timings, w, h, style)
        render(style, timings, vis, w, h, 30, start=a, dur=b - a, quiet=True, overlay=ov)
        srt = os.path.join(outdir, f'{name}.srt')
        with open(srt, 'w', encoding='utf-8') as f:
            i = 1
            for ca, cb, text in caps:
                if cb <= a or ca >= b:
                    continue
                f.write(f'{i}\n{fmt_srt(max(0, ca - a))} --> {fmt_srt(min(b, cb) - a)}\n{text}\n\n')
                i += 1
        fs = 12 if preview else 14
        style_str = (f"FontName=DejaVu Sans,FontSize={fs},PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,"
                     f"BorderStyle=1,Outline=1.2,Shadow=0,Alignment=2,MarginV=60,MarginL=30,MarginR=30")
        out = os.path.join(outdir, f'{name}.mp4')
        subprocess.run([
            'ffmpeg', '-y', '-loglevel', 'error', '-i', vis, '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', final,
            '-filter_complex', f"[0:v]subtitles={srt}:force_style='{style_str}'[v];"
                               f"[1:a]afade=t=in:d=0.3,afade=t=out:st={max(0, b - a - 0.8):.3f}:d=0.8[a]",
            '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', out], check=True)
        os.remove(vis)
        made.append(out)
        print(f'  short {name}: {b - a:.1f}s -> {out}')
    return made


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--episode', required=True)
    ap.add_argument('--preview', action='store_true')
    a = ap.parse_args()
    make(a.episode, a.preview)


if __name__ == '__main__':
    main()

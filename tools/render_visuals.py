"""Render the episode's calm, always-moving visual layer.

Pure numpy + Pillow, piped to ffmpeg. No GPU or paid tools.

The look comes from the episode's style.json (see episodes/_template):
  base     : "flow" (soft drifting colour fields), "waves" (interference
             bands) or "lissajous" (slow glowing curves over a field)
  palette  : list of 3-5 hex colours
  speed    : overall motion speed (0.3 calm .. 1.5 lively)
  grain    : fine fixed texture against colour banding (0..0.02)
  flashes  : default flash kind when the script says '::flash auto'
Flashes are the "hyper-detailed" moments: short (about 1.6 s) fades into a
detailed image. Kinds: mandelbrot, attractor, moire, tiling.

Timing of flashes comes from timings.json (from align_voiceover.py).

An episode can add its own animated visuals (graphs, diagrams) in code/visuals.py:
a class Overlay(timings, w, h, style) whose frame(t) returns (rgb, alpha, dim) or None.
load_overlay() finds it; the overlay is drawn on top, with the colour field dimmed under it.

Usage:
  python tools/render_visuals.py --style style.json --timings timings.json \
      --out visuals.mp4 [--width 1920 --height 1080 --fps 24] [--start 0 --dur 30]
"""
import argparse
import importlib.util
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

FLASH_LEN = 1.6


def hex_rgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32) / 255.0


def palette_map(v, pal):
    """Map v in [0,1] through a smooth multi-stop palette. v: HxW."""
    n = len(pal) - 1
    x = np.clip(v, 0, 1) * n
    i = np.minimum(x.astype(int), n - 1)
    f = (x - i)[..., None]
    f = f * f * (3 - 2 * f)
    p = np.stack(pal)
    return p[i] * (1 - f) + p[i + 1] * f


class Base:
    def __init__(self, style, w, h, seed):
        self.style = style
        self.w, self.h = w, h
        rng = np.random.default_rng(seed)
        self.pal = [hex_rgb(c) for c in style.get('palette', ['#0b1026', '#2b2f77', '#7a5cff', '#f0b8ff'])]
        self.speed = float(style.get('speed', 0.6))
        # work at reduced resolution, upscale (smooth fields don't need detail)
        self.lw, self.lh = max(64, w // 4), max(36, h // 4)
        yy, xx = np.mgrid[0:self.lh, 0:self.lw].astype(np.float32)
        self.x = xx / self.lw * (self.lw / self.lh)
        self.y = yy / self.lh
        self.k = rng.uniform(1.0, 3.2, size=(6, 2)).astype(np.float32)
        self.ph = rng.uniform(0, 2 * np.pi, size=6).astype(np.float32)
        self.om = rng.uniform(0.05, 0.18, size=6).astype(np.float32)
        self.liss = rng.uniform(1, 4, size=(3, 2)).round()

    def field(self, t):
        t = t * self.speed
        kind = self.style.get('base', 'flow')
        x, y = self.x, self.y
        if kind == 'waves':
            v = np.zeros_like(x)
            for j in range(4):
                v += np.sin(self.k[j, 0] * 4 * x + self.k[j, 1] * 4 * y + self.om[j] * 6 * t + self.ph[j])
            v = 0.5 + 0.5 * np.tanh(v * 0.6)
        else:
            # domain-warped sum of sines: soft drifting colour fields
            wx = x + 0.35 * np.sin(1.7 * y + 0.21 * t + self.ph[0])
            wy = y + 0.35 * np.sin(1.3 * x - 0.17 * t + self.ph[1])
            v = np.zeros_like(x)
            for j in range(6):
                v += np.sin(self.k[j, 0] * 3.0 * wx + self.k[j, 1] * 3.0 * wy + self.om[j] * t * 2 + self.ph[j])
            v = 0.5 + 0.5 * np.tanh(v * 0.35)
        return v

    def frame(self, t):
        v = self.field(t)
        rgb = palette_map(v, self.pal)
        img = Image.fromarray((rgb * 255).astype(np.uint8)).resize((self.w, self.h), Image.BICUBIC)
        a = np.asarray(img).astype(np.float32) / 255.0
        if self.style.get('base') == 'lissajous':
            a = self.lissajous(a, t)
        return a

    def lissajous(self, a, t):
        t = t * self.speed
        arr = np.zeros((self.h, self.w), np.uint8)
        n = 2500
        s = np.linspace(0, 2 * np.pi, n)
        for j in range(3):
            fx, fy = self.liss[j]
            xs = 0.5 + 0.38 * np.sin(fx * s + 0.13 * t * (j + 1) + self.ph[j]) * self.h / self.w
            ys = 0.5 + 0.38 * np.sin(fy * s + 0.07 * t)
            xi = (xs * self.w).astype(int).clip(0, self.w - 1)
            yi = (ys * self.h).astype(int).clip(0, self.h - 1)
            arr[yi, xi] = 255
        glow = np.asarray(Image.fromarray(arr).filter(ImageFilter.GaussianBlur(3))).astype(np.float32) / 255.0
        glow = np.clip(glow * 4, 0, 1)[..., None]
        return np.clip(a + glow * self.pal[-1] * 0.8, 0, 1)


def flash_image(kind, w, h, pal, seed):
    """Detailed still for a flash, computed once per flash."""
    rng = np.random.default_rng(seed)
    if kind == 'mandelbrot':
        cx, cy = [(-0.743643887, 0.131825904), (-0.7453, 0.1127), (-1.25066, 0.02012)][seed % 3]
        scale = 0.004 * rng.uniform(0.5, 1.5)
        ys, xs = np.mgrid[0:h, 0:w].astype(np.float64)
        c = (cx + (xs - w / 2) / h * scale) + 1j * (cy + (ys - h / 2) / h * scale)
        z = np.zeros_like(c)
        it = np.zeros(c.shape, dtype=np.float32)
        alive = np.ones(c.shape, dtype=bool)
        for i in range(220):
            z[alive] = z[alive] ** 2 + c[alive]
            esc = alive & (np.abs(z) > 4)
            it[esc] = i - np.log2(np.log2(np.abs(z[esc]) + 1e-9) + 1e-9)
            alive &= ~esc
        v = np.where(alive, 0, (it % 48) / 48.0)
    elif kind == 'attractor':
        # Clifford attractor density, many short orbits at once
        a, b, c_, d = [(-1.4, 1.6, 1.0, 0.7), (1.7, 1.7, 0.06, 1.2), (-1.7, 1.3, -0.1, -1.21)][seed % 3]
        xs = rng.uniform(-1, 1, 4000)
        ys = rng.uniform(-1, 1, 4000)
        pts_x, pts_y = [], []
        for i in range(400):
            xs, ys = np.sin(a * ys) + c_ * np.cos(a * xs), np.sin(b * xs) + d * np.cos(b * ys)
            if i >= 20:
                pts_x.append(xs)
                pts_y.append(ys)
        x = np.concatenate(pts_x)
        y = np.concatenate(pts_y)
        span = max(np.ptp(x) * h / w, np.ptp(y)) * 1.1
        cx, cy = (x.max() + x.min()) / 2, (y.max() + y.min()) / 2
        H, _, _ = np.histogram2d(y, x, bins=(h, w),
                                 range=[[cy - span / 2, cy + span / 2],
                                        [cx - span * w / h / 2, cx + span * w / h / 2]])
        v = np.log1p(H)
        v = v / (v.max() + 1e-9)
    elif kind == 'moire':
        ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
        cx1, cy1 = w * 0.45, h * 0.5
        cx2, cy2 = w * 0.55, h * 0.48
        r1 = np.hypot(xs - cx1, ys - cy1)
        r2 = np.hypot(xs - cx2, ys - cy2)
        f = 2 * np.pi / (w / 90)
        v = 0.5 + 0.25 * (np.sin(r1 * f) + np.sin(r2 * f * 1.03))
    else:  # tiling: quasi-periodic 5-fold interference (Penrose-like order without repetition)
        ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
        xs -= w / 2
        ys -= h / 2
        v = np.zeros((h, w), np.float32)
        f = 2 * np.pi / (w / 38)
        for k in range(5):
            th = k * np.pi / 5 + 0.1
            p = xs * np.cos(th) + ys * np.sin(th)
            v += np.cos(p * f) + 0.35 * np.cos(p * f * 2.618)
        v = 0.5 + 0.5 * np.tanh((v - v.mean()) / (v.std() + 1e-9) * 1.4)
    rgb = palette_map(v.astype(np.float32), pal)
    return rgb


def flash_alpha(t, at):
    d = t - at
    if d < 0 or d > FLASH_LEN:
        return 0.0
    x = d / FLASH_LEN
    return float(math.sin(math.pi * x) ** 2) * 0.85


def load_overlay(ep, timings, w, h, style):
    """The episode's animated visuals (code/visuals.py), or None if it has none."""
    path = os.path.join(ep, 'code', 'visuals.py') if ep else None
    if not path or not os.path.exists(path) or not (timings or {}).get('visuals'):
        return None
    spec = importlib.util.spec_from_file_location('episode_visuals', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Overlay(timings, w, h, style)


def render(style, timings, out, w, h, fps, start=0.0, dur=None, crf=20, seed=7, quiet=False, overlay=None):
    total = timings.get('duration', 30.0) if timings else (dur or 30.0)
    if dur is None:
        dur = total - start
    base = Base(style, w, h, seed)
    pal = base.pal
    default_kind = style.get('flashes', ['attractor', 'mandelbrot', 'moire', 'tiling'])
    if isinstance(default_kind, str):
        default_kind = [default_kind]
    flashes = []
    for i, f in enumerate((timings or {}).get('flashes', [])):
        kind = f['kind'] if f['kind'] != 'auto' else default_kind[i % len(default_kind)]
        if start - FLASH_LEN <= f['at'] <= start + dur:
            flashes.append((f['at'], kind, i))
    cache = {}
    # grain is a fixed fine texture: it hides colour banding in the dark
    # gradients without making the file huge (moving grain multiplies size)
    grain = float(style.get('grain', 0.01))
    g = np.random.default_rng(seed + 1).normal(0, grain, size=(h, w, 1)).astype(np.float32)

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    vig = 1 - 0.35 * (((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2) * 2.2)
    vig = np.clip(vig, 0, 1)[..., None]

    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
           '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium',
           '-crf', str(crf), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(round(dur * fps))
    for fi in range(n):
        t = start + fi / fps
        a = base.frame(t)
        for at, kind, i in flashes:
            al = flash_alpha(t, at)
            if al > 0:
                if i not in cache:
                    cache[i] = flash_image(kind, w, h, pal, seed + i)
                img = cache[i]
                a = a * (1 - al) + img * al
        if overlay is not None:
            ov = overlay.frame(t)
            if ov is not None:
                rgb, alpha, dim = ov
                a = a * (1 - dim)
                a = a * (1 - alpha) + rgb
        a = a * vig
        if grain > 0:
            a = a + g
        proc.stdin.write((np.clip(a, 0, 1) * 255).astype(np.uint8).tobytes())
        if not quiet and fi % (fps * 10) == 0:
            print(f'  visuals {t - start:6.1f}s / {dur:.1f}s', file=sys.stderr)
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit('ffmpeg failed while encoding visuals')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--style', required=True)
    ap.add_argument('--timings')
    ap.add_argument('--out', required=True)
    ap.add_argument('--width', type=int, default=1920)
    ap.add_argument('--height', type=int, default=1080)
    ap.add_argument('--fps', type=int, default=24)
    ap.add_argument('--start', type=float, default=0.0)
    ap.add_argument('--dur', type=float)
    ap.add_argument('--episode', help='episode folder, to draw its code/visuals.py overlay')
    args = ap.parse_args()
    style = json.load(open(args.style))
    timings = json.load(open(args.timings)) if args.timings else None
    ov = load_overlay(args.episode, timings, args.width, args.height, style)
    render(style, timings, args.out, args.width, args.height, args.fps, args.start, args.dur, overlay=ov)


if __name__ == '__main__':
    main()

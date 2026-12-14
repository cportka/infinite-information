"""Episode 001 animated visuals: Proving the Riemann Hypothesis.

Each `::visual Vn` line in script.md starts visual Vn on the next spoken sentence; it runs
until the next visual starts (times come from transcript/timings.json). The overlay is drawn
with Pillow on a transparent layer, given a soft glow, and composited over the show's
drifting colour field by tools/render_visuals.py.

Everything plotted is computed here from real mathematics: prime counts by sieve, li(x) by
series, zeta on the critical line by Euler-Maclaurin summation, zeros by sign changes of
Hardy's Z function, and the explicit formula for psi(x) from those zeros.

Quick look at any visual without audio:
  python episodes/ep001-riemann-hypothesis/code/visuals.py --still V6 --at 0.6 --out v6.png
  python episodes/ep001-riemann-hypothesis/code/visuals.py --clip V9 --dur 12 --out v9.mp4
"""
import argparse
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

# ---------------------------------------------------------------- mathematics

_B2K = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510]


def zeta(s, N=40, K=8):
    """Riemann zeta by Euler-Maclaurin summation. s: complex array, |Im s| up to ~100."""
    s = np.asarray(s, dtype=complex)
    n = np.arange(1, N, dtype=float)
    tot = np.exp(-np.multiply.outer(s, np.log(n))).sum(axis=-1)
    Nf = float(N)
    tot = tot + Nf ** (1 - s) / (s - 1) + 0.5 * Nf ** (-s)
    prod = s.copy()
    fact = 1.0
    for k in range(1, K + 1):
        fact *= (2 * k - 1) * (2 * k)
        tot = tot + _B2K[k - 1] / fact * prod * Nf ** (-s - 2 * k + 1)
        prod = prod * (s + 2 * k - 1) * (s + 2 * k)
    return tot


def theta(t):
    t = np.asarray(t, dtype=float)
    return t / 2 * np.log(t / (2 * np.pi)) - t / 2 - np.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)


def hardy_z(t):
    return np.real(np.exp(1j * theta(t)) * zeta(0.5 + 1j * np.asarray(t)))


def zeta_zeros(tmax=100.0):
    t = np.arange(5.0, tmax, 0.01)
    z = hardy_z(t)
    idx = np.nonzero(np.sign(z[:-1]) != np.sign(z[1:]))[0]
    zeros = []
    for i in idx:
        a, b = t[i], t[i + 1]
        fa = hardy_z(a)
        for _ in range(40):
            m = (a + b) / 2
            fm = hardy_z(m)
            if np.sign(fm) == np.sign(fa):
                a, fa = m, fm
            else:
                b = m
        zeros.append((a + b) / 2)
    return np.array(zeros)


def li(x):
    """Logarithmic integral li(x) = Ei(log x), series for Ei."""
    y = np.log(np.asarray(x, dtype=float))
    tot = np.zeros_like(y)
    term = np.ones_like(y)
    for k in range(1, 120):
        term = term * y / k
        tot = tot + term / k
    return 0.5772156649015329 + np.log(y) + tot


def prime_sieve(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for p in range(2, int(n ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = False
    return s


_CACHE = {}


def data():
    if not _CACHE:
        n = 1_000_000
        isp = prime_sieve(n)
        _CACHE['isprime'] = isp
        _CACHE['pi'] = np.cumsum(isp)
        _CACHE['zeros'] = zeta_zeros(100.0)
        lam = np.zeros(2001)
        for p in np.nonzero(isp[:2001])[0]:
            q = p
            while q <= 2000:
                lam[q] = math.log(p)
                q *= p
        _CACHE['psi'] = np.cumsum(lam)
    return _CACHE


# ---------------------------------------------------------------- drawing kit

# Fonts with Greek letters and maths symbols: Linux first, then macOS, then Pillow's own.
FONT_CANDIDATES = [
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    '/System/Library/Fonts/Supplemental/Arial Unicode.ttf',
    '/Library/Fonts/Arial Unicode.ttf',
    '/System/Library/Fonts/Supplemental/Arial.ttf',
]


def load_font(px):
    for f in FONT_CANDIDATES:
        if os.path.exists(f):
            try:
                return ImageFont.truetype(f, px)
            except OSError:
                pass
    return ImageFont.load_default(size=px)


def hexc(h, a=255):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


TEAL, GOLD, WHITE, DIM, RED, VIOLET = '#5ee6d6', '#ffd166', '#f6f4ee', '#8aa0c8', '#ff6b6b', '#b39cff'


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)



# ---------------------------------------------------------------- typeset math
# Formulas are rendered with matplotlib's mathtext (TeX syntax, Computer Modern
# fonts, no LaTeX install needed) and cached as images.
_MATH_CACHE = {}


def math_image(tex, px, color):
    key = (tex, px, color)
    if key not in _MATH_CACHE:
        import matplotlib
        matplotlib.use('Agg')
        from matplotlib.figure import Figure
        from matplotlib.backends.backend_agg import FigureCanvasAgg
        matplotlib.rcParams['mathtext.fontset'] = 'cm'
        fig = Figure(figsize=(1, 1), dpi=100)
        fig.patch.set_alpha(0)
        FigureCanvasAgg(fig)
        t = fig.text(0, 0, f'${tex}$', fontsize=px * 72 / 100, color=color)
        fig.canvas.draw()
        bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
        w, h = int(bb.width) + 8, int(bb.height) + 8
        fig.set_size_inches(w / 100, h / 100)
        t.set_position((4 / w, 4 / h - bb.y0 / h))
        fig.canvas.draw()
        buf = np.asarray(fig.canvas.buffer_rgba()).copy()
        _MATH_CACHE[key] = Image.fromarray(buf, 'RGBA')
    return _MATH_CACHE[key]


class Canvas:
    def __init__(self, w, h, ss=2):
        self.W, self.H, self.ss = w, h, ss
        self.img = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
        self.k = ss * h / 1080.0  # 1 unit = 1 px at 1080p
        self._fonts = {}

    def P(self, x, y):
        """Normalised coords (0..1 of width, 0..1 of height) to pixels."""
        return (x * self.W * self.ss, y * self.H * self.ss)

    def font(self, size):
        px = max(8, int(size * self.k))
        if px not in self._fonts:
            self._fonts[px] = load_font(px)
        return self._fonts[px]

    def line(self, pts, color, width=3, a=1.0):
        if len(pts) < 2:
            return
        self.d.line([self.P(*p) for p in pts], fill=hexc(color, int(255 * a)), width=max(1, int(width * self.k)), joint='curve')

    def dot(self, x, y, r, color, a=1.0):
        cx, cy = self.P(x, y)
        rr = r * self.k
        self.d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=hexc(color, int(255 * a)))

    def ring(self, x, y, r, color, width=2, a=1.0):
        cx, cy = self.P(x, y)
        rr = r * self.k
        self.d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=hexc(color, int(255 * a)), width=max(1, int(width * self.k)))

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=2, a=1.0, fa=None):
        p0, p1 = self.P(x0, y0), self.P(x1, y1)
        self.d.rectangle([min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1])],
                         fill=hexc(fill, int(255 * (fa if fa is not None else a))) if fill else None,
                         outline=hexc(outline, int(255 * a)) if outline else None,
                         width=max(1, int(width * self.k)))

    def poly(self, pts, fill, a=1.0):
        self.d.polygon([self.P(*p) for p in pts], fill=hexc(fill, int(255 * a)))

    def text(self, x, y, s, size=40, color=WHITE, a=1.0, anchor='mm'):
        self.d.text(self.P(x, y), s, font=self.font(size), fill=hexc(color, int(255 * a)), anchor=anchor)

    def math(self, x, y, tex, size=48, color=WHITE, a=1.0, anchor='mm', max_w=0.92):
        """Typeset formula centred (or anchored) at x, y; shrinks to fit max_w of the width."""
        px = max(8, int(size * self.k))
        img = math_image(tex, px, color)
        lim = max_w * self.W * self.ss
        if img.width > lim:
            img = math_image(tex, max(8, int(px * lim / img.width)), color)
        if a < 1.0:
            r, g, b, al = img.split()
            img = Image.merge('RGBA', (r, g, b, al.point(lambda v: int(v * max(0.0, a)))))
        cx, cy = self.P(x, y)
        ox = {'l': 0, 'm': img.width / 2, 'r': img.width}[anchor[0]]
        self.img.alpha_composite(img, (int(cx - ox), int(cy - img.height / 2)))
        return img.width / (self.W * self.ss)

    def dashed(self, p0, p1, color, width=2, dash=0.012, a=1.0):
        (x0, y0), (x1, y1) = p0, p1
        L = math.hypot(x1 - x0, (y1 - y0) * self.H / self.W)
        n = max(1, int(L / dash))
        for i in range(0, n, 2):
            u0, u1 = i / n, min(1, (i + 1) / n)
            self.line([(x0 + (x1 - x0) * u0, y0 + (y1 - y0) * u0), (x0 + (x1 - x0) * u1, y0 + (y1 - y0) * u1)], color, width, a)

    def check(self, x, y, s, color, a=1.0):
        sx = s * self.H / self.W
        self.line([(x - sx, y), (x - sx * 0.3, y + s * 0.7), (x + sx, y - s * 0.8)], color, 5, a)

    def result(self):
        img = self.img.resize((self.W, self.H), Image.LANCZOS) if self.ss != 1 else self.img
        # glow: blur a quarter-size copy (much faster than blurring full size)
        small = img.resize((max(1, self.W // 4), max(1, self.H // 4)), Image.BILINEAR)
        glow = small.filter(ImageFilter.GaussianBlur(radius=1.5 * self.H / 1080)).resize((self.W, self.H), Image.BILINEAR)
        r, g, b, ga = glow.split()
        glow = Image.merge('RGBA', (r, g, b, ga.point(lambda v: int(v * 0.7))))
        comp = np.asarray(Image.alpha_composite(glow, img), dtype=np.float32) * (1 / 255.0)
        alpha = comp[..., 3:4]
        return comp[..., :3] * alpha, alpha


class Plot:
    """A plot box in normalised screen coords with data ranges."""

    def __init__(self, c, box, xr, yr, logx=False):
        self.c, self.box, self.xr, self.yr, self.logx = c, box, xr, yr, logx

    def X(self, x):
        x0, x1 = self.xr
        if self.logx:
            x, x0, x1 = np.log(x), math.log(x0), math.log(x1)
        b = self.box
        return b[0] + (b[2] - b[0]) * (np.asarray(x) - x0) / (x1 - x0)

    def Y(self, y):
        y0, y1 = self.yr
        b = self.box
        return b[3] - (b[3] - b[1]) * (np.asarray(y) - y0) / (y1 - y0)

    def curve(self, xs, ys, color, width=3, a=1.0):
        X, Y = self.X(xs), self.Y(ys)
        b = self.box
        Y = np.clip(Y, b[1] - 0.02, b[3] + 0.02)
        self.c.line(list(zip(X.tolist(), Y.tolist())), color, width, a)

    def axes(self, a=1.0, zero=True):
        b = self.box
        self.c.line([(b[0], b[3]), (b[2], b[3])], DIM, 2, a * 0.8)
        self.c.line([(b[0], b[1]), (b[0], b[3])], DIM, 2, a * 0.8)
        if zero and self.yr[0] < 0 < self.yr[1]:
            y = float(self.Y(0))
            self.c.line([(b[0], y), (b[2], y)], DIM, 1, a * 0.5)


def fmt_int(n):
    return f'{int(round(n)):,}'


# ---------------------------------------------------------------- the visuals
# Each takes (canvas, u, tl, dur, al): u = progress 0..1 through the visual, tl = seconds
# since it started, al = overall fade (0..1).

def v_numberline(c, u, tl, dur, al, upto=60, y=0.62, zeros_above=False):
    isp = data()['isprime']
    x0, x1 = 0.07, 0.93
    reach = ease(u * 1.6)
    c.line([(x0, y), (x0 + (x1 - x0) * reach, y)], DIM, 3, al)
    for n in range(1, upto + 1):
        fx = x0 + (x1 - x0) * n / upto
        if fx > x0 + (x1 - x0) * reach:
            break
        c.line([(fx, y - 0.008), (fx, y + 0.008)], DIM, 2, al * 0.7)
        if isp[n]:
            c.dot(fx, y, 9, GOLD, al)
            if n <= 31:
                c.text(fx, y + 0.045, str(n), 30, GOLD, al)
    if zeros_above:
        zs = data()['zeros'][:12]
        k = ease((u - 0.3) / 0.6)
        c.dashed((0.5, 0.08), (0.5, 0.52), WHITE, 2, a=al * 0.6 * k)
        for i, z in enumerate(zs):
            if i / len(zs) < k:
                c.dot(0.5, 0.52 - 0.42 * z / 60, 8, TEAL, al)


def v1(c, u, tl, dur, al):
    v_numberline(c, u, tl, dur, al)


def v2(c, u, tl, dur, al):
    d = data()
    xmax = 100 * 10 ** (4 * ease(u))
    ymax = float(li(xmax)) * 1.15
    p = Plot(c, (0.1, 0.12, 0.92, 0.85), (2, xmax), (0, ymax))
    p.axes(al)
    xs = np.linspace(2, xmax, 900)
    pis = d['pi'][np.minimum(xs.astype(int), 1_000_000)]
    # staircase: duplicate points for steps
    X = np.repeat(xs, 2)[1:]
    Yv = np.repeat(pis, 2)[:-1]
    p.curve(X, Yv, GOLD, 3, al)
    k = ease((u - 0.1) / 0.3)
    if k > 0:
        p.curve(xs, li(xs), TEAL, 3, al * k)
    c.text(0.1, 0.07, 'primes up to x', 34, GOLD, al, 'lm')
    c.text(0.92, 0.07, 'smooth estimate', 34, TEAL, al * k, 'rm')
    c.text(0.92, 0.9, f'x = {fmt_int(xmax)}', 32, WHITE, al * 0.8, 'rm')


def v3(c, u, tl, dur, al):
    d = data()
    xmax = 1_000_000
    xs = np.linspace(2, xmax, 1600)
    err = d['pi'][xs.astype(int)] - li(xs)
    band = np.sqrt(xs) * np.log(xs) / (8 * np.pi)
    p = Plot(c, (0.08, 0.15, 0.92, 0.85), (0, xmax), (-650, 650))
    p.axes(al)
    reach = ease(u / 0.7)
    m = max(2, int(len(xs) * reach))
    p.curve(xs[:m], err[:m], GOLD, 3, al)
    k = ease((u - 0.4) / 0.4)
    if k > 0:
        p.curve(xs, band, TEAL, 2, al * k)
        p.curve(xs, -band, TEAL, 2, al * k)
        c.text(0.92, 0.1, 'how far the error can wander, if Riemann was right', 28, TEAL, al * k, 'rm')
    c.text(0.08, 0.1, 'error: primes counted minus the estimate', 30, GOLD, al, 'lm')


def v4(c, u, tl, dur, al):
    # 1) the compact definition, 2) the sum written out term by term (it shrinks
    # to fit as terms arrive), 3) Euler's product over the primes.
    k0 = ease(u / 0.12)
    c.math(0.5, 0.2, r'\zeta(s)\;=\;\sum_{n=1}^{\infty}\,\frac{1}{n^{s}}', 64, WHITE, al * k0)
    k = ease((u - 0.1) / 0.4)
    n = int(k * 7 + 0.999)
    if n > 0:
        terms = ['1'] + [r'\frac{1}{%d^{s}}' % m for m in range(2, 8)]
        tex = ' + '.join(terms[:n]) + (r' + \cdots' if n >= 7 else '')
        c.math(0.5, 0.45, r'=\; ' + tex, 56, TEAL, al)
    k2 = ease((u - 0.55) / 0.35)
    if k2 > 0:
        primes = [2, 3, 5, 7, 11]
        m = int(k2 * (len(primes) + 1) + 0.999)
        parts = [r'\frac{1}{1-%d^{-s}}' % p for p in primes[:m]]
        tex = r'\cdot'.join(parts) + (r'\cdots' if m > len(primes) else '')
        c.math(0.5, 0.68, r'=\; ' + tex, 52, GOLD, al * k2)
        c.text(0.5, 0.86, 'one piece for every prime (Euler, 1737)', 32, DIM, al * k2)


def plane(c, al, box=(0.3, 0.06, 0.7, 0.94), tmax=50):
    """Complex plane panel: critical strip and line; returns a mapping function."""
    x0, y0, x1, y1 = box

    def M(re, im):
        return (x0 + (x1 - x0) * (re + 0.5) / 2.0, y1 - (y1 - y0) * im / tmax)
    a, b = M(0, 0), M(1, tmax)
    c.rect(a[0], b[1], b[0], a[1], fill=VIOLET, fa=0.13 * al)
    c.dashed(M(0.5, 0), M(0.5, tmax), WHITE, 2, a=al * 0.7)
    c.line([M(-0.5, 0), M(1.5, 0)], DIM, 2, al * 0.8)
    c.line([M(0, 0), M(0, tmax)], DIM, 1, al * 0.5)
    c.text(*M(0.5, -2.5), '1/2', 30, WHITE, al)
    c.text(*M(0, -2.5), '0', 28, DIM, al)
    c.text(*M(1, -2.5), '1', 28, DIM, al)
    return M


def v5(c, u, tl, dur, al):
    M = plane(c, al)
    zs = data()['zeros']
    zs = zs[zs < 50]
    k = ease((u - 0.15) / 0.7)
    for i, z in enumerate(zs):
        if i < k * len(zs):
            c.dot(*M(0.5, z), 9, GOLD, al)
            c.text(M(0.5, z)[0] + 0.035, M(0.5, z)[1], f'{z:.2f}', 26, GOLD, al * 0.8, 'lm')
    c.text(0.12, 0.5, 'the critical strip', 32, VIOLET, al, 'mm')
    c.text(0.86, 0.5, 'all zeros found\nsit on the line\nreal part = 1/2', 30, WHITE, al * k, 'mm')


def v6(c, u, tl, dur, al):
    M = plane(c, al, box=(0.05, 0.06, 0.4, 0.94))
    T = 2 + 48 * ease(u)
    if 'v6path' not in _CACHE:
        tt = np.linspace(0.5, 50, 2400)
        _CACHE['v6path'] = (tt, zeta(0.5 + 1j * tt))
    tt, zall = _CACHE['v6path']
    m = max(2, int(np.searchsorted(tt, T)))
    ts, zv = tt[:m:2], zall[:m:2]
    cx, cy, sc = 0.7, 0.5, 0.11
    c.line([(cx - 0.25, cy), (cx + 0.25, cy)], DIM, 1, al * 0.6)
    c.line([(cx, cy - 0.4), (cx, cy + 0.4)], DIM, 1, al * 0.6)
    pts = list(zip((cx + sc * zv.real * 1080 / 1920).tolist(), (cy - sc * zv.imag).tolist()))
    c.line(pts, TEAL, 3, al)
    c.dot(*pts[-1], 10, WHITE, al)
    c.ring(cx, cy, 12, GOLD, 3, al)
    c.text(cx, 0.06, 'the value of zeta as you climb the line', 30, TEAL, al)
    for z in data()['zeros']:
        if z < T:
            c.dot(*M(0.5, z), 9, GOLD, al)
    c.text(cx + 0.03, cy + 0.04, '0', 30, GOLD, al, 'lm')


def v7(c, u, tl, dur, al):
    M = plane(c, al, box=(0.3, 0.06, 0.7, 0.94), tmax=50)
    zs = data()['zeros']
    shift = 300 * ease(u) ** 2
    for z in zs:
        h = z - shift * 0.15
        if 0 < h < 50:
            c.dot(*M(0.5, h), 8, GOLD, al)
    rng = np.random.default_rng(3)
    stream = np.sort(rng.uniform(0, 50, 220))
    k = ease((u - 0.25) / 0.5)
    for i, h in enumerate(stream):
        hh = (h - shift) % 50
        if i / len(stream) < k:
            c.dot(*M(0.5, hh), 5, GOLD, al * 0.8)
    count = 10 ** (1 + 11.477 * ease(u))
    c.text(0.86, 0.45, 'height checked', 30, DIM, al)
    c.text(0.86, 0.52, fmt_int(min(count, 3e12)), 40, WHITE, al)
    c.text(0.86, 0.6, 'every zero on the line', 28, GOLD, al * k)


# Illustrative Lean-style lines for the scrolling wall (not quoted from the proof).
_LEAN = ['theorem riemannHypothesis : RiemannHypothesis := by', '  intro s hs htriv hone', '  exact grh_of_one_sided_bound _',
         'lemma lift_divisibility (p : Nat) [Fact p.Prime] :', '    p ^ e | (compositeLift D).det := by', '  simpa using chain_valuation hp hinert',
         'def thetaLift (L : Lattice) : FormSpace -> FormSpace :=', 'lemma slope_bound : slopeMax M <= slope L + log (norm T) := by', '  nlinarith [norm_nonneg T]',
         'theorem main_inequality : G x <= x ^ (1/2 + eps) := by', '  calc _ <= _ := short_forms', '    _ <= _ := enough_forms', '    _ <= _ := integral_forms_long']


def v8(c, u, tl, dur, al):
    n = 26
    off = tl * 9.0
    for i in range(n):
        j = int(off) + i
        y = 0.04 + (i - (off % 1)) * 0.037
        if 0.02 < y < 0.98:
            c.text(0.06, y, _LEAN[j % len(_LEAN)], 24, DIM, al * 0.55, 'lm')
    lines = 17_000_000 * ease(u / 0.7)
    c.rect(0.55, 0.36, 0.95, 0.64, fill='#0b1026', outline=TEAL, a=al, fa=0.85 * al)
    c.text(0.75, 0.43, 'lines of Lean', 30, DIM, al)
    c.text(0.75, 0.52, fmt_int(lines), 56, WHITE, al)
    for i in range(4):
        k = ease((u - 0.55 - i * 0.08) / 0.06)
        if k > 0:
            c.check(0.62 + i * 0.075, 0.6, 0.02, TEAL, al * k)


def waves_data(K=30):
    zs = data()['zeros'][:K]
    xs = np.linspace(2, 100, 1100)
    W = []
    for g in zs:
        rho = 0.5 + 1j * g
        W.append(-2 * np.real(np.exp(rho * np.log(xs)) / rho))
    return xs, np.array(W)


def v9(c, u, tl, dur, al):
    if 'v9' not in _CACHE:
        _CACHE['v9'] = waves_data(30)
    xs, W = _CACHE['v9']
    psi = data()['psi'][xs.astype(int)]
    actual = psi - xs
    p = Plot(c, (0.08, 0.15, 0.92, 0.85), (2, 100), (-8, 8))
    p.axes(al)
    p.curve(xs, actual, WHITE, 2, al * 0.45)
    k = ease(u / 0.85)
    nshow = max(1, int(1 + k * (len(W) - 1)))
    for i in range(min(nshow, 4)):
        p.curve(xs, W[i], [VIOLET, RED, GOLD, '#8ecae6'][i], 2, al * 0.6)
    tot = W[:nshow].sum(axis=0) - math.log(2 * math.pi)
    p.curve(xs, tot, TEAL, 3, al)
    c.text(0.08, 0.09, f'adding the waves from {nshow} zero{"s" if nshow > 1 else ""}', 32, TEAL, al, 'lm')
    c.text(0.92, 0.09, 'the real error in the prime count', 28, WHITE, al * 0.7, 'rm')


def v10(c, u, tl, dur, al):
    if 'v10' not in _CACHE:
        xs = np.exp(np.linspace(math.log(10), math.log(1e10), 900))
        zs = data()['zeros'][:20]
        _CACHE['v10'] = (xs, sum(-2 * np.real(np.exp((0.5 + 1j * g) * np.log(xs)) / (0.5 + 1j * g)) for g in zs) / np.sqrt(xs))
    xs, on = _CACHE['v10']
    beta = 0.5 + 0.3 * ease(u / 0.4)
    g = 21.02
    rho = beta + 1j * g
    off = -2 * np.real(np.exp(rho * np.log(xs)) / rho) / np.sqrt(xs)
    p = Plot(c, (0.08, 0.15, 0.74, 0.85), (10, 1e10), (-6, 6), logx=True)
    p.axes(al)
    p.curve(xs, np.full_like(xs, 2.5), TEAL, 2, al * 0.7)
    p.curve(xs, np.full_like(xs, -2.5), TEAL, 2, al * 0.7)
    p.curve(xs, on, WHITE, 2, al * 0.5)
    k = ease((u - 0.15) / 0.3)
    if k > 0:
        reach = ease((u - 0.3) / 0.6)
        m = max(2, int(len(xs) * reach))
        p.curve(xs[:m], off[:m], RED, 3, al * k)
    c.text(0.08, 0.09, 'waves divided by √x: zeros on the line stay inside the band', 28, WHITE, al * 0.8, 'lm')
    # small plane inset showing the zero sliding
    bx = (0.8, 0.2, 0.96, 0.8)
    M = plane(c, al, box=bx, tmax=30)
    c.dot(*M(0.5, 14.13), 7, GOLD, al)
    c.dot(*M(0.5, 25.01), 7, GOLD, al)
    c.dot(*M(beta, g), 9, RED, al)
    c.text(0.88, 0.12, 'what if?', 32, RED, al * k)


def v11(c, u, tl, dur, al):
    factors = [2, 2, 11, 13, 17, 19]
    k = ease(u / 0.3)
    c.rect(0.12, 0.85 - 0.6 * k, 0.24, 0.85, fill=TEAL, a=al, fa=0.5 * al, outline=TEAL)
    c.text(0.18, 0.9, '184,756', 40, WHITE, al)
    c.text(0.18, 0.95, '= ways to choose 10 of 20', 26, DIM, al)
    for i, f in enumerate(factors):
        kk = ease((u - 0.3 - i * 0.08) / 0.12)
        if kk <= 0:
            continue
        x = 0.36 + i * 0.09
        y = 0.25 + 0.25 * kk
        col = GOLD if f > 10 else DIM
        c.rect(x - 0.035, y - 0.06, x + 0.035, y + 0.06, fill=col, a=al * kk, fa=(0.85 if f > 10 else 0.4) * al * kk)
        c.text(x, y, str(f), 44, '#0b1026', al * kk)
    k2 = ease((u - 0.85) / 0.12)
    c.text(0.62, 0.72, 'every prime between 10 and 20 divides it', 32, GOLD, al * k2)


def suitcase(c, al, box, blocks, fill_k, lid_ok=True, label=None):
    x0, y0, x1, y1 = box
    c.rect(x0, y0, x1, y1, outline=WHITE, width=4, a=al)
    c.rect((x0 + x1) / 2 - 0.04, y0 - 0.05, (x0 + x1) / 2 + 0.04, y0, outline=WHITE, width=4, a=al)
    x = x0 + 0.01
    y = y1 - 0.01
    row_h = 0.09
    for i, (lab, wdt) in enumerate(blocks):
        if i >= fill_k * len(blocks):
            break
        if x + wdt > x1 - 0.01:
            x = x0 + 0.01
            y -= row_h
        over = y - row_h < y0
        col = RED if over else GOLD
        c.rect(x, y - row_h + 0.008, x + wdt, y, fill=col, a=al, fa=0.8 * al)
        c.text(x + wdt / 2, y - row_h / 2, lab, 28, '#0b1026', al)
        x += wdt + 0.006
    if label:
        c.text((x0 + x1) / 2, y1 + 0.05, label, 30, DIM, al)


def v12(c, u, tl, dur, al):
    primes = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
    blocks = [(str(p), 0.03 * math.log(p)) for p in primes]
    suitcase(c, al, (0.3, 0.3, 0.7, 0.8), blocks, ease(u / 0.9), label='the size of the number')
    k = ease((u - 0.75) / 0.2)
    c.text(0.5, 0.15, 'too many primes, and the lid will not close', 34, RED, al * k)


def clock(c, al, cx, cy, R, hours, mult, u, show_curve=True):
    pts = []
    for i in range(361):
        th = 2 * math.pi * i / 360
        f = abs(math.sin(hours * th / 2)) ** mult
        r = R * (1 + 0.35 * f * ease(u))
        pts.append((cx + r * math.cos(th - math.pi / 2) * 1080 / 1920, cy + r * math.sin(th - math.pi / 2)))
    c.ring(cx, cy, R * 1080, DIM, 2, al * 0.6)
    if show_curve:
        c.line(pts, TEAL, 3, al)
    for h in range(hours):
        th = 2 * math.pi * h / hours - math.pi / 2
        x, y = cx + R * math.cos(th) * 1080 / 1920, cy + R * math.sin(th)
        c.dot(x, y, 10, GOLD, al)
        c.text(cx + R * 0.78 * math.cos(th) * 1080 / 1920, cy + R * 0.78 * math.sin(th), str(h), 28, WHITE, al)


def v13(c, u, tl, dur, al):
    mult = 1 + int(min(2, 3 * ease((u - 0.35) / 0.6)))
    clock(c, al, 0.5, 0.56, 0.24, 7, mult, ease(u / 0.35))
    c.text(0.5, 0.05, 'a clock with 7 hours', 34, WHITE, al)
    c.math(0.5, 0.12, r't^{7} - t \equiv 0 \quad \mathrm{at\ every\ hour}', 40, WHITE, al)
    names = {1: 'zero once at each hour', 2: 'zero twice at each hour', 3: 'zero three times at each hour'}
    c.text(0.5, 0.95, names[mult], 32, TEAL, al)


def v14(c, u, tl, dur, al):
    clock(c, al, 0.25, 0.5, 0.2, 7, 2, 1.0)
    c.text(0.25, 0.12, 'clock arithmetic: solved', 30, TEAL, al)
    isp = data()['isprime']
    k = ease(u / 0.5)
    c.line([(0.58, 0.5), (0.58 + 0.36 * k, 0.5)], DIM, 3, al)
    for n in range(2, 40):
        fx = 0.58 + 0.36 * n / 40
        if fx <= 0.58 + 0.36 * k and isp[n]:
            c.dot(fx, 0.5, 8, GOLD, al)
    c.text(0.76, 0.12, 'whole numbers: open', 30, GOLD, al)
    k2 = ease((u - 0.45) / 0.3)
    c.line([(0.42, 0.62), (0.56, 0.62)], WHITE, 3, al * k2)
    c.line([(0.545, 0.6), (0.56, 0.62), (0.545, 0.64)], WHITE, 3, al * k2)
    c.text(0.49, 0.68, 'the same idea?', 32, WHITE, al * k2)


def v15(c, u, tl, dur, al):
    rows, cols = 6, 6
    gx0, gy0, cw, ch = 0.2, 0.2, 0.085, 0.1
    p = 3
    k = ease(u / 0.4)
    heads = ['1', 't', 't^{2}', 't^{3}', 't^{4}', 't^{5}']
    for j in range(cols):
        c.math(gx0 + (j + 0.5) * cw, gy0 - 0.05, heads[j], 38, WHITE, al)
    hl = ease((u - 0.45) / 0.3)
    for i in range(rows):
        c.math(gx0 - 0.04, gy0 + (i + 0.5) * ch, f't = {i}', 30, DIM, al, 'rm')
        for j in range(cols):
            if i * cols + j > k * rows * cols:
                continue
            v = i ** j
            x, y = gx0 + j * cw, gy0 + i * ch
            match = j in (1, 3)
            col = GOLD if (match and hl > 0) else TEAL
            c.rect(x + 0.004, y + 0.006, x + cw - 0.004, y + ch - 0.006, fill=col, a=al, fa=(0.22 + 0.4 * hl * match) * al)
            shown = f'{v % p}' if hl > 0.5 else str(v)
            c.text(x + cw / 2, y + ch / 2, shown, 28, WHITE, al)
    c.text(0.84, 0.3, 'on the clock of 3:', 32, GOLD, al * hl)
    c.math(0.84, 0.37, r'\mathrm{the}\ t\ \mathrm{and}\ t^{3}\ \mathrm{columns}', 34, GOLD, al * hl)
    c.text(0.84, 0.44, 'are identical', 32, GOLD, al * hl)
    k3 = ease((u - 0.75) / 0.2)
    c.text(0.84, 0.6, 'so 3 divides', 32, WHITE, al * k3)
    c.text(0.84, 0.67, 'the determinant', 32, WHITE, al * k3)


def v16(c, u, tl, dur, al):
    primes = [11, 13, 17, 19]
    reps = 1 + int(3 * ease(u / 0.7))
    blocks = [(str(p), 0.022 * math.log(p)) for p in primes] * reps
    grow = 1 + (reps - 1) * 0.55
    w = 0.18 * grow
    suitcase(c, al, (0.5 - w, 0.85 - 0.16 * grow, 0.5 + w, 0.85), blocks, 1.0)
    c.text(0.5, 0.12, f'raise to the power {reps}: {reps}x the primes, {reps}x the size', 34, WHITE, al)
    k = ease((u - 0.7) / 0.2)
    c.text(0.5, 0.2, 'nothing gained', 34, RED, al * k)


def v17(c, u, tl, dur, al):
    n = 5
    k = ease(u / 0.5)
    for i in range(n):
        if i > k * n:
            break
        cx = 0.12 + i * 0.17
        cy = 0.3
        ang = tl * 0.4 + i * 0.5
        for a in range(-2, 3):
            for b in range(-2, 3):
                x = (a * math.cos(ang) - b * math.sin(ang)) * 0.018
                y = (a * math.sin(ang) + b * math.cos(ang)) * 0.03
                c.dot(cx + x, cy + y, 4, TEAL if i % 2 == 0 else VIOLET, al)
        if i < n - 1 and i + 1 <= k * n:
            c.line([(cx + 0.06, cy), (cx + 0.11, cy)], WHITE, 2, al)
            c.line([(cx + 0.1, cy - 0.015), (cx + 0.11, cy), (cx + 0.1, cy + 0.015)], WHITE, 2, al)
    c.text(0.5, 0.12, 'a chain of maps between symmetric lattices', 32, WHITE, al)
    k2 = ease((u - 0.45) / 0.4)
    if k2 > 0:
        x = 1e4
        ms = np.linspace(5, 400, 400)
        p = Plot(c, (0.12, 0.5, 0.88, 0.9), (5, 400), (0, 2200))
        p.axes(al * k2, zero=False)
        p.curve(ms, x / ms, GOLD, 3, al * k2)
        p.curve(ms, ms, RED, 3, al * k2)
        p.curve(ms, x / ms + ms, TEAL, 2, al * k2 * 0.8)
        mx = float(p.X(100))
        c.dashed((mx, 0.5), (mx, 0.9), WHITE, 2, a=al * k2)
        c.text(mx, 0.46, 'best length ≈ √x', 30, WHITE, al * k2)
        c.text(0.86, 0.6, 'errors that grow', 26, RED, al * k2, 'rm')
        c.text(0.14, 0.53, 'errors that shrink', 26, GOLD, al * k2, 'lm')


def v18(c, u, tl, dur, al):
    n = 3
    ang = tl * 0.35
    cx, cy, s = 0.38, 0.52, 0.09
    rank = 1 + int(2.999 * ease((u - 0.2) / 0.7))
    cos, sin = math.cos(ang), math.sin(ang)
    pts = []
    for i in range(n):
        for j in range(n):
            for k in range(n):
                x, y, z = i - 1, j - 1, k - 1
                xr = x * cos - z * sin
                zr = x * sin + z * cos
                tilt = 0.55
                yr = y * math.cos(tilt) - zr * math.sin(tilt)
                zr2 = y * math.sin(tilt) + zr * math.cos(tilt)
                pts.append((zr2, cx + xr * s * 1080 / 1920 * 1.3, cy + yr * s, k))
    for zr, x, y, k in sorted(pts):
        col = GOLD if k < rank else DIM
        c.dot(x, y, 13, col, al * (0.55 + 0.15 * (zr + 1)))
    c.text(cx, 0.12, 'a tensor: numbers in a grid with three directions', 32, WHITE, al)
    digits = int(tl * 3) % 27
    d = [digits // 9, (digits // 3) % 3, digits % 3]
    c.text(0.78, 0.4, 'digits in base 3', 30, DIM, al)
    c.text(0.78, 0.5, ' '.join(str(x) for x in d), 64, TEAL, al)
    c.text(0.78, 0.65, f'rank grows: {rank}', 32, GOLD, al)


def v19(c, u, tl, dur, al):
    v_numberline(c, max(u, 0.7), tl, dur, al, upto=60, y=0.75, zeros_above=True)


VISUALS = {f'V{i}': f for i, f in enumerate(
    [None, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19]) if f}

FADE = 0.7


class Overlay:
    """Called by tools/render_visuals.py once per frame."""

    def __init__(self, timings, w, h, style=None, ss=None):
        self.full = (w, h)
        if h > w:  # vertical shorts: draw a 16:9 panel in the middle of the frame
            h = int(round(w * 9 / 16 / 2)) * 2
        # supersample small renders for smooth lines; full HD is sharp enough without
        self.w, self.h, self.ss = w, h, (ss if ss else (2 if h <= 720 else 1))
        vis = (timings or {}).get('visuals', [])
        end = (timings or {}).get('speech_end') or (timings or {}).get('duration', 0)
        self.sched = []
        for i, v in enumerate(vis):
            stop = vis[i + 1]['at'] if i + 1 < len(vis) else end + 2.0
            self.sched.append((v['id'], v['at'], stop))
        data()

    def frame(self, t):
        """Return (rgb, alpha, dim) or None. dim: how much to darken the base field."""
        layers = []
        for vid, a, b in self.sched:
            if a - FADE <= t <= b + FADE and vid in VISUALS:
                al = min(1.0, (t - (a - FADE)) / FADE, ((b + FADE) - t) / FADE)
                layers.append((vid, a, b, max(0.0, al)))
        if not layers:
            return None
        c = Canvas(self.w, self.h, self.ss)
        dim = 0.0
        for vid, a, b, al in layers:
            dur = max(0.5, b - a)
            u = min(1.0, max(0.0, (t - a) / dur))
            VISUALS[vid](c, u, t - a, dur, al)
            dim = max(dim, al)
        rgb, alpha = c.result()
        W, H = self.full
        if (W, H) != (self.w, self.h):
            top = (H - self.h) // 2
            R = np.zeros((H, W, 3), np.float32)
            A = np.zeros((H, W, 1), np.float32)
            R[top:top + self.h], A[top:top + self.h] = rgb, alpha
            rgb, alpha = R, A
        return rgb, alpha, 0.7 * dim


# ---------------------------------------------------------------- previews

def _main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--still')
    ap.add_argument('--clip')
    ap.add_argument('--at', type=float, default=0.6, help='progress 0..1 for --still')
    ap.add_argument('--dur', type=float, default=10.0)
    ap.add_argument('--out', required=True)
    ap.add_argument('--width', type=int, default=1280)
    ap.add_argument('--height', type=int, default=720)
    ap.add_argument('--fps', type=int, default=24)
    args = ap.parse_args()
    w, h = args.width, args.height
    bg = np.zeros((h, w, 3), np.float32) + np.array([7, 11, 31], np.float32) / 255
    vid = args.still or args.clip
    timings = {'visuals': [{'id': vid, 'at': 0.0}], 'speech_end': args.dur - 2.0, 'duration': args.dur}
    ov = Overlay(timings, w, h)
    if args.still:
        r = ov.frame(args.at * args.dur)
        rgb, a, dim = r
        img = bg * (1 - a) + rgb
        Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(args.out)
        return
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}',
           '-r', str(args.fps), '-i', '-', '-c:v', 'libx264', '-crf', '22', '-pix_fmt', 'yuv420p', args.out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(int(args.dur * args.fps)):
        r = ov.frame(fi / args.fps)
        img = bg if r is None else bg * (1 - r[1]) + r[0]
        proc.stdin.write((np.clip(img, 0, 1) * 255).astype(np.uint8).tobytes())
    proc.stdin.close()
    proc.wait()


if __name__ == '__main__':
    sys.exit(_main())

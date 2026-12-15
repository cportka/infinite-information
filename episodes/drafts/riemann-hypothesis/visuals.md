# Visual plan: Proving the Riemann Hypothesis

Each `::visual Vn` line in script.md starts an animation on the next spoken sentence and runs
until the next visual starts. Timing comes from the voiceover alignment (timings.json), so the
animation for each step plays while Chris is describing that step.

Look: thin glowing lines and points on the slow drifting colour field (the show's base layer,
dimmed under the graphs). Palette from style.json: deep navy background, teal for curves,
gold for primes and zeros, white for labels. Labels are few and large enough for a phone.
All graphs are computed from real data (prime counts, actual zeta zeros and values), not drawn by hand.

| Visual | Section | What it shows | Data or math behind it |
|---|---|---|---|
| V1 | S1 | Number line drawing itself; primes light up as gold dots with uneven gaps | Primes up to about 60 |
| V2 | S2 | Prime staircase π(x) rising one step per prime; smooth estimate li(x) fades in on top; camera zooms out from x = 100 to x = 10⁶ and the two hug | π(x) by sieve; li(x) by numerical integral |
| V3 | S3 | The error π(x) − li(x) as a jagged line; a band opens around it: under RH the error stays below √x · log x / (8π) for x ≥ 2657 | Same data as V2 |
| V4 | S4 | ζ(s) in sigma notation, then the sum written out term by term (shrinks to fit as terms arrive), then Euler's product over the primes | Typeset with matplotlib mathtext (Computer Modern), animated |
| V5 | S5 | Complex plane; the critical strip 0 < Re s < 1 shades in; dashed line at 1/2; zeros appear as glowing points at their true heights | First zeros: 14.13, 21.02, 25.01, 30.42, 32.94, 37.59, 40.92, 43.33 ... (computed) |
| V6 | S6 | ζ(1/2 + it) traced as a moving point making loops; each pass through the origin lights the matching zero on the line in V5 | ζ on the critical line for t from 0 to about 50 (computed) |
| V7 | S7 | Zeros multiply into a dense column racing upward; counter climbs to 3,000,000,000,000 | First few hundred zeros, then a stylised stream |
| V8 | S8 | Wall of Lean code scrolling too fast to read; line counter to 17,000,000; check marks appear one by one | Illustrative Lean-style lines (not quoted from the proof), dimmed |
| V9 | S9 | One wave per zero, x^(1/2)·cos(γ log x)-style wiggles, fading in and summing to the jagged error curve from V3 | Explicit formula with the first 20 to 50 zeros |
| V10 | S10 | One zero slides off the line to the right; its wave grows like x^β, breaks out of the √x band and keeps climbing | Hypothetical zero sliding to β = 0.8 (exaggerated so the growth is visible), in red, labelled "what if?"; waves divided by √x so on-line zeros stay inside a flat band |
| V11 | S11 | 184,756 as a tall bar; its prime factors drop out as blocks 2, 2, 11, 13, 17, 19; the blocks 11 to 19 glow | C(20,10) = 2²·11·13·17·19 |
| V12 | S12 | Suitcase of fixed size; prime blocks pack in; too many and the lid won't close | Block sizes proportional to log p |
| V13 | S13 | Clock with 7 positions; a curve touches zero at every hour, then flattens to show double and triple zeros | t⁷ − t over the integers mod 7 |
| V14 | S14 | Split screen: clock world on the left, number line of primes on the right, arrow "the same idea?" | — |
| V15 | S15 | Grid of powers 1, t, t², t³... for rows 0, 1, 2, 3...; for the prime 3 the columns t and t³ flash the same colour (they match mod 3) | Vandermonde matrix, entries mod p |
| V16 | S16 | Suitcase again: blocks repeat several times; raising the number to a power grows the suitcase at the same rate, so nothing is gained | — |
| V17 | S17 | Chain of rotating point lattices mapping into one another; two error curves (one falling, one rising with chain length m) cross at m ≈ √x | Error terms of size x/m and m |
| V18 | S18 | A 3D array (tensor) rotating; base-q digits roll like an odometer along one edge; coloured slices show its rank increasing | q = 3 or 5, small example |
| V19 | S19 | Number line from V1 returns; above it the zeros rise in their straight line | Reuse V1 and V5 |

Notes
- V10 is the only picture of something false (an off-line zero). It's drawn in a different colour and labelled "what if".
- V17 and V18 are illustrations of the ideas, not literal pictures of the proofs' objects; the script says so in words.
- Flashes (tiling, attractor, mandelbrot, moire) stay as short accents between visuals.

## Draft 3 changes (Dec 14, 2026)
- One visual per script section, so every animation starts on a real pause in the recording (sync was off when visuals started mid-section).
- Formulas (V4, V13, V15) are typeset as proper math with `Canvas.math()` instead of plain text.

## Status (Dec 14, 2026)
All 19 visuals are built in `code/visuals.py` and run automatically in the build: each starts on
the sentence after its `::visual` line. To look at one without audio:

```
python3 episodes/drafts/riemann-hypothesis/code/visuals.py --still V6 --at 0.6 --out v6.png
python3 episodes/drafts/riemann-hypothesis/code/visuals.py --clip V9 --dur 12 --out v9.mp4
```

Render cost: the overlay adds about 90 ms per frame at 1080p in Claude's workspace, so the full
build takes roughly 20 to 25 minutes longer than an episode without visuals. Previews (480p) are quick.

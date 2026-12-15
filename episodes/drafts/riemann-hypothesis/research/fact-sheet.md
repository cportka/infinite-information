# Fact sheet: Proving the Riemann Hypothesis (draft 3)

Every factual claim in script.md, what it rests on, and what it was checked against.
Checked by Claude, Dec 14, 2026. Status claims are as of this date: re-check before recording.

| # | Claim (as said in the script) | Source | Checked against | OK? |
|---|---|---|---|---|
| 1 | 167 years since 1859 | [2] | 2026 − 1859 | Yes |
| 2 | Good estimate for primes proved by the end of the 1800s | [1], [2] | [2]: Hadamard and de la Vallée Poussin, 1896 | Yes |
| 3 | Riemann's 1859 paper was six manuscript pages | [2] | Clay page | Yes |
| 4 | Zeta: 1 + 1/2^s + 1/3^s + ...; Euler showed it's built from primes | [1] | Bombieri (Euler product) | Yes |
| 5 | Zeros control the error in counting primes | [1] | Bombieri (explicit formula) | Yes |
| 6 | RH: all nontrivial zeros have real part 1/2 | [1] | Bombieri | Yes |
| 7 | If true, error about the square root of x | [1] | π(x) = Li(x) + O(√x log x) | Yes |
| 8 | Hilbert's list, 1900; Millennium Prize, 2000, $1 million | [2], [3] | Clay page; AP | Yes |
| 9 | Every zero up to height 3 trillion is on the line | [4] | arXiv abstract | Yes |
| 10 | In 2026 an Anthropic AI model proved at least 67% of zeros are on the line | [5] | Anthropic post: lower bound 67.2% (Aug 2026) | Yes |
| 11 | Nov 20, 2026, Alpöge (Anthropic) believed that, working with Claude, he'd found a proof | [7] | Quanta quotes his note | Yes |
| 12 | About 17 million lines of Lean | [3], [8] | AP; Lean post | Yes |
| 13 | Independent groups checked the code; ~76,000-line version passed days later | [8], [9] | Lean post (Nov 21); Rubinstein records (Nov 25–26) | Yes |
| 14 | Mathematicians are working to understand it | [7] | Quanta | Yes |
| 15 | Error in counting primes is a sum of waves, one per zero | [1], [10] | Explicit formula (Bombieri; guide's formula for G(x)) | Yes |
| 16 | A zero on the line gives a wave growing like √x; off the line, faster | [10] | Guide: term of size x^β | Yes |
| 17 | An off-line zero would push the prime count up again and again | [10], [12] | Guide; OpenAI §1.2 and Part I ("a persistent excess of primes") | Yes |
| 18 | Enough to prove an upper limit on a weighted prime count of about √x; both proofs aim for this | [10], [12] | Guide steps 1, 8; OpenAI §1.2 "shape of the proof" | Yes |
| 19 | Chebyshev's trick: divisibility vs size | [10] | Guide | Yes |
| 20 | 20 choose 10 = 184,756, divisible by 11, 13, 17, 19; bounded growth (≤ 4^n) | [10], arithmetic | Computed | Yes |
| 21 | Chebyshev only gets the count within a constant factor | [10] | Guide: c₁n ≤ ψ(n) ≤ c₂n | Yes |
| 22 | A version of RH for curves over finite fields has been proved | [1] | Bombieri: proved for varieties over finite fields (Deligne) | Yes |
| 23 | Stepanov 1969 elementary method; Bombieri simplified it | [12] | OpenAI §1.2 and references | Yes (original papers not read) |
| 24 | Idea: a function that vanishes at every point many times, with small size, bounds the number of points | [12] | OpenAI §1.2.1, inequality (1.1) | Yes |
| 25 | On a 7-hour clock, one formula is zero at every hour | [12] | OpenAI Example 1.3 (t^Q − t) | Yes |
| 26 | Running this with whole numbers is where it got stuck | [12] | OpenAI §1.2.2, "first attempt" | Yes, paraphrase |
| 27 | Grid of powers; its determinant is the product of differences, so nonzero | [12] | OpenAI §1.2.2 (Vandermonde) | Yes |
| 28 | On a prime's clock two columns match (Fermat); so the determinant is divisible by that prime, for every prime up to a size | [12] | OpenAI §1.2.2 | Yes |
| 29 | Raising to a power multiplies size equally; no gain | [12] | OpenAI, "Creating multiplicity" | Yes |
| 30 | Alpöge: chain of maps using theta functions; chain plays the role of Stepanov's multiplicity | [6], [10], [12] | Note; guide; OpenAI §1.1 describing the note | Yes |
| 31 | Smooth divisibility, no rounding; size computed precisely | [10] | Guide | Yes |
| 32 | Errors balance at about √x steps; gives the 1/2 | [6], [10] | Note; guide §I.8 | Yes |
| 33 | OpenAI preprint, December, very different route; claims ERH for every number field | [12] | Abstract, §1.1 | Yes |
| 34 | Digits in the base of an extra prime; tensors (arrays with several indices); a Frobenius fact (b^m ≡ b mod q) builds in multiplicity | [12] | §1.2, (1.13)–(1.14), "arithmetic tensor geometry" | Yes, simplified |
| 35 | Mathematicians still checking and learning to read both | [7], [12] | Quanta; OpenAI is a preprint | Yes |

## Added for draft 3 (Dec 14, 2026)

| # | Claim (as said in the script) | Source | Checked against | OK? |
|---|---|---|---|---|
| 36 | The smooth estimate was proved in 1896 | [2] | Clay page: Hadamard and de la Vallée Poussin, 1896 | Yes |
| 37 | Up to a million there are 78,498 primes and the smooth curve is off by about 130 | computed | Sieve: π(10⁶) = 78,498; li(10⁶) ≈ 78,627.5 | Yes |
| 38 | Euler found the product more than a century earlier | [1] | Euler product, 1737 (122 years before 1859) | Yes |
| 39 | "More than two thirds" of zeros on the line | [5] | 67.2% > 66.7% | Yes |
| 40 | Every zero that matters sits inside a narrow strip | [1] | Nontrivial zeros lie in 0 < Re s < 1 (proved) | Yes |
| 41 | Determinant is never zero as long as the rows start from different numbers | [12] | Vandermonde: product of differences | Yes |
| 42 | "The same thing happens for every small prime": primes smaller than the number of columns | [12] | OpenAI §1.2.2 | Yes, simplified |

## Wording to be careful with
- "Both claiming the same summit": the script does not say the OpenAI proof is verified. It is a preprint.
- S7 to S9 simplify two long, technical proofs into one storyline (divisibility against size, plus multiplicity). The OpenAI paper itself frames its argument this way (Stepanov and Bombieri). Alpöge's note says his chain of theta lifts plays the role of Stepanov's multiplicity. The Chebyshev framing comes from the Waterloo guide [10], which was drafted with AI models.
- Re-check [7], [8], [9] and [11] right before recording.
- Conflict of interest: this research was done by Claude, an Anthropic model, about a result found with Claude.

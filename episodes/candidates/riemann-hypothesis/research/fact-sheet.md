# Fact sheet: Proving the Riemann Hypothesis

Every factual claim in script.md, what it rests on, and what it was checked against.
Checked by Claude, Dec 14, 2026. Status claims are as of this date.

| # | Claim (as said in the script) | Source | Checked against | OK? |
|---|---|---|---|---|
| 1 | 167 years since 1859 | arithmetic, [2] | 2026 − 1859 | Yes |
| 2 | Primes up to a number: a good estimate was proved by the end of the 1800s | [1], [2] | [2]: Hadamard and de la Vallée Poussin, 1896 | Yes |
| 3 | Riemann's 1859 paper was six manuscript pages | [2] | Clay page | Yes |
| 4 | Zeta: 1 + 1/2^s + 1/3^s + ...; Euler showed it's built from the primes (Euler product) | [1] | Bombieri | Yes |
| 5 | Its zeros control the error in counting primes | [1] | Bombieri (explicit formula) | Yes |
| 6 | RH: all nontrivial zeros have real part 1/2 | [1] | Bombieri | Yes |
| 7 | If true, error about the square root of x | [1] | Bombieri: π(x) = Li(x) + O(√x log x) | Yes, "about" covers the log |
| 8 | Hilbert's list, 1900 | [2] | Clay page (8th of 23) | Yes |
| 9 | Clay Millennium Prize, 2000, $1 million | [3] | AP | Yes |
| 10 | Every zero up to height 3 trillion is on the line | [4] | arXiv abstract | Yes |
| 11 | Best proven share on the line was a little over 40% for decades | [1], [5] | Bombieri ("more than 40%"); Anthropic post (previous bound 41.6%) | Yes |
| 12 | Aug 2026: an Anthropic AI model raised the share to 67.2%; Anthropic didn't expect it to lead to a proof | [5] | Anthropic post | Yes |
| 13 | Nov 20, 2026: Alpöge, Anthropic mathematician, posted a short note on his website | [3], [6] | AP; the note itself | Yes |
| 14 | "I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis" (paraphrased in script) | [7] | Quanta quotes the note's opening line | Yes; the copy of the note read here opens differently, so the script paraphrases |
| 15 | Method also covers the Generalized Riemann Hypothesis | [6] | The note | Yes |
| 16 | About 17 million lines of Lean | [3], [8] | AP; Lean community post | Yes |
| 17 | Within a day, mathematicians outside Anthropic rebuilt and checked it | [7], [8] | Quanta (Sutherland, DeDeo); Lean post Nov 21 | Yes |
| 18 | Lean community: the statement is RH; several independent checkers accepted it | [8] | Lean post | Yes |
| 19 | Shorter version (~76,000 lines) passed checks a few days later | [9] | Released Nov 25, checked Nov 26 | Yes |
| 20 | Step 1: a zero off the line would make a smoothed prime count grow too fast; enough to bound it by about √x | [10] | Guide, steps 1 and "How zeros are ruled out" | Yes |
| 21 | Step 2: Chebyshev's argument (divisibility vs size) | [10] | Guide | Yes |
| 22 | 20 choose 10 = 184,756; divisible by 11, 13, 17, 19; below 4^10 | arithmetic | Computed | Yes |
| 23 | Rounding hides the information needed | [10] | Guide (floor-function fractional parts) | Yes |
| 24 | "Chebyshev's argument, run with a far better number" | [10] | Guide's own summary ("integer" in the original) | Yes, close paraphrase |
| 25 | New number built from theta functions; divisibility follows a smooth ramp; size computed precisely | [10] | Guide, sections on divisibility and size | Yes |
| 26 | Chain of steps; errors balance at about √x steps; that gives the 1/2 | [6], [10] | Note (chain length ~√X); guide §I.8 | Yes |
| 27 | Works first for a special family of primes, then extended to all | [10] | Guide (inert primes, then all primes) | Yes |
| 28 | Checked by several independent teams, using only Lean's standard axioms | [8], [9] | Lean post; Rubinstein's records (three standard axioms) | Yes |
| 29 | Alpöge to AP: "Does that mean I understand it? Not yet." | [3] | AP | Yes, exact quote |
| 30 | Some experts said parts of the note don't make sense as written | [7] | Quanta (Radziwill: "nonsensical statements") | Yes |
| 31 | The guide is a draft and doesn't prove every step itself | [9], [10] | Both say work in progress; main inequality reduced to unproved hypotheses | Yes |
| 32 | Alpöge plans to understand, simplify and write it up | [6] | The note | Yes |
| 33 | Same day, a separate human-written proof; number theorists holding back judgment | [7] | Quanta (Masullo, shared by Vakil) | Yes |
| 34 | Clay, early December: historic; road to understanding demanding; rules predate formal verification | [11] | Clay update, Dec 4 | Yes |
| 35 | A person brought intuition, AI much of the technical work, as Alpöge describes it | [6] | The note | Yes |

## Wording to be careful with
- Say "a proof has been announced and machine-checked", not "mathematicians have accepted a proof". Human understanding and peer review are still ahead.
- Section S5 is a high-level picture taken from one working guide [10], which was itself drafted with AI models. Experts may later explain it differently.
- Re-check [7], [9] and [11] right before recording; new checks, write-ups or claims (for example OpenAI's December 12 manuscripts) may need a line.
- Conflict of interest: this research was done by Claude, an Anthropic model, about a result found with Claude. The script states the claim and its checks plainly and keeps the caveats.

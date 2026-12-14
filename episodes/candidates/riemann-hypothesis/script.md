# Proving the Riemann Hypothesis

<!--
Candidate script for episode 001 (added by Chris on Dec 14, 2026). Draft 1, Dec 14, 2026.
A simple explanation of the problem, then a high-level view of the November 2026 proof.
Status in this script is as of Dec 14, 2026: re-check before recording, because it moves fast.
"## [Sn]" starts a section: pause about 2 seconds there when recording.
[n] markers point to research/sources.md and are not read aloud. "::flash" lines are not read.
-->

## [S1] Cold open
Two, three, five, seven, eleven, thirteen. The prime numbers, the numbers that can't be split into smaller whole numbers multiplied together.

They look random. There's no simple rule for where the next one will be. And yet, for 167 years, mathematicians have had a precise guess about the hidden order underneath them.

That guess is called the Riemann Hypothesis. And in November 2026, a mathematician announced a proof of it, found working with an AI.

So what is the problem? And how does the proof work?

## [S2] The problem, simply
Start with a simple question. How many primes are there up to a given number?

Primes get rarer as numbers get bigger, but they thin out in a remarkably steady way. By the end of the 1800s, mathematicians had proved a good estimate for how many primes there are up to any number [1][2].

But an estimate has an error. Sometimes there are a few more primes than it predicts, sometimes a few fewer. The real question is, how big can that error get?

In 1859, the German mathematician Bernhard Riemann wrote a paper just six manuscript pages long that changed how people think about this question [2]. He used a function we now call the zeta function [1].

Here's the idea in plain terms. You add up one, plus one over two, plus one over three, plus one over four, and so on, with each term raised to some power [1]. Euler had already shown that this sum is secretly built out of the primes [1]. So it carries information about all of them at once.
::flash mandelbrot
Riemann found a way to extend that function to complex numbers, and he showed that its zeros, the places where it equals zero, control the error in counting primes [1]. If you know where the zeros are, you know how far the primes can stray from the estimate.

Riemann guessed that all the important zeros sit on one single straight line [1]. In the usual coordinates, every one of them has real part exactly one half [1]. That guess is the Riemann Hypothesis.

If it's true, the primes are as orderly as they could possibly be. The error in counting them stays about as small as the square root of the number you're counting up to [1].

## [S3] Why it was so hard
For more than a century and a half, nobody could prove it.

It was on David Hilbert's famous list of problems in 1900 [2]. In 2000, the Clay Mathematics Institute made it one of seven Millennium Prize Problems, with a million-dollar prize [2][3].

The evidence was overwhelming. Computers had checked every zero up to a height of three trillion, and every single one was on the line [4]. Mathematicians had also proved that a large share of all the zeros are on it. For decades, the best result was a little over 40 percent [1][5].

In August 2026, an AI model at Anthropic raised that proven share to 67.2 percent [5]. But Anthropic said it didn't expect those methods to lead to a proof [5].

Then, three months later, something much bigger happened.

## [S4] The announcement
On November 20, 2026, Levent Alpöge, a mathematician at Anthropic, posted a short note on his website [3][6]. He said he believed that, working with Claude, he had found a proof of the Riemann Hypothesis [7]. He says the method also covers a wider family of related problems, the Generalized Riemann Hypothesis [6].

What made people take it seriously was the form of the proof. It wasn't a paper for humans to read. It was about 17 million lines of code in Lean, a computer language for writing proofs that a machine can check step by step [3][8].
::flash tiling
Within a day, mathematicians outside Anthropic had rebuilt and checked it [7][8]. The Lean community announced that the statement being proved really is the Riemann Hypothesis, and that several independent checkers had accepted the proof [8]. A few days later, a much shorter version, about 76,000 lines, also passed the checks [9].

## [S5] How the proof works
So what is the actual idea? Mathematicians are still working it out, partly with the help of AI. But a picture is starting to come together. Here's the outline, as one detailed guide to the proof lays it out [10].

Step one is to turn the question about zeros back into a question about primes. If a zero were off the line, a certain smoothed count of primes would eventually grow faster than it should [10]. So it's enough to show that this count never gets bigger than about the square root of the number you're counting up to [10].

Step two goes back to an old trick from the 1800s, by the Russian mathematician Pafnuty Chebyshev [10]. Take one carefully chosen, very large whole number. Every prime in a certain range divides into it, so it has to be at least as big as all those primes multiplied together. But you can also show it isn't too big. So the primes can't be too plentiful [10].

Here's a small example. The number of ways to choose 10 things out of 20 is 184,756. Every prime between 10 and 20, that's 11, 13, 17 and 19, divides into it exactly. And Chebyshev could show that numbers like this never grow faster than a certain rate. So the primes in each range are squeezed between what divides the number and how big the number can be [10].

Think of it like a suitcase. You know everything in a certain group has to fit inside, and you know how big the suitcase is. So you know there can't be too many things.

Chebyshev's trick works, but it's blunt. Whole numbers come with rounding, and that rounding hides exactly the information you'd need to get the error down to a square root [10].
::flash attractor
Step three is the new idea. The guide sums it up as Chebyshev's argument, run with a far better number [10]. Instead of an ordinary whole number, the proof builds a new kind of number out of highly symmetric functions called theta functions [10]. How often each prime divides into this number follows a smooth ramp, with no rounding [10]. And its size can be calculated very precisely [10]. Comparing the two gives a much sharper limit on the primes [10].

Step four is where the one half comes from. The proof doesn't build this number once. It builds it through a chain of steps [6][10]. Some errors shrink as the chain gets longer, and others grow. They balance when the number of steps is about the square root of the number you're counting up to [10]. And that square root is exactly the one half in the Riemann Hypothesis [10].

There's one more twist. The argument first works for a special family of primes, and then a further step extends it to all primes [10].

## [S6] Where it stands
So, is the Riemann Hypothesis proved?

The computer proof has been checked by several independent teams, using only Lean's standard starting rules [8][9]. That's why many mathematicians take it so seriously.

But a proof is also supposed to give people understanding, and that part has only just begun. Alpöge himself told the Associated Press, "Does that mean I understand it? Not yet." [3] Some experts have said parts of his four-page note don't make sense as written [7]. The guide I've described is a working draft. It doesn't yet prove every step itself. For some, it points back to the computer proof [9][10].

Alpöge has said he plans to understand the argument, simplify it, and write it up properly [6]. On the same day as his note, a separate, human-written proof was shared by another mathematician, and number theorists have held back judgment on that one [7].

In early December, the Clay Institute called the announcement historic, and said the road to real human understanding will be demanding [11]. Its prize rules, it noted, were written before computer-checked proofs were well developed [11].

## [S7] What it means
For most of history, a proof was something a person could read and understand. This one is, for now, something a machine has checked and people are still learning to read.

It's also a new way of working. A person brought the intuition, and an AI did much of the technical work, as Alpöge describes it [6]. That raises questions mathematicians are only starting to argue about. Is a proof that no one fully understands yet really finished? Or is understanding a second step that comes after?

## [S8] Close
Here's what we know. The primes are orderly in exactly the way Riemann guessed. A computer has checked a proof of it, line by line. And the people who study primes are now working to understand why it's true.

Next week, something new. Until then, notice the next prime number you come across. There's a little more order in it than there used to be.

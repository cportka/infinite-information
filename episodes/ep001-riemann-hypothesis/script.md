# Proving the Riemann Hypothesis

<!--
Episode 001 script (Chris chose it on Dec 14, 2026). Draft 2, Dec 14, 2026.
Changes from draft 1 (Chris's notes): removed the old "where it stands" section, cut the
"why it was hard" and "announcement" sections to about half, and used the time for a
step-by-step walkthrough of the question and the proof ideas, each step with its own visual.

"## [Sn]" starts a section: pause about 2 seconds there when recording.
[n] markers point to research/sources.md and are not read aloud.
"::visual" lines are animation directions (full specs in visuals.md). They are not read aloud.
"::flash" lines are short detail flashes. They are not read aloud.
Status lines are as of Dec 14, 2026: re-check them before recording.
-->

## [S1] Cold open
::visual V1 | Number line drawing itself left to right; primes light up as dots (2, 3, 5, 7, 11, 13...), gaps between them uneven.
Two, three, five, seven, eleven, thirteen. The prime numbers, the numbers that can't be split into smaller whole numbers multiplied together.

They look random. There's no simple rule for where the next one will be. And yet, for 167 years, mathematicians have had a precise guess about the hidden order underneath them.

That guess is called the Riemann Hypothesis. And in November 2026, a mathematician announced a proof of it, found working with an AI.

So what is the question? And how does the proof work?

## [S2] The question
::visual V2 | Prime staircase: a step graph counting primes up to x, rising by one at each prime; a smooth curve (the estimate) slides in on top. Zoom out from x = 100 to x = 1,000,000; the staircase hugs the curve.
Start with a simple question. How many primes are there up to a given number?

Primes get rarer as numbers get bigger, but they thin out in a remarkably steady way. By the end of the 1800s, mathematicians had proved a good estimate for how many primes there are up to any number [1][2].
::visual V3 | Error plot: the gap between the staircase and the smooth curve, drawn as a jagged line wandering above and below zero; a shaded band, about the square root of x wide, opens around it.
But an estimate has an error. Sometimes there are a few more primes than it predicts, sometimes a few fewer. The real question is, how big can that error get?

In 1859, Bernhard Riemann wrote a paper just six manuscript pages long that changed how people think about this question [2]. He used a function we now call the zeta function [1].
::visual V4 | The sum 1 + 1/2^s + 1/3^s + ... written out, terms appearing one by one; then it rearranges into a product with one factor per prime, each prime lighting up as its factor appears.
Here's the idea in plain terms. You add up one, plus one over two, plus one over three, and so on, with each term raised to some power [1]. Euler had already shown that this sum is secretly built out of the primes [1]. So it carries information about all of them at once.
::visual V5 | The complex plane: a vertical strip between 0 and 1 shades in; a dashed line at one half runs up the middle. Zeros appear as glowing points, all landing on the dashed line, climbing upward (heights about 14.1, 21.0, 25.0, 30.4...).
Riemann found a way to extend that function to complex numbers, and he showed that its zeros, the places where it equals zero, control the error in counting primes [1]. He guessed that all the important zeros sit on one single straight line [1]. In the usual coordinates, every one of them has real part exactly one half [1]. That guess is the Riemann Hypothesis.
::visual V6 | Zeta along the critical line: the value of zeta drawn as a moving point tracing a looping spiral in the plane; every time the curve passes through the origin, a zero lights up on the line in V5 beside it.
If it's true, the primes are as orderly as they could possibly be. The error in counting them stays about as small as the square root of the number you're counting up to [1].

## [S3] Why it was so hard
::visual V7 | The zeros from V5 multiply into a dense column of points racing upward; a counter climbs to "3,000,000,000,000"; all stay on the line.
It was on Hilbert's famous list of problems in 1900, and in 2000 it became a million-dollar Millennium Prize Problem [2][3]. Computers have checked every zero up to a height of three trillion, and every one is on the line [4]. In 2026, an AI model at Anthropic proved that at least 67 percent of all the zeros are on it [5]. But no one could prove they all are.

## [S4] The announcement
::visual V8 | A wall of code scrolling past too fast to read; a counter reaches 17,000,000 lines; check marks appear one by one from different checkers.
On November 20, 2026, Levent Alpöge, a mathematician at Anthropic, said he believed that, working with Claude, he had found a proof [7]. It came as about 17 million lines of Lean, a computer language for proofs that a machine can check step by step [3][8]. Independent groups have checked that code, and a much shorter version of about 76,000 lines passed the same checks days later [8][9]. Mathematicians are now working to understand it [7].

## [S5] Step one: a wrong zero would leave a trace in the primes
::visual V9 | Each zero becomes a wave: a wiggle whose size grows with x. Several waves fade in and add up, and their sum traces the jagged error curve from V3.
So how do you prove something about every zero at once? The first step is to turn the question around, from zeros back to primes.

Riemann's work gives an exact formula. The error in counting primes is a sum of waves, one wave for each zero [1][10]. A zero on the line makes a wave that grows like the square root of x [10].
::visual V10 | One zero slides off the dashed line to the right; its wave grows faster than the others, breaks out of the square-root band from V3 and keeps climbing.
Now imagine one zero sitting off the line, a little to the right. Its wave grows faster than all the others [10]. Sooner or later, it would push the count of primes measurably above where it should be, again and again [10][12].

So to prove the Riemann Hypothesis, it's enough to put an upper limit on a weighted count of primes: it must never get much bigger than about the square root of x above its expected value [10]. Both proofs aim for a limit like this [10][12].

## [S6] Step two: an old trick, divisibility against size
::visual V11 | The number 184,756 appears as a tall bar; its prime factors drop out of it as colored blocks: 2, 2, 11, 13, 17, 19. The blocks 11, 13, 17 and 19 glow.
How do you put an upper limit on primes? There's an old trick for that, from the 1800s, by the Russian mathematician Pafnuty Chebyshev [10].

Take one carefully chosen, very large whole number. If every prime in a certain range divides into it, it has to be at least as big as all those primes multiplied together. But if you can also show it isn't too big, then those primes can't be too plentiful [10].

Here's a small example. The number of ways to choose 10 things out of 20 is 184,756. Every prime between 10 and 20, that's 11, 13, 17 and 19, divides into it exactly. And numbers like this can't grow faster than a certain rate [10].
::visual V12 | A suitcase outline of fixed size; prime blocks pack into it; when too many blocks try to fit, the lid won't close.
Think of it like a suitcase. You know everything in a certain group has to fit inside, and you know how big the suitcase is. So you know there can't be too many things.

Chebyshev's trick works, but it's blunt. It only pins the count of primes down to within a constant factor, nowhere near a square root [10]. To do better, you need each prime to fit in the suitcase many times over, while the suitcase stays small.

## [S7] Step three: a version that was already solved
::visual V13 | A clock face with 7 positions, 0 to 6. A curve is drawn around it that touches zero at every position on the clock. Then the curve flattens at each point, showing a double, then triple, zero.
There's a world where this kind of problem was solved long ago. Mathematicians study number systems that wrap around, like the hours on a clock. For curves in those finite worlds, a version of the Riemann Hypothesis has been proved [1].

In 1969, the mathematician Stepanov found a surprisingly elementary way to count the points on such curves, and Enrico Bombieri later simplified it [12]. The idea is to build a special function that is zero at every point you want to count, and zero many times over at each one [12].

A function with a zero at a point is like a suitcase with that point packed inside. If it vanishes many times at every point, while its overall size stays small, then there can't be too many points [12]. On a clock with seven hours, for example, there is one simple formula that equals zero at every single hour [12].
::visual V14 | Split screen: left, the clock world, a curve touching every hour; right, the whole numbers, a number line with primes marked. An arrow labeled "the same idea?" connects them.
For decades, the dream was to run this argument with ordinary whole numbers instead of clocks, with each prime playing the role of a point. That's where it always got stuck.

## [S8] Step four: making one number vanish at every prime
::visual V15 | A grid fills in: rows for the inputs 0, 1, 2, 3..., columns for powers 1, t, t squared, t cubed... For the prime 3, the columns for t and t cubed flash the same color, showing they match on the clock of 3.
For whole numbers, "vanishing at a prime" means being divisible by that prime.

The OpenAI paper on this problem walks through a clean example [12]. Make a grid where each row is one whole number raised to the powers zero, one, two, three and so on. Combine the grid into a single number, called its determinant [12]. That number can't be zero, because it's the product of all the differences between the starting numbers [12].

Now pick a prime. On that prime's clock, one column of the grid matches another exactly, a fact that goes back to Fermat [12]. When two columns match like that, the determinant is divisible by the prime [12]. So one number vanishes at every prime up to a certain size, all at once [12].
::visual V16 | The suitcase from V12 again: each prime block now appears several times. When the whole number is simply raised to a power, the suitcase grows exactly as fast as the blocks, and nothing is gained.
The hard part is the "many times over." You could raise the number to a high power, so each prime divides it many times. But then the number itself grows at exactly the same rate, and you gain nothing [12]. Both proofs find a way around this [6][12].

## [S9] Step five: two ways to get multiplicity
::visual V17 | A chain of linked lattices of points, each rotating and mapping into the next. As the chain gets longer, one error bar shrinks and another grows; they cross at a point marked "about the square root of x."
Alpöge's proof builds a chain of maps between highly symmetric objects, using what are called theta functions [6][10]. He describes the chain as playing the role of Stepanov's "many times over" [6][12]. Each prime then divides the final number in a smooth way, with no rounding, and the number's size can be calculated very precisely [10].

How long should the chain be? Some errors shrink as it gets longer, and others grow. They balance when the chain has about the square root of x steps, and that square root is exactly the one half in the Riemann Hypothesis [6][10].
::visual V18 | A cube of numbers, an array with three directions, rotates slowly; digits in base q roll like an odometer along one edge; colored slices show its rank going up.
The OpenAI paper, posted in December, takes a very different route [12]. It claims the result for a whole family of related zeta functions, one for every number field [12]. It works with the digits of numbers written in the base of an extra prime, and with arrays of numbers that have several directions, called tensors [12]. A fact about repeating digits, a cousin of Fermat's, lets it build in the "many times over" without the number growing too fast [12].
::flash tiling
Two very different routes, from two different teams, both claiming the same summit. Mathematicians are still checking and learning to read both [7][12].

## [S10] Close
::visual V19 | Back to the number line from V1; the primes light up again, and above them the zeros from V5 rise in their single straight line.
Here's the picture to keep. If a zero ever left the line, the primes would show it. To rule that out, you squeeze the primes between two facts: what divides a carefully built number, and how big that number can be.

Riemann made his guess in six pages in 1859. The first machine-checked proof, more than a century and a half later, ran to millions of lines. Now people are working to turn it back into something a person can read.

Next week, something new. Until then, notice the next prime number you come across. There's a little more order in it than there used to be.

# Proving the Riemann Hypothesis

<!--
Episode 001 production script. Draft 3, Dec 14, 2026 (rewrite after Chris's notes on the
Morpheus preview: clearer, simpler, more fun to hear, better sync between words and pictures).

Chris records from reading-script.md, which has only the spoken words. This file adds the
animation cues and sources; the spoken words in both are the same.

"## [Sn]" starts a section. Pause about 2 seconds between sections when recording.
Each section starts its own animation, so the pauses keep the pictures in step with the voice.
[n] markers point to research/sources.md and are not read aloud.
"::visual" lines are animation directions (full specs in visuals.md). Not read aloud.
"::flash" lines are short detail flashes. Not read aloud.
Status lines are as of Dec 14, 2026: re-check them before recording.
-->

## [S1] Cold open
::visual V1 | Number line drawing itself left to right; primes light up as dots (2, 3, 5, 7, 11, 13...), gaps between them uneven.
Two. Three. Five. Seven. Eleven. Thirteen.

These are the prime numbers. The numbers you can't get by multiplying two smaller whole numbers together.

They're the atoms of arithmetic. Every whole number is built out of them. And yet they don't seem to follow any pattern at all. The gaps between them jump around like static.

In 1859, a mathematician named Bernhard Riemann made a guess about the hidden order behind that static [2]. For 167 years, nobody could prove it. It became the most famous unsolved problem in mathematics.

Then, in November 2026, a mathematician announced a proof, found working with an AI [3][7].

Today: what the question really is, and how the proof works, in five steps.

## [S2] Counting primes
::visual V2 | Prime staircase: a step graph counting primes up to x, rising by one at each prime; a smooth curve (the estimate) slides in on top. Zoom out from x = 100 to x = 1,000,000; the staircase hugs the curve.
Start with a simple question. Pick a number, say a million. How many primes are there below it?

There's no shortcut to the exact answer. But there's a very good estimate.

Picture a staircase that steps up by one every time you pass a prime. Now lay a smooth curve on top of it. Zoom out, and the staircase hugs the curve almost perfectly. That was proved in 1896 [1][2].

## [S3] The wobble
::visual V3 | Error plot: the gap between the staircase and the smooth curve, drawn as a jagged line wandering above and below zero; a shaded band, about the square root of x wide, opens around it.
Almost perfectly. Up to a million, there are 78,498 primes, and the smooth curve is off by about 130.

So the staircase wobbles around the curve. A little above, a little below. And the Riemann Hypothesis is really a question about that wobble. How big can it get?

Riemann's guess amounts to this: hardly at all. Roughly no bigger than the square root of the number you're counting up to [1]. If that's true, the primes are as orderly as they could possibly be.

## [S4] The zeta function
::visual V4 | The sum written in sigma notation, then expanded term by term in typeset fractions (shrinking to fit as terms arrive); then Euler's product over the primes appears below it, one factor per prime.
To get at the wobble, Riemann used a tool we now call the zeta function [1].

It starts as a simple sum that goes on forever. One, plus one over two to the s, plus one over three to the s, plus one over four to the s, and so on.

Here's the magic trick, found by Leonhard Euler more than a century earlier. That same sum can be rewritten as a product, with one piece for every prime [1]. So this one function quietly knows where every prime is.

## [S5] The zeros
::visual V5 | The complex plane: a vertical strip between 0 and 1 shades in; a dashed line at one half runs up the middle. Zeros appear as glowing points, all landing on the dashed line, climbing upward (heights about 14.1, 21.0, 25.0, 30.4...).
Then Riemann did something bold. He let s be a point on a flat plane, instead of just a point on a line. Mathematicians call these complex numbers.

And he looked at the places where the zeta function equals zero. Those zeros turn out to control the wobble in the primes [1].

Every zero that matters sits inside a narrow strip. Riemann's guess was that they all sit on one straight line, right down the middle of it [1]. That's the Riemann Hypothesis.

## [S6] Watching the zeros
::visual V6 | Zeta along the critical line: the value of zeta drawn as a moving point tracing a looping spiral in the plane; every time the curve passes through the origin, a zero lights up on the line in V5 beside it.
Here's what that looks like. Walk up that middle line, and follow the value of the zeta function as you go.

It loops around and around. And every time it passes right through the center, that's a zero.

## [S7] Why it was so hard
::visual V7 | The zeros from V5 multiply into a dense column of points racing upward; a counter climbs to "3,000,000,000,000"; all stay on the line.
In 1900 it went on David Hilbert's famous list of problems. In 2000 it got a million-dollar prize [2][3].

Computers have checked every zero up to a height of three trillion. Every single one is on the line [4]. Earlier this year, an AI model at Anthropic proved that more than two thirds of all the zeros are on it [5].

But checking isn't proving. There are infinitely many zeros, and just one stray would break the pattern.

## [S8] The announcement
::visual V8 | A wall of code scrolling past too fast to read; a counter reaches 17,000,000 lines; check marks appear one by one from different checkers.
Then, on November 20, 2026, Levent Alpöge, a mathematician at Anthropic, said that working with Claude, he believed he had a proof [7].

It was written in Lean, a language where a computer checks every single step. About seventeen million lines of it [3][8]. Independent groups ran the checks, and a version shrunk down to about seventy-six thousand lines passed too [8][9].

What nobody has yet is a short version a person can read [7]. So here's the idea, in five steps.

## [S9] Step one: a stray zero leaves fingerprints
::visual V9 | Each zero becomes a wave: a wiggle whose size grows with x. Several waves fade in and add up, and their sum traces the jagged error curve from V3.
Step one. A stray zero would leave fingerprints.

Here's a beautiful fact from Riemann's work. The wobble in the primes is made of waves, one wave for every zero [1][10]. Add up the waves, and you get the wobble exactly.

A zero on the line makes a wave that grows, but slowly, like a square root [10].

## [S10] What if one zero is off the line?
::visual V10 | One zero slides off the dashed line to the right; its wave grows faster than the others, breaks out of the square-root band from V3 and keeps climbing.
Now imagine one zero sitting just off the line, a little to the right. Its wave grows faster than all the others [10]. Sooner or later, it takes over, and the primes pile up above the curve again and again [10][12].

So you can flip the whole problem around. Forget hunting through infinitely many zeros. Just show that the primes never pile up too much. Put a ceiling on the primes, and every zero is forced onto the line. Both proofs do exactly this [10][12].

## [S11] Step two: the suitcase trick
::visual V11 | The number 184,756 appears as a tall bar; its prime factors drop out of it as colored blocks: 2, 2, 11, 13, 17, 19. The blocks 11, 13, 17 and 19 glow.
Step two. The suitcase trick.

How do you put a ceiling on primes? With a trick from the 1800s, by the Russian mathematician Pafnuty Chebyshev [10].

Take the number 184,756. That's how many ways there are to pick 10 things out of 20. Break it into primes, and out drop 11, 13, 17 and 19. Every prime between 10 and 20. That's not luck. It happens every time you build a number this way [10].

## [S12] Not too many primes
::visual V12 | A suitcase outline of fixed size; prime blocks pack into it; when too many blocks try to fit, the lid won't close.
So think of that number as a suitcase. Every prime in the range has to fit inside. But we also know how big the suitcase can get. So there can't be too many primes [10].

The trick works, but it's blunt. It pins the primes down roughly, nowhere near the precision Riemann needs [10]. To do better, you'd want each prime packed in many times over, while the suitcase stays small.

## [S13] Step three: a world where it already works
::visual V13 | A clock face with 7 positions, 0 to 6. A curve is drawn around it that touches zero at every position on the clock. Then the curve flattens at each point, showing a double, then triple, zero.
Step three. A world where it already works.

Picture a clock with seven hours. You add and multiply as usual, but you always wrap around at seven. In number worlds like this one, a version of the Riemann Hypothesis was proved decades ago [1].

In 1969, a mathematician named Stepanov found a surprisingly simple proof, later streamlined by Enrico Bombieri [12]. His secret was the suitcase trick, done right.

On the seven-hour clock, t to the seventh, minus t, comes out to zero at every single hour [12]. Stepanov built formulas like that, ones that hit zero at every point he wanted to count. And not just once, but many times over at each point [12]. Lots of zeros, small formula. So there can't be too many points.

## [S14] The dream
::visual V14 | Split screen: left, the clock world, a curve touching every hour; right, the whole numbers, a number line with primes marked. An arrow labeled "the same idea?" connects them.
For decades, the dream was to do the same thing with ordinary whole numbers, with each prime playing the part of an hour on the clock.

That's exactly where everyone got stuck.

## [S15] Step four: one number every prime divides
::visual V15 | A grid fills in: rows for the inputs 0, 1, 2, 3..., columns for powers 1, t, t squared, t cubed... For the prime 3, the columns for t and t cubed flash the same color, showing they match on the clock of 3.
Step four. One number that every prime divides.

With whole numbers, a prime counts as a zero when it divides your number evenly. So you want one carefully built number that lots of primes divide.

The OpenAI paper on this problem shows a neat way to build one [12]. Make a grid. Each row is a number raised to the powers zero, one, two, three, and so on. Squash the whole grid down into a single number, called its determinant. As long as the rows start from different numbers, it's never zero [12].

Now pick a prime, say three. On a three-hour clock, t cubed and t always land on the same hour. So two columns of the grid match, and that forces three to divide the determinant [12]. The same thing happens for every small prime, all at once [12].

## [S16] The catch
::visual V16 | The suitcase from V12 again: each prime block now appears several times. When the whole number is simply raised to a power, the suitcase grows exactly as fast as the blocks, and nothing is gained.
But here's the catch. The one that stopped everybody.

We need each prime packed in many times over. The obvious move is to raise the number to a high power. But then the suitcase grows just as fast as what's inside it. You gain nothing [12].

## [S17] Step five: Alpöge's chain
::visual V17 | A chain of linked lattices of points, each rotating and mapping into the next. As the chain gets longer, one error bar shrinks and another grows; they cross at a point marked "about the square root of x."
Step five. Packing each prime in many times. This is where the two proofs split.

Alpöge's proof uses a chain of maps between very symmetric objects, built from what are called theta functions [6][10]. In his own description, that chain does the job of Stepanov's many times over [6][12]. Each prime divides the final number cleanly, and its size can be worked out very precisely [10].

How long should the chain be? Make it longer, and one kind of error shrinks while another grows. They balance when the chain is about the square root of x long. And that square root is the one half in the Riemann Hypothesis [6][10].

## [S18] The OpenAI route
::visual V18 | A cube of numbers, an array with three directions, rotates slowly; digits in base q roll like an odometer along one edge; colored slices show its rank going up.
The OpenAI paper, posted in December, takes a completely different road [12].

It writes numbers out in the digits of an extra prime, and works with tensors, grids of numbers that go in three or more directions [12]. A fact about repeating digits, a cousin of the clock trick, lets each prime pile up many times while the number stays small [12]. And it claims even more: the result for a whole family of zeta functions, one for every number field [12].
::flash tiling
Two teams. Two routes. The same summit. Mathematicians are still checking both [7][12].

## [S19] Close
::visual V19 | Back to the number line from V1; the primes light up again, and above them the zeros from V5 rise in their single straight line.
So here's the whole proof in one breath. If a zero ever left the line, the primes would pile up. To show they never do, you squeeze them between two facts: which primes divide a carefully built number, and how big that number can be.

Riemann wrote his guess in six pages in 1859 [2]. The first proof a machine could check ran to millions of lines. Now people are working to turn it into something a person can read [7].

Next week, something new. Until then, notice the next prime you see. There's a little more order in it than there used to be.

# Proving the Riemann Hypothesis

Reading script. Only the words to say. Leave about two seconds of silence at each
"pause" line, so the animations can line up with your voice.

About 1544 words, roughly 11 minutes at an easy pace.

## 1. Cold open

Two. Three. Five. Seven. Eleven. Thirteen.

These are the prime numbers. The numbers you can't get by multiplying two smaller whole numbers together.

They're the atoms of arithmetic. Every whole number is built out of them. And yet they don't seem to follow any pattern at all. The gaps between them jump around like static.

In 1859, a mathematician named Bernhard Riemann made a guess about the hidden order behind that static. For 167 years, nobody could prove it. It became the most famous unsolved problem in mathematics.

Then, in November 2026, a mathematician announced a proof, found working with an AI.

Today: what the question really is, and how the proof works, in five steps.

— pause —

## 2. Counting primes

Start with a simple question. Pick a number, say a million. How many primes are there below it?

There's no shortcut to the exact answer. But there's a very good estimate.

Picture a staircase that steps up by one every time you pass a prime. Now lay a smooth curve on top of it. Zoom out, and the staircase hugs the curve almost perfectly. That was proved in 1896.

— pause —

## 3. The wobble

Almost perfectly. Up to a million, there are 78,498 primes, and the smooth curve is off by about 130.

So the staircase wobbles around the curve. A little above, a little below. And the Riemann Hypothesis is really a question about that wobble. How big can it get?

Riemann's guess amounts to this: hardly at all. Roughly no bigger than the square root of the number you're counting up to. If that's true, the primes are as orderly as they could possibly be.

— pause —

## 4. The zeta function

To get at the wobble, Riemann used a tool we now call the zeta function.

It starts as a simple sum that goes on forever. One, plus one over two to the s, plus one over three to the s, plus one over four to the s, and so on.

Here's the magic trick, found by Leonhard Euler more than a century earlier. That same sum can be rewritten as a product, with one piece for every prime. So this one function quietly knows where every prime is.

— pause —

## 5. The zeros

Then Riemann did something bold. He let s be a point on a flat plane, instead of just a point on a line. Mathematicians call these complex numbers.

And he looked at the places where the zeta function equals zero. Those zeros turn out to control the wobble in the primes.

Every zero that matters sits inside a narrow strip. Riemann's guess was that they all sit on one straight line, right down the middle of it. That's the Riemann Hypothesis.

— pause —

## 6. Watching the zeros

Here's what that looks like. Walk up that middle line, and follow the value of the zeta function as you go.

It loops around and around. And every time it passes right through the center, that's a zero.

— pause —

## 7. Why it was so hard

In 1900 it went on David Hilbert's famous list of problems. In 2000 it got a million-dollar prize.

Computers have checked every zero up to a height of three trillion. Every single one is on the line. Earlier this year, an AI model at Anthropic proved that more than two thirds of all the zeros are on it.

But checking isn't proving. There are infinitely many zeros, and just one stray would break the pattern.

— pause —

## 8. The announcement

Then, on November 20, 2026, Levent Alpöge, a mathematician at Anthropic, said that working with Claude, he believed he had a proof.

It was written in Lean, a language where a computer checks every single step. About seventeen million lines of it. Independent groups ran the checks, and a version shrunk down to about seventy-six thousand lines passed too.

What nobody has yet is a short version a person can read. So here's the idea, in five steps.

— pause —

## 9. Step one: a stray zero leaves fingerprints

Step one. A stray zero would leave fingerprints.

Here's a beautiful fact from Riemann's work. The wobble in the primes is made of waves, one wave for every zero. Add up the waves, and you get the wobble exactly.

A zero on the line makes a wave that grows, but slowly, like a square root.

— pause —

## 10. What if one zero is off the line?

Now imagine one zero sitting just off the line, a little to the right. Its wave grows faster than all the others. Sooner or later, it takes over, and the primes pile up above the curve again and again.

So you can flip the whole problem around. Forget hunting through infinitely many zeros. Just show that the primes never pile up too much. Put a ceiling on the primes, and every zero is forced onto the line. Both proofs do exactly this.

— pause —

## 11. Step two: the suitcase trick

Step two. The suitcase trick.

How do you put a ceiling on primes? With a trick from the 1800s, by the Russian mathematician Pafnuty Chebyshev.

Take the number 184,756. That's how many ways there are to pick 10 things out of 20. Break it into primes, and out drop 11, 13, 17 and 19. Every prime between 10 and 20. That's not luck. It happens every time you build a number this way.

— pause —

## 12. Not too many primes

So think of that number as a suitcase. Every prime in the range has to fit inside. But we also know how big the suitcase can get. So there can't be too many primes.

The trick works, but it's blunt. It pins the primes down roughly, nowhere near the precision Riemann needs. To do better, you'd want each prime packed in many times over, while the suitcase stays small.

— pause —

## 13. Step three: a world where it already works

Step three. A world where it already works.

Picture a clock with seven hours. You add and multiply as usual, but you always wrap around at seven. In number worlds like this one, a version of the Riemann Hypothesis was proved decades ago.

In 1969, a mathematician named Stepanov found a surprisingly simple proof, later streamlined by Enrico Bombieri. His secret was the suitcase trick, done right.

On the seven-hour clock, t to the seventh, minus t, comes out to zero at every single hour. Stepanov built formulas like that, ones that hit zero at every point he wanted to count. And not just once, but many times over at each point. Lots of zeros, small formula. So there can't be too many points.

— pause —

## 14. The dream

For decades, the dream was to do the same thing with ordinary whole numbers, with each prime playing the part of an hour on the clock.

That's exactly where everyone got stuck.

— pause —

## 15. Step four: one number every prime divides

Step four. One number that every prime divides.

With whole numbers, a prime counts as a zero when it divides your number evenly. So you want one carefully built number that lots of primes divide.

The OpenAI paper on this problem shows a neat way to build one. Make a grid. Each row is a number raised to the powers zero, one, two, three, and so on. Squash the whole grid down into a single number, called its determinant. As long as the rows start from different numbers, it's never zero.

Now pick a prime, say three. On a three-hour clock, t cubed and t always land on the same hour. So two columns of the grid match, and that forces three to divide the determinant. The same thing happens for every small prime, all at once.

— pause —

## 16. The catch

But here's the catch. The one that stopped everybody.

We need each prime packed in many times over. The obvious move is to raise the number to a high power. But then the suitcase grows just as fast as what's inside it. You gain nothing.

— pause —

## 17. Step five: Alpöge's chain

Step five. Packing each prime in many times. This is where the two proofs split.

Alpöge's proof uses a chain of maps between very symmetric objects, built from what are called theta functions. In his own description, that chain does the job of Stepanov's many times over. Each prime divides the final number cleanly, and its size can be worked out very precisely.

How long should the chain be? Make it longer, and one kind of error shrinks while another grows. They balance when the chain is about the square root of x long. And that square root is the one half in the Riemann Hypothesis.

— pause —

## 18. The OpenAI route

The OpenAI paper, posted in December, takes a completely different road.

It writes numbers out in the digits of an extra prime, and works with tensors, grids of numbers that go in three or more directions. A fact about repeating digits, a cousin of the clock trick, lets each prime pile up many times while the number stays small. And it claims even more: the result for a whole family of zeta functions, one for every number field. Two teams. Two routes. The same summit. Mathematicians are still checking both.

— pause —

## 19. Close

So here's the whole proof in one breath. If a zero ever left the line, the primes would pile up. To show they never do, you squeeze them between two facts: which primes divide a carefully built number, and how big that number can be.

Riemann wrote his guess in six pages in 1859. The first proof a machine could check ran to millions of lines. Now people are working to turn it into something a person can read.

Next week, something new. Until then, notice the next prime you see. There's a little more order in it than there used to be.

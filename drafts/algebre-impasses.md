# Failed attempts on the main sheet: why they fail, how to recover

Working document for the parent. Each exercise gets two or three attempts a student will naturally try,
using the techniques of the first sheet. For each: what goes wrong, the lesson, and how the failure itself
points toward a working solution. Full write-ups for 7, 8, 9: `algebre-ex7-solutions.md`, `algebre-ex8-solutions.md`,
`algebre-ex9-solutions.md`.

The recurring lessons, gathered at the end, are probably the most useful part for the progression.

---

## Exercise 1 — $\frac{a^3+b^3}{a^2+b^2} \ge \frac{a+b}{2}$

**Attempt A: AM-GM on the top and the bottom separately.**
$a^3 + b^3 \ge 2(ab)^{3/2}$ and $a^2 + b^2 \ge 2ab$, so... nothing. To bound a fraction from *below*, the
numerator needs a lower bound and the denominator an *upper* bound. Here the denominator bound goes the wrong way.

- *Lesson:* before combining two inequalities, check the direction each one must have. Dividing two
  inequalities that point the same way proves nothing.

**Attempt B: correct directions, but the bounds are too weak.**
By QM, $a^3 + b^3 \ge \frac{(a+b)^3}{4}$, and certainly $a^2 + b^2 \le (a+b)^2$. Both are true, both point the
right way, and we get $\frac{a^3+b^3}{a^2+b^2} \ge \frac{a+b}{4}$. That is half of what we need.

- *Why:* $a^2 + b^2 \le (a+b)^2$ is an equality only when $ab = 0$, while the target is an equality at $a = b$.
  At $a = b$ we already lose a factor 2.
- *Lesson:* **every intermediate inequality must be an equality at the equality case of the target.** Test each
  step at $a = b = 1$ before writing it.
- *Recover:* look for an intermediate quantity that equals $a$ when $a = b$: $\frac{a^2+b^2}{a+b}$ is one.
  This gives the chain $\frac{a^3+b^3}{a^2+b^2} \ge \frac{a^2+b^2}{a+b} \ge \frac{a+b}{2}$ (solution 3).

**Attempt C: term by term.**
Is $\frac{a^3}{a^2+b^2} \ge \frac a2$? This means $2a^2 \ge a^2 + b^2$, i.e. $a \ge b$. True for one term, false
for the other.

- *Lesson:* a sum inequality can be true while the termwise version is false: the terms compensate.
- *Recover:* compute exactly how much each term wins or loses:
  $\frac{a^3}{a^2+b^2} - \frac a2 = \frac{a(a^2-b^2)}{2(a^2+b^2)}$, and the same with $a, b$ swapped.
  Sum: $\frac{(a-b)(a^2-b^2)}{2(a^2+b^2)} \ge 0$, since $a - b$ and $a^2 - b^2$ have the same sign. The
  failed attempt *is* solution 2.

**A fifth working solution found on the way.** Factor first:
$a^3 + b^3 = (a+b)(a^2 - ab + b^2)$, cancel $a + b > 0$, and it remains $2(a^2-ab+b^2) \ge a^2+b^2$, that is
$(a-b)^2 \ge 0$. This may be the shortest of all.

---

## Exercise 2 — $a+2b$, $b+2c$, $c+2a$ consecutive?

**Attempt A: modulo 3.**
$a + 2b \equiv a - b$, $b + 2c \equiv b - c$, $c + 2a \equiv c - a \pmod 3$. Three consecutive integers have
residues $0, 1, 2$. The three differences sum to $0$, and $0 + 1 + 2 \equiv 0$: no contradiction.

- *Lesson:* when residues give no contradiction, the obstruction is about *size*, not divisibility.
- *Recover:* the computation already contains the key: $(a - b) + (b - c) + (c - a) = 0$, like the gaps
  $-1 + 0 + 1 = 0$ around the middle number. Look at the gaps to the middle: that is solution 1.

**Attempt B: modulo 2.** The three numbers have the parities of $a$, $b$, $c$, which can be anything. Same lesson.

**Attempt C: solve the linear system.** For each of the 6 orders, solve $a + 2b = u$, $b + 2c = v$, $c + 2a = w$.
This *works*: in all six cases two of $a, b, c$ come out equal (for example $n - 1, n, n + 1$ gives
$a = c = \frac{n+1}{3}$). But it takes six computations.

- *Lesson:* a case analysis that always ends the same way is a sign that a single invariant explains it.
  Here the invariant is the sum.

---

## Exercise 3 — $x^2+y^2+z^2 = 12 \Rightarrow x+y+z+\frac{32}{xyz} \ge 10$

**Attempt A: bound each term separately.** « $x + y + z \ge 6$ and $\frac{32}{xyz} \ge 4$, so $\ge 10$. »
The second is true ($xyz \le 8$), the first is false: with $x^2 + y^2 + z^2 = 12$, QM gives $x + y + z \le 6$.

- *Lesson:* a constraint on $\sum x^2$ bounds $\sum x$ from *above*. Know which way each classic bound goes.
- *What it teaches:* the two terms pull in opposite directions. When $x + y + z$ is small (one variable near
  $\sqrt{12}$, the others near $0$), $xyz$ is tiny and $\frac{32}{xyz}$ is huge. Any proof must *couple* the
  two terms in one inequality.

**Attempt B: AM-GM with 4 terms, without thinking.**
$x + y + z + \frac{32}{xyz} \ge 4\sqrt[4]{32} \approx 9.51$. Correct, but not $10$.

- *Why:* at the equality case $x = y = z = 2$, the four terms are $2, 2, 2, 4$: they are not equal, so this
  AM-GM is not tight there.
- *Lesson:* AM-GM is tight only when all the terms are equal. Check that at the equality case.
- *Recover:* we need a fourth term worth $2$ at $x = y = z = 2$ with $xyz$ in the denominator: that is
  $\frac{16}{xyz}$. Split $\frac{32}{xyz} = \frac{16}{xyz} + \frac{16}{xyz}$. The leftover half is bounded with
  $xyz \le 8$, which goes the right way. That is solution 1.

**Attempt C: split into more pieces.** « Four copies of $\frac{8}{xyz}$ plus $x, y, z$ »: the product of the 7
terms is $\frac{8^4}{(xyz)^3}$, not a constant, so AM-GM gives nothing usable.

- *Lesson:* for AM-GM to give a number, the product must be constant. With $x, y, z$ in the sum, exactly *one*
  term of the form $\frac{c}{xyz}$ can join them. The constant $c$ is then fixed by the equality case.

---

## Exercise 4 — $a+b+c+d = 0$, $\sum \frac1a = 0$

**Attempt A: aim for $a + b = 0$.** Impossible to prove: the pair could be $a + c$ or $a + d$.

- *Lesson:* « one of three things is zero » is the same as « their product is zero ». Since $a + b = 0$ is
  equivalent to $c + d = 0$, the three possible pairs are $a+b$, $a+c$, $a+d$. **Target: $(a+b)(a+c)(a+d) = 0$.**
- *Recover:* with this target in mind, eliminating $d$ and factoring becomes natural (solution 1). Or expand the
  target directly (solution 4).

**Attempt B: common denominator.** $\sum \frac1a = 0$ becomes $abc + abd + acd + bcd = 0$. Many students stop here.

- *What is missing:* a link between this expression and the pairwise sums.
- *Recover:* expand $(a+b)(a+c)(a+d) = a^3 + a^2(b+c+d) + a(bc+bd+cd) + bcd$. With $b + c + d = -a$, the first
  two terms cancel, and what remains is exactly $abc + abd + acd + bcd = 0$. Done.

**Attempt C: signs.** Since the sum is zero there are positive and negative numbers; perhaps a sign argument?
Many sign patterns are possible and none gives a contradiction.

- *Lesson:* the hypotheses and the conclusion are equalities. Inequalities and signs are the wrong tool. Use
  algebra: substitute, factor.

---

## Exercise 5 — $abc = 1$, $2XY \ge 3(S + Q)$

Notation: $X = \sum a^2$, $Y = \sum \frac1{a^2}$, $S = \sum a$, $Q = \sum ab$.

**Attempt A: Cauchy-Schwarz straight away.** $XY \ge (1 + 1 + 1)^2 = 9$, so the left side is $\ge 18$. And the
right side is $\ge 18$ too, since $S, Q \ge 3$.

- *Lesson:* two lower bounds cannot be compared. To prove $L \ge R$ we need $L \ge (\text{something}) \ge R$:
  a lower bound for $L$ and an *upper* bound for $R$. A lower bound for $R$ is useless.
- *What it teaches:* both sides are $18$ at $a = b = c = 1$, and both grow when the numbers spread apart. We
  must compare *how fast* they grow.

**Attempt B: compare degrees.** Take $a = t$ large, $b = c = \frac{1}{\sqrt t}$. Then $X \approx t^2$,
$Y \approx 2t$, and the left side is $\approx 4t^3$, while $S \approx t$ and $Q \approx 2\sqrt t$. The left side
grows much faster: there is room to spare.

- *Lesson:* with $abc = 1$, quantities of higher degree dominate. That suggests comparing piece by piece:
  $X$ (degree 2) against $S$ (degree 1), $Y$ against $Q = \sum \frac1a$.
- *Recover:* prove $X \ge S$ (QM, then $S \ge 3$), likewise $Y \ge Q$, then share out $2XY = XY + XY$
  (solution 1).

**Attempt C: expand everything.** $XY = 3 + \sum_{\text{6 terms}} \frac{a^2}{b^2}$, then try to match each term
with $a$ or $ab$ using $abc = 1$. It can be done, but it is long and easy to get lost.

- *Lesson:* naming the blocks ($X, Y, S, Q$) keeps the structure visible. Expanding destroys it.

---

## Exercise 6 — $a^2 + b + c = \frac1a$ and cyclic: $a, b, c$ not all distinct

**Attempt A: add the three equations.** $\sum a^2 + 2\sum a = \sum \frac1a$. Nothing follows.

- *Why:* adding treats the three equations symmetrically and forgets the assumption that $a, b, c$ are
  distinct. That assumption can only be used by **dividing by $a - b$**, which requires a difference.
- *Recover:* subtract two equations, then divide by $a - b \ne 0$.

**Attempt B: substitute to eliminate a variable.** From the first equation, $c = \frac1a - a^2 - b$; substitute
into the other two. You get equations of high degree in $a$ and $b$. You drown.

- *Lesson:* a cyclic system should be treated with operations that keep the cyclic shape: differences and sums.

**Attempt C: a function.** With $s = a + b + c$, each equation reads $g(t) = -s$, where $g(t) = t^2 - t - \frac1t$,
for $t = a, b, c$. For $t > 0$, $g'(t) = 2t - 1 + \frac1{t^2} > 0$ (AM-GM: $t + t + \frac1{t^2} \ge 3$), so at most one of
the numbers is positive. That is not enough: $g$ is not monotonic for $t < 0$.

- *What it teaches:* the three numbers are three solutions of **one** equation. Multiply by $t$:
  $t^3 - t^2 + st - 1 = 0$. That is a polynomial of degree 3 with three distinct roots $a, b, c$, which leads to
  solution 2 (Vieta, $s = 1$), or, without Vieta, to solution 3 (subtract twice).

---

## Exercise 7 — smallest possible $a_{672}$

**Attempt A: « the largest is at least the average ».** $a_{672} \ge \frac{2018}{672}$. True, but never reached:
if all numbers equal $\frac{2018}{672}$, then $n = 1$ already fails.

- *Lesson:* when the obvious bound is not attained, ask **which hypothesis blocks the equality case**. Here it is
  integrality: that is where the extra must come from.
- *Recover:* subtract $3$ from every number. The new numbers sum to $2$, and the question becomes: how small can
  the largest one be when some $n$-subsets must have an integer sum?

**Attempt B: try a random $n$.** $n = 1$ gives $\max b_i \ge \frac{2}{671}$, barely better than the average.
$n = 671$ gives the same. Discouraging.

- *Lesson:* the proof has a parameter. Compute what each $n$ gives: $\min\left(\frac1n, \frac{2}{672-n}\right)$.
  The best $n$ balances the two, $672 - n = 2n$, so $n = 224$.

**Attempt C: construct by spreading the excess.** All 672 numbers equal to $3 + \frac{2}{672}$: $n = 1$ fails.
Two numbers equal to $4$ and the rest $3$: works, but the max is $4$, far too big.

- *Lesson:* the excess $2$ must be cut into packets whose sum is an integer, and enough $3$s must remain to fill
  every $n$. Small cases (3 numbers: $0, 1, 1$; 6 numbers: $0, 0, \frac12, \frac12, \frac12, \frac12$) show the pattern.

**Attempt D: a rigour trap.** « $T$ is an integer between $0$ and $1$ ». No: the shifted numbers can be negative,
so $T$ can be negative too. Only « $T < 1$, so $T \le 0$ » is true, and it is all we need.

---

## Exercise 8 — sequences

**Attempt A: the triple $(1, 2, 3)$ gives $a_3 = 3$.** No: we cannot choose which of the three equalities holds.

- *Recover:* argue by contradiction. If $a_3 \ne 3$, the pair $\{1, 2\}$ is bad, and that bad pair gives, for
  *every* $k$, a usable « either-or ». A bad pair is information.

**Attempt B: induction using only indices up to $n$.** Impossible: the sequence that is zero up to $M - 1$ and
nonzero at $M$ (in $d_n = a_n - n$) breaks no triple whose indices stay $\le M$.

- *Lesson:* this problem can only be solved by looking *beyond* $n$. The finite version is false.

**Attempt C: the half sequence $a_{2n}/2$ satisfies the hypothesis, so it is $n$.** Circular: it needs
$a_4 = 4$ to start, and it says nothing about odd indices.

- *Recover:* prove $a_3$ and $a_4$ by hand, then induct on a statement about *all* admissible sequences at once.
  That is the unusual idea of this exercise.

---

## Exercise 9 — $\sum \frac{x^3}{y^3+8} \ge \frac19 + \frac2{27}q$

**Attempt A: AM-GM with the whole denominator as companion.**
$\frac{x^3}{y^3+8} + \frac{y^3+8}{81} + \frac19 \ge \frac x3$ is tight at $x = y = 1$, but after summing it
needs $(1-x)(1-y)(1-z) \ge 0$, false (at $(0, 0, 3)$ it is $-2$).

- *Why:* the companion $\frac{y^3+8}{81}$ has degree 3, while the right-hand side has degree 2. Far from the
  centre, the cubes cost more than we can pay.
- *Lesson:* **tight at the equality case is necessary, not sufficient. Also compare degrees.**
- *Recover:* split $y^3 + 8 = (y+2)(y^2-2y+4)$ and use the two factors as companions: degree at most 2 (solution 1).

**Attempt B: tangent line, term by term.**
« $\frac{x^3}{y^3+8} \ge \frac19 + \frac{x-1}{3} - \frac{y-1}{27}$ » (the tangent plane at $(1, 1)$). False: at
$x = 1$, $y = 2$ the left side is $\frac1{16} \approx 0.0625$ and the right side is about $0.074$.

- *Why:* $\frac1{y^3+8}$ is not convex (it changes curvature near $y \approx 1.6$), so its tangent is not below it.
- *Lesson:* the tangent-line trick needs a convexity reason, not just tangency. In $x$ alone it is fine
  ($x^3/A$ is convex in $x$); in $y$ we need a quadratic correction, which is exactly what solution 1 gives.

**Attempt C: a quadratic separated bound.** « $\frac{x^3}{y^3+8} \ge \frac{9x^2 - y^2 - 2}{54}$ » is tangent at
$(1, 1)$ and would sum nicely, but it is false somewhere (worst margin about $-0.02$). Same lesson: test
candidate bounds numerically before trying to prove them.

**Attempt D: « mauvais élèves » with a bad numerator.** Writing $\frac{x^3}{y^3+8} = \frac{(x^{3/2})^2}{y^3+8}$
gives a true bound, but with fractional powers that lead nowhere.

- *Lesson:* choose the numerator so that the new denominator is easy to control. Multiplying top and bottom by
  $x^3$ gives $\frac{(x^3)^2}{x^3y^3 + 8x^3}$, whose denominators sum to $\sum x^3y^3 + 8\sum x^3$: with
  $a = x^3$ this is $ab + bc + ca + 8C$, controlled by the tourniquet. That is solution 2.

**Attempt E: assume $x \ge y \ge z$** and use rearrangement or Chebyshev. Not allowed: the sum is *cyclic*, not
symmetric, so we cannot reorder the variables freely.

**Attempt F: aim at the exact right-hand side.** Trying to reach $\frac19 + \frac2{27}q$ exactly forces us into
solution 1. Looking at what each side can be is more productive: the right side is at most $\frac13$
($q \le 3$), and the left side is $\frac13$ at $(1, 1, 1)$. Proving left $\ge \frac13$ is enough.

- *Lesson:* **before proving $L \ge R$, look for a constant between them.**

---

## Recurring lessons

1. **Find the equality case first**, and test every intermediate step there (1B, 3B, 9).
2. **Check the direction** of each bound before combining (1A, 3A, 5A). For $L \ge R$: lower-bound $L$, upper-bound $R$.
3. **AM-GM is tight only when all the terms are equal, and useful only when their product is constant** (3B, 3C).
4. **When terms pull in opposite directions, couple them** in one inequality (3A).
5. **A termwise failure can be recovered by computing the exact loss and gain** (1C).
6. **Degrees and growth tell you what to compare with what** (5B, 9).
7. **« One of them is zero » becomes « their product is zero »** (4A).
8. **Distinctness is used by dividing by a difference**, so subtract, do not add (6A).
9. **Cyclic or symmetric systems: keep the shape** with sums and differences, do not substitute (6B).
10. **The unknowns are roots of one equation** (6C, 4 solution 3).
11. **When the residues give no contradiction, look at sizes** (2A).
12. **A case analysis that always ends the same way hides an invariant** (2C).
13. **Tight is necessary, not sufficient: compare degrees too** (9A).
14. **Tangency is not enough for the tangent-line trick: it needs convexity** (9B). Test numerically first (9C).
15. **In « mauvais élèves », choose the numerator so the bottom is controllable** (9D).
16. **Look for a constant between the two sides** (9F).
17. **When the obvious bound is not attained, find which hypothesis blocks equality** (7A).
18. **A proof with a parameter: compute what each value gives, then optimise** (7B).
19. **A bad pair, a failed equality, is information: use it** (8A).

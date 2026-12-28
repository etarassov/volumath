# Analysis of the main sheet (POFM, « Exercices Juniors », algèbre)

Working document for the parent. The final sheets for the student will be in French.
Full written solutions for all nine exercises are in `drafts/pofm-solutions-canoniques.md`;
this file lists every approach found, says which one to teach, and extracts the toolbox.

## 0. Overview

| Ex | Kind | Solutions found | Solution to teach | Main techniques | Difficulty |
|---|---|---|---|---|---|
| 1 | inequality, 2 variables | 4 | clear the denominator, factor $(a-b)^2(a+b)$ | I1, I2 | easy |
| 2 | integers | 2 (+1 that fails) | the sum gives the middle number | A4 | easy |
| 3 | inequality with a constraint | 3 | split $\frac{32}{xyz}$ in two halves, AM-GM with 4 terms, plus $xyz \le 8$ | I3, I4, I5, I7 | medium+ |
| 4 | algebraic identities | 4 | eliminate $d$, factor $(a+b)(b+c)(c+a)$ | A1, A3 | medium |
| 5 | inequality, $abc = 1$ | 2 (+1 variant) | $X \ge S$, $Y \ge Q$, $X, Y \ge 3$, split $2XY = XY + XY$ | I3, I4, I5, I6 | medium |
| 6 | system of equations | 3 | multiply by the variable, subtract twice | A2, A3 | medium |
| 7 | extremal, integers | 3 (+ a 2nd example) | shift by the mean, bound for each $n$, best $n = 224$, example | A6, A7 | hard |
| 8 | functional, sequences | 1, now complete | pairs good/bad, $a_3$, $a_4$ by hand, induction with the half sequence | A8 | very hard |
| 9 | cyclic inequality | 4 (+6 that fail) | **new:** cubes as variables, « mauvais élèves », tourniquet, then left $\ge \frac13 \ge$ right | I3, I4, I11, I12, I13 | hard |

**Important observation.** Only exercises 1, 3, 5 and 9 are inequalities. Exercises 2, 4 and 6 are
algebraic manipulation; 7 and 8 are olympiad combinatorics/functional problems, and 8 is far harder
than everything else (it now has a complete hand proof, but about a page long). Cauchy-Schwarz in its
« mauvais élèves » form gives the best solution of exercise 9.

---

## 1. Exercise by exercise

### Exercise 1 — $\frac{a^3+b^3}{a^2+b^2} \ge \frac{a+b}{2}$, $a, b > 0$

1. **Clear the denominator and factor.** $2(a^3+b^3) - (a+b)(a^2+b^2) = a^3 + b^3 - a^2b - ab^2 = (a-b)^2(a+b) \ge 0$.
2. **Same sign.** The same difference equals $(a-b)(a^2-b^2)$: the two factors always have the same sign
   (if $a > b$ then $a^2 > b^2$). No need to factor completely. This is the germ of Chebyshev / rearrangement.
3. **Insert an intermediate quantity.** $\frac{a^3+b^3}{a^2+b^2} \ge \frac{a^2+b^2}{a+b} \ge \frac{a+b}{2}$.
   The left one is Cauchy-Schwarz ($(a^3+b^3)(a+b) \ge (a^2+b^2)^2$, or « mauvais élèves » on
   $\frac{a^4}{a} + \frac{b^4}{b}$), the right one is $2(a^2+b^2) \ge (a+b)^2$.
4. **Homogeneity.** Both sides have degree 1, so put $t = a/b$: $(t^3+1)/(t^2+1) \ge (t+1)/2 \iff (t-1)^2(t+1) \ge 0$.

**Teach 1**, mention 2 for intuition (it explains *why* the inequality holds). Solution 3 is good
practice for CS later.

### Exercise 2 — $a+2b$, $b+2c$, $c+2a$ consecutive?

1. **The sum gives the middle.** The sum is $3(a+b+c)$, three consecutive integers sum to $3 \times$ the
   middle one, so the middle is $n = a+b+c$. The gaps to the middle are $b-c$, $c-a$, $a-b$; one of them is $0$.
2. **The largest.** By symmetry let $a$ be the largest; then $(b+2c)-(c+2a) = (b-a)+(c-a) \le -3$, too far apart.
3. *(Fails — instructive.)* Modulo 3, $a+2b \equiv a-b$, and so on. Three consecutive integers cover all
   residues, which gives no contradiction: the obstruction is about size, not about residues.

**Teach 1.** The idea « add everything up » is reused in exercise 6.

### Exercise 3 — $x^2+y^2+z^2 = 12 \Rightarrow x+y+z+\frac{32}{xyz} \ge 10$

Equality case: $x = y = z = 2$. Every step must be an equality there.

**Trap first.** The natural split « $x+y+z \ge 6$ and $\frac{32}{xyz} \ge 4$ » is *wrong*: with
$x^2+y^2+z^2 = 12$ we have $x+y+z \le 6$, not $\ge$. The two terms pull in opposite directions and must be coupled.

1. **AM-GM with 4 terms after splitting.** At equality $\frac{16}{xyz} = 2 = x = y = z$, so
   $x+y+z+\frac{16}{xyz} \ge 4\sqrt[4]{16} = 8$ (the product is a constant). The other half:
   $x^2y^2z^2 \le \left(\frac{12}{3}\right)^3$ gives $xyz \le 8$, so $\frac{16}{xyz} \ge 2$. Total $10$.
2. **One variable, $s = x+y+z$.** $s \le 6$ and $xyz \le s^3/27$, so it suffices that $s + \frac{864}{s^3} \ge 10$ on $(0, 6]$ — factor $216 - s^3$.
3. **One variable, $t = \sqrt[3]{xyz}$.** $x+y+z \ge 3t$ and $t \le 2$, so it suffices that $3t + \frac{32}{t^3} \ge 10$ for $0 < t \le 2$:
   $3t^4 - 10t^3 + 32 = (t-2)(3t^3 - 4t^2 - 8t - 16)$, both factors $\le 0$. (Or: the function decreases on $(0, 2]$.)

**Teach 1**: it is the model of « read the equality case, then split the terms so that AM-GM is tight there ».
Solution 3 is a nice second approach (two bounds that both go the right way, then one variable).

### Exercise 4 — $a+b+c+d = 0$ and $\sum \frac1a = 0$

1. **Eliminate $d$.** $\frac1a+\frac1b+\frac1c = \frac{1}{a+b+c}$, regroup, factor: $(a+b)(b+c)(c+a) = 0$.
2. **Pairs.** $\sum\frac1a = (a+b)\left(\frac1{ab} - \frac1{cd}\right)$, so $a+b = 0$ or $ab = cd$; same with $a, c$; then $b^2 = c^2$.
3. **Polynomial.** $a, b, c, d$ are the roots of $x^4 + e_2x^2 + e_4$ (the $x^3$ and $x$ coefficients are
   $-\sum a = 0$ and $-\sum abc = -abcd \sum\frac1a = 0$). That polynomial is even, so $-a$ is also a root.
4. **One identity.** If $a+b+c+d = 0$, then $(a+b)(a+c)(a+d) = abc+abd+acd+bcd$ (expand; the $a^3$ terms cancel).
   The right side is $abcd\sum\frac1a = 0$. Done in one line.

**Teach 1** (fractions, regrouping, factoring: reusable everywhere). Show 4 as the « wow » ending.

### Exercise 5 — $abc = 1$, $2(\sum a^2)(\sum \frac1{a^2}) \ge 3(\sum a + \sum ab)$

Notation: $X = \sum a^2$, $Y = \sum\frac1{a^2}$, $S = \sum a$, $Q = \sum ab$. Key remark: $abc = 1$ gives $\sum \frac1a = Q$.

1. **Compare piece by piece.** $X \ge \frac{S^2}{3} \ge S$ (since $S \ge 3$), likewise $Y \ge Q$; and $X, Y \ge 3$. Then
   $2XY = XY + XY \ge 3Y + 3X \ge 3Q + 3S$. Variant: $2XY \ge 2SQ = SQ + SQ \ge 3Q + 3S$.
2. **Everything in $S$ and $Q$.** $2XY \ge \frac{2S^2Q^2}{9}$, then show $2(SQ)^2 \ge 27(S+Q)$ from $S, Q \ge 3$.

**Teach 1.** The three ideas: use the constraint to recognise $\sum \frac1a$, « $\sum a^2 \ge \sum a$ when $abc = 1$ »
(an exercise in itself), and splitting a product into two halves.

### Exercise 6 — $a^2+b+c = \frac1a$ (and cyclic), $a, b, c$ distinct?

1. **Subtract, divide by $a - b$.** Gets $abc = 1$, then $a+b+c = 1$, then $(a-1)(a^2+1) = 0$.
2. **Polynomial.** With $s = a+b+c$, all three are roots of $x^3 - x^2 + sx - 1$; Vieta gives $s = 1$, and then only $x = 1$ is a real root.
3. **Multiply by $a$, then subtract twice.** $a^3 + a(s - a) = 1$, i.e. $a^3 - a^2 + sa = 1$, same for $b$ and $c$.
   Subtract and divide by $a - b$: $a^2 + ab + b^2 - (a+b) + s = 0$. Same for $(b, c)$, subtract again and divide by $a - c$: $a + b + c = 1$.
   Then $a^3 - a^2 + a - 1 = (a-1)(a^2+1) = 0$.

**Teach 3**: no Vieta, and it reaches $s = 1$ directly. Solution 2 is the idea behind it, worth showing afterwards.

### Exercise 7 — smallest possible $a_{672}$

Answer $3 + \frac1{224}$, checked exactly for every $n$. Details in `algebre-ex7-solutions.md`.

1. **Shift and contradiction.** Put $b_i = a_i - 3$ (sum $2$). If all $b_i < \frac1{224}$, take 224 numbers with
   an integer sum $T$: $T < 1$ so $T \le 0$ (careful: $T$ can be negative, not « $T \in \{0, 1\}$ »), and the
   other 448 sum to $\ge 2$ while being $< 2$.
2. **Direct, by cases on an integer.** Let $A$ be an integer sum of 224 of the numbers, $M = a_{672}$. Then
   $A \le 224M$ and $2018 - A \le 448M$. Either $A \ge 673$, so $M \ge \frac{673}{224}$, or $A \le 672$, so
   $448M \ge 1346$, again $M \ge \frac{673}{224}$. No shift, no contradiction.
3. **The whole family of bounds.** For any $n$, the same complement argument gives
   $\max b_i \ge \min\left(\frac1n, \frac{2}{672-n}\right)$. The best bound comes when $672 - n = 2n$, so
   $n = 224$. This is how the student *finds* 224 instead of being handed it.

Examples: 224 copies of $3$ and 448 of $3 + \frac1{224}$; or 222 copies of $3$, one $3 - \frac1{224}$ and 449 of
$3 + \frac1{224}$. Small cases suggest the pattern: 3 numbers of sum $2$ give $0, 1, 1$; 6 give $0, 0, \frac12, \ldots$

**Teach 2, then 3 to explain where 224 comes from.** The inequality content is only « a sum of $n$ numbers is at
most $n$ times the largest » plus « an integer $< 1$ is $\le 0$ »; the real skill is choosing $n$ and building the example.

### Exercise 8 — sequences with « at least one of the three equations »

Answer $a_n = n$. **There is now a complete hand proof** (`algebre-ex8-solutions.md`), checked line by line:
with $d_n = a_n - n$ and good/bad pairs, prove $a_3 = 3$ (alternation argument), then $a_4 = 4$ (about ten lines of
pair-chasing, two cases), then induct on the statement « *every* admissible sequence is zero up to $M$ », using
the half sequence $d_{2n}/2$ for even indices and four well-chosen triples for odd $M$.

The old draft had two gaps: $N = 4$ (computer only) and the odd case, whose « same alternation idea » does not
actually work for $N \ge 5$. No second, genuinely different junior-level proof was found. The official correction
is not online. This exercise uses no inequality technique at all.

**Recommendation: leave it out of the inequality progression.** At most, the first steps ($a_3 = 3$, « eventually
constant means zero ») make a nice separate exercise in reasoning.

### Exercise 9 — $x+y+z = 3$, $\sum \frac{x^3}{y^3+8} \ge \frac19 + \frac2{27}(xy+yz+zx)$

**Key discovery: the inequality is weaker than it looks.** Both sides can be separated by the constant $\frac13$:
the left side is always $\ge \frac13$, and the right side is always $\le \frac13$ because $q = xy+yz+zx \le 3$.
The odd form $\frac19 + \frac{2q}{27}$ is just what solution 1 happens to produce.

1. **Factor and AM-GM with 3 terms.** $y^3+8 = (y+2)(y^2-2y+4)$, both factors equal $3$ at $y = 1$, so
   $\frac{x^3}{y^3+8} + \frac{y+2}{27} + \frac{y^2-2y+4}{27} \ge \frac{x}{3}$. Sum the three, use $\sum x^2 = 9 - 2q$.
   Variant 1': first AM-GM in $x$ only ($\frac{x^3}{A} \ge \frac x3 - \frac{2\sqrt A}{27}$), then
   $\sqrt{(y+2)(y^2-2y+4)} \le \frac{y^2-y+6}{2}$. Same proof, but it shows where the quadratic correction comes from.
2. **« Mauvais élèves » on the cubes (shortest).** Put $a = x^3$, $b = y^3$, $c = z^3$, $C = a + b + c$:

   $$\sum \frac{a}{b+8} = \sum \frac{a^2}{ab+8a} \ge \frac{C^2}{(ab+bc+ca) + 8C} \ge \frac{C^2}{\frac{C^2}{3} + 8C} = \frac{3C}{C + 24}.$$

   This increases with $C$, and $C \ge 3$ (from $x^3 + 1 + 1 \ge 3x$). So the left side is $\ge \frac{9}{27} = \frac13$.
   And $q \le \frac{(x+y+z)^2}{3} = 3$ gives right side $\le \frac13$. It does not even use the cyclic order.
3. **« Mauvais élèves » with numerators $x^4$.** $\sum \frac{x^4}{xy^3+8x}$, then $xy \le \frac{x^2+y^2}{2}$ to
   control $\sum xy^3$, ending with $(S-3)(61S+165) \ge 0$. Correct but much heavier.

**Teach 2.** It uses exactly the first sheet's tools (Titu, tourniquet, IAG) plus one new idea: **fit a constant
between the two sides**. Solution 1 stays as the second solution: it trains the AM-GM « companion » technique.
Six failed attempts are in `algebre-impasses.md`.

---

## 2. The toolbox

### Inequality techniques

| Code | Technique | Used in | What the student must really understand |
|---|---|---|---|
| I1 | Move everything to one side, factor, recognise $(\ldots)^2 \times (\text{positive})$ | 1 | factoring $a^3+b^3-a^2b-ab^2$ by grouping; the « same sign » view |
| I2 | Homogeneity: put $t = a/b$ | 1 | when it is allowed (both sides same degree) and what it gains |
| I3 | **Find the equality case first** | 3, 5, 9 | every step must be tight there; it tells you how to split |
| I4 | AM-GM with 2, 3, $n$ terms, and **splitting terms** so that the product is constant and the terms are equal at equality | 3, 5, 9 | $x^2 + \frac2x = x^2 + \frac1x + \frac1x$; why $\frac{32}{xyz}$ is split as $16 + 16$ and not $8 + 24$ |
| I5 | QM-AM and AM-GM « the other way »: from $\sum x^2$ bound $\sum x$ and $xyz$ from above | 3, 5 | knowing which direction each bound gives |
| I6 | Using a constraint: $abc = 1$ turns $\sum\frac1a$ into $\sum ab$, gives $\sum a \ge 3$; $x+y+z = 3$ turns $\sum x^2$ into $9 - 2q$ | 5, 9 | substituting the constraint at the right moment, and the classic « $\sum a^2 \ge \sum a$ » |
| I7 | **Direction check**: never add two bounds that point in opposite directions | 3 | the false split $x+y+z \ge 6$ |
| I8 | Reduce to one variable, then study it (factor out the equality root, or monotonicity) | 3 (alt) | the remaining polynomial has a known root |
| I9 | Bound each term of a cyclic sum by something simpler, then add (« tangent line » / AM-GM linearisation) | 9 | why the bound must be tight at equality and of the right degree |
| I10 | Factor a denominator to expose AM-GM: $y^3 + 8 = (y+2)(y^2-2y+4)$ | 9 | sums of cubes; which factors are equal at equality |
| I11 | Symmetric sums: $s, q, r$ and $\sum x^2 = s^2 - 2q$, $\sum \frac1a = q/r$ | 5, 9 | already in the first sheet (steps 3 and 5) |
| I12 | Cauchy-Schwarz / « mauvais élèves », with a **chosen numerator** ($\frac{a}{b+8} = \frac{a^2}{ab+8a}$) | 9, 1 (alt) | how to turn a fraction into « square over something » so the bottom becomes controllable |
| I13 | **Fit a constant between the two sides**: $L \ge k \ge R$ | 9 | look at what each side can be; a monotone function of one quantity |

### Algebra techniques

| Code | Technique | Used in |
|---|---|---|
| A1 | Eliminate a variable with a linear constraint | 4, 6 |
| A2 | Subtract two symmetric equations and divide by $a - b$ (after checking $a \ne b$) | 6 |
| A3 | Factoring: $a^3 - b^3$, $x^3 - x^2 + x - 1$, $c^2 + ac + bc + ab = (c+a)(c+b)$, grouping | 1, 4, 6, 9 |
| A4 | Add all the equations to find a hidden quantity | 2, 6 |
| A5 | The unknowns are roots of one polynomial (Vieta) | 4 (alt), 6 (alt) |
| A6 | Shift by the mean | 7 |
| A7 | Extremal problems: bound + example; « an integer $< 1$ is $\le 0$ » | 7 |
| A8 | Good/bad pairs, minimal counterexample, eventually constant sequences | 8 |

### What the first sheet (`inegalites-progression`) already covers

I1 (steps 1-2), I4 basic and splitting (steps 4, 6), I5 (steps 5, 8), I6 partly (5.8, 10.1), I11 (steps 3, 5).
I12 basic (step 9).
**Not covered yet:** I3 as an explicit habit, I7 (the direction trap), I8, I9, I10, I12 with a chosen numerator,
I13, all algebra techniques A1-A8.

---

## 3. Reassessment after the work on 7, 8, 9

- **Exercise 9 moves into the core.** Its best solution is a chain of first-sheet tools, so it is the natural
  final target of the inequality track, and it adds two lessons: choosing the numerator in « mauvais élèves »,
  and fitting a constant between the two sides.
- **Exercise 7 is reachable** with a short side track: « sum $\le n \times$ max », « an integer $< 1$ is $\le 0$ »,
  shifting by the mean, choosing the best $n$, building an extremal example. 4 to 6 small problems would do.
- **Exercise 8 stays out.** It is correct and complete now, but it is a page of pair-chasing and an unusual
  induction over all sequences, with no inequality in it.

Proposed scope:

- **Part 1 (30-50 small problems with hints):** I3, I4 (splitting, choosing the companion), I5/I7 (directions),
  I6 (constraints), I9/I10 (bound each term then sum), I12 (chosen numerator), I13 (separating constant); a short
  algebra strand A1-A4 for exercises 2, 4, 6; a short extremal strand for exercise 7.
- **Part 2 (chaining):** toward 1, 3, 5, 9 first, then 4 and 6, then 7.

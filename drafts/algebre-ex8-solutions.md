# Exercice 8 — suites « presque additives »

**Énoncé.** Trouver toutes les suites réelles $a_1, a_2, \ldots$ telles que $a_1 = 1$, $a_2 = 2$
et, pour tout triplet $(m, n, k)$ d'entiers $\geq 1$ deux à deux distincts, au moins une des
égalités $a_m + a_n = a_{m+n}$, $a_n + a_k = a_{n+k}$, $a_m + a_k = a_{m+k}$ est vraie.

**Réponse.** Seulement $a_n = n$.

Elle convient : $m + n = m + n$, donc les trois égalités sont vraies pour tout triplet.

---

## 0. Reformulation (common to everything below)

On pose $d_n = a_n - n$. Alors $a_x + a_y = a_{x+y}$ équivaut à $d_x + d_y = d_{x+y}$, puisque
la partie $n$ est additive. Hypothèse : $d_1 = d_2 = 0$. Il faut montrer que $d_n = 0$ pour tout $n$.

**Vocabulaire.** Pour $x \neq y$, la paire $\{x, y\}$ est *bonne* si $d_x + d_y = d_{x+y}$, et
*mauvaise* sinon. L'hypothèse dit :

> **(T)** Parmi trois indices distincts, il y a toujours une paire bonne.
> Autrement dit, si $\{u, v\}$ et $\{u, w\}$ sont mauvaises, alors $\{v, w\}$ est bonne.

On dit qu'une suite $d$ est **admissible** si elle vérifie (T) et $d_1 = d_2 = 0$.

**Sauts.** Comme $d_1 = 0$, la paire $\{1, k\}$ ($k \geq 2$) est mauvaise exactement quand
$d_{k+1} \neq d_k$. On dit alors que $k$ est un *saut*.

> **(S)** Deux sauts distincts $j, k$ forment une bonne paire : $d_{j+k} = d_j + d_k$.
> (Les paires $\{1, j\}$ et $\{1, k\}$ sont mauvaises, on applique (T).)

**Lemme 0 (constante à l'infini).** Si $d_n = c$ pour tout $n$ assez grand, alors $c = 0$.

*Preuve.* On prend trois indices distincts $x, y, z$ assez grands. Leurs sommes deux à deux
sont aussi grandes, donc $d_x + d_y = 2c$ et $d_{x+y} = c$. Si $c \neq 0$, les trois paires sont
mauvaises, ce que (T) interdit. $\square$

En particulier, si une suite admissible n'a **aucun saut** à partir d'un rang $r$, elle est
constante à partir de $r$. Cette constante est donc nulle.

**Lemme 1 (demi-suite).** Si $d$ vérifie (T), alors la suite $b_n = d_{2n}/2$ vérifie aussi (T).

*Preuve.* Si $m, n, k$ sont distincts, alors $2m, 2n, 2k$ le sont aussi. De plus,
$b_m + b_n = b_{m+n}$ équivaut à $d_{2m} + d_{2n} = d_{2m+2n}$. La condition (T) pour $b$ sur
$(m, n, k)$ est donc exactement la condition (T) pour $d$ sur $(2m, 2n, 2k)$. $\square$

On a $b_1 = d_2/2 = 0$ et $b_2 = d_4/2$. Donc **si $d_4 = 0$, la suite $b$ est encore admissible.**
C'est tout l'intérêt de calculer $a_4$ à la main.

---

## Solution 1 (complete, recommended): $a_3$ and $a_4$ by hand, then induction with the half sequence

### Lemme 2 : $d_3 = 0$ pour toute suite admissible.

Supposons $e = d_3 \neq 0$. Alors $\{1, 2\}$ est mauvaise, car $d_1 + d_2 = 0 \neq d_3$. Par (T),
pour tout $k \geq 3$, l'une des paires $\{1, k\}$ ou $\{2, k\}$ est bonne :
$$d_{k+1} = d_k \quad \text{ou} \quad d_{k+2} = d_k.$$

* **S'il n'y a aucun saut $k \geq 3$**, alors $d_n = e$ pour tout $n \geq 3$, ce que le Lemme 0
  interdit.
* **Sinon, soit $k \geq 3$ un saut.** On a $d_{k+1} \neq d_k$, donc $d_{k+2} = d_k \neq d_{k+1}$ :
  $k+1$ est aussi un saut. De proche en proche, tout $n \geq k$ est un saut et
  $d_{n+2} = d_n$. La suite alterne donc entre deux valeurs $\alpha \neq \beta$ : $\alpha$ sur les
  grands indices pairs, $\beta$ sur les grands indices impairs.
  - Trois grands indices pairs : on compare $2\alpha$ et $\alpha$, donc $\alpha = 0$ par (T).
  - Trois grands indices impairs : leurs sommes sont paires, on compare $2\beta$ et $\alpha = 0$,
    donc $\beta = 0$.

  On obtient $\alpha = \beta$, contradiction. $\square$

### Lemme 3 : $d_4 = 0$ pour toute suite admissible.

*(This is the case the earlier draft could not do by hand.)*

On a $d_1 = d_2 = d_3 = 0$. Supposons $e = d_4 \neq 0$. Alors $3$ est un saut, et par (S) :

> pour tout saut $k \neq 3$, on a $d_{k+3} = d_k$.

S'il n'y a aucun saut $\geq 4$, la suite vaut $e \neq 0$ à partir du rang 4, ce que le Lemme 0
interdit. Soit donc $k \geq 4$ **le plus petit saut** $\geq 4$ :
$$d_4 = d_5 = \cdots = d_k = e, \qquad g := d_{k+1} \neq e.$$

**Cas $k \geq 5$.**

1. $\{2, 3\}$ est mauvaise, car $d_5 = e \neq 0$ (on a $5 \leq k$). $\{2, k-1\}$ est mauvaise,
   car $d_{k+1} = g \neq e = d_2 + d_{k-1}$ (on a $k-1 \geq 4$). Par (T), $\{3, k-1\}$ est bonne :
   $d_{k+2} = d_{k-1} = e$.
2. $3$ et $k$ sont des sauts : $d_{k+3} = d_k = e$.
3. $d_{k+2} = e \neq g = d_{k+1}$, donc $k+1$ est un saut. Avec $3$, cela donne
   $d_{k+4} = d_{k+1} = g$. Avec $k$, cela donne $d_{2k+1} = d_k + d_{k+1} = e + g$.
4. $\{2, k+2\}$ est mauvaise, car $d_{k+4} = g \neq e = d_2 + d_{k+2}$. On a vu au point 1 que
   $\{2, k-1\}$ est mauvaise. Par (T), $\{k-1, k+2\}$ est bonne :
   $d_{2k+1} = d_{k-1} + d_{k+2} = 2e$.
5. Avec le point 3 : $e + g = 2e$, donc $g = e$. Contradiction.

**Cas $k = 4$** : $d_5 = g \neq e$. Les sauts $3$ et $4$ donnent $d_7 = d_4 = e$.

* *Sous-cas $d_6 = g$.* $\{2, 4\}$ est mauvaise ($d_6 = g \neq e$) et $\{2, 5\}$ aussi
  ($d_7 = e \neq g$). Donc $\{4, 5\}$ est bonne : $d_9 = e + g$. Or $6$ est un saut
  ($d_7 = e \neq g = d_6$), donc avec $3$ on a $d_9 = d_6 = g$. On en tire $e = 0$, contradiction.
* *Sous-cas $d_6 \neq g$.* Alors $5$ est un saut. Les sauts $3, 4, 5$ donnent :
  $d_8 = d_5 = g$ (paire $\{3,5\}$) et $d_9 = e + g$ (paire $\{4,5\}$).
  Ensuite $7$ est un saut ($d_8 = g \neq e = d_7$). Il donne $d_{10} = d_7 = e$ (avec $3$) et
  $d_{11} = d_4 + d_7 = 2e$ (avec $4$).
  $\{2, 5\}$ est mauvaise ($d_7 = e \neq g$) et $\{2, 6\}$ aussi ($d_8 = g \neq d_6$). Donc
  $\{5, 6\}$ est bonne : $d_{11} = g + d_6$, d'où $d_6 = 2e - g$.
  Comme $g \neq e$, on a $d_6 \neq e = d_7$ : $6$ est un saut.
  Avec $4$ : $d_{10} = d_4 + d_6$, c'est-à-dire $e = e + d_6$, donc $d_6 = 0$ et $g = 2e$.
  Avec $3$ : $d_9 = d_6$, c'est-à-dire $e + g = 0$, donc $3e = 0$. Contradiction. $\square$

### Théorème : toute suite admissible est nulle.

Notons $S(M)$ : « toute suite admissible vérifie $d_1 = \cdots = d_M = 0$ ». Les Lemmes 2 et 3
donnent $S(4)$. Soit $M \geq 5$ avec $S(M-1)$ vrai. On prend une suite admissible $d$ et on
pose $e = d_M$. On sait que $d_1 = \cdots = d_{M-1} = 0$.

Par le Lemme 1, la suite $b_n = d_{2n}/2$ vérifie (T). Elle vérifie aussi $b_1 = 0$ et
$b_2 = d_4/2 = 0$, donc elle est **admissible**, et $S(M-1)$ s'applique à elle :
$$d_{2j} = 0 \quad \text{pour } j \leq M-1, \text{ c'est-à-dire pour tout indice pair } \leq 2M-2. \qquad (\star)$$

**$M$ pair.** Alors $M = 2j$ avec $j \leq M-1$, donc $d_M = 0$ par $(\star)$.

**$M$ impair.** Supposons $e \neq 0$.

1. Pour $j \in \{2, 4\}$ : $\{j, M-j\}$ est mauvaise, car sa somme vaut $M$ et
   $0 + 0 \neq e$ ($M$ impair, donc $j \neq M-j$, et $M - 4 \geq 1$).
   $\{M-j, M\}$ est mauvaise, car $2M - j$ est pair et $\leq 2M-2$, donc $d_{2M-j} = 0 \neq e$ par $(\star)$.
   Par (T), $\{j, M\}$ est bonne : $d_{M+2} = d_{M+4} = e$.
2. $\{1, M\}$ est mauvaise ($d_{M+1} = 0 \neq e$) et $\{1, M+2\}$ aussi
   ($d_{M+3} = 0 \neq e = d_{M+2}$, et $M+3 \leq 2M-2$ car $M \geq 5$).
   Donc $\{M, M+2\}$ est bonne : $d_{2M+2} = 2e$.
3. Le triplet $\{1, M-1, M+3\}$ n'a que des paires mauvaises :
   $\{1, M-1\}$ car $d_M = e \neq 0$ ;
   $\{1, M+3\}$ car $d_{M+4} = e \neq 0 = d_{M+3}$ ;
   $\{M-1, M+3\}$ car $d_{2M+2} = 2e \neq 0 = d_{M-1} + d_{M+3}$.
   C'est une contradiction.

*Autre fin possible pour le point 3.* $b_{M+1} = d_{2M+2}/2 = e \neq 0$. Mais la demi-suite
de $b$, $c_n = b_{2n}/2 = d_{4n}/4$, est admissible ($c_2 = d_8/4 = 0$ par $(\star)$). Donc
$S(M-1)$ donne $c_{(M+1)/2} = 0$, c'est-à-dire $d_{2M+2} = 0$. Contradiction.

Donc $S(M)$ est vrai pour tout $M$, et $a_n = n$ pour tout $n$. $\blacksquare$

**Remarque de rédaction.** On peut aussi écrire la récurrence comme un « plus petit
contre-exemple ». On prend $N$ minimal **parmi toutes les suites admissibles non nulles**, et non
pour une suite fixée. L'argument de la demi-suite fabrique en effet *une autre* suite.

---

## Solution 2? — honest status

I did **not** find a second complete solution that is genuinely different and fit for a junior.
Here is what was tried.

* **Direct induction with no auxiliary sequence** (assume $d_1 = \cdots = d_{N-1} = 0$ and
  $d_N = e \neq 0$, then find a triangle of bad pairs). It works for each $N$, but the triangles
  depend on $N$ and reach up to index $\approx 2N+2$. A computer found closed case trees for
  $N = 3, \ldots, 13$. In them the even-$N$ cases have no uniform pattern: several end blocks
  $d_N = \cdots = d_k = e$ survive for a long time. One useful general tool came out of this:
  > **Lemme du petit triangle.** Si $x < y < z < N$, les trois nombres $d_{x+y}, d_{x+z}, d_{y+z}$
  > ne sont pas tous non nuls. (Pour $x, y < N$, la paire $\{x, y\}$ est mauvaise exactement
  > quand $d_{x+y} \neq 0$.)

  For odd $N = 2r+1$, it applies to $(r, r+1, r+2)$ and gives $d_{N+1} = 0$ or $d_{N+2} = 0$.
  It also rules out three consecutive values $e$ after $N$. It kills many cases quickly, but the
  full case analysis is long and ad hoc.
* **The "structure at infinity" route.** Show $d$ is eventually linear, then use the elements that
  are bad with every large index. The second half is easy and nice for juniors:
  - *if $d$ is eventually $0$*, let $m$ be the largest index with $d_m \neq 0$;
  - every index $s$ with $d_s \neq 0$ is bad with every large $y$, so these indices are pairwise
    good;
  - this forces at most two such indices, and the triangle $\{1, m-1, m\}$ or $\{1, s-1, s\}$
    gives a contradiction.

  The first half ("eventually linear") I could not prove in an elementary way. It is false
  without the starting values: $a = (1, 3, 3, 4, 5, 6, \ldots)$, i.e. $a_n = n$ except $a_2 = 3$,
  is valid. So is $a_n = cn$ for any $c$.

What *does* have two different proofs within Solution 1:

* **The end of the odd step**: the triangle $\{1, M-1, M+3\}$, or the quarter sequence $d_{4n}/4$.
* **$a_3$**: the proof above. Equivalently, in jump language: take the first jump $k \geq 3$, and
  (S) with the jump 2 forces every later index to be a jump. That is the same idea in other words.

---

## Critique of the earlier draft

* **Step 1 ($a_3 = 3$)**: correct. It is Lemme 2 above.
* **Halving for even $N \geq 6$**: correct. Distinctness is kept ($2m, 2n, 2k$ are distinct), and
  the hypothesis for $b$ is literally the hypothesis for $a$ on even indices. **Caveat:** the
  minimality must be over *all* valid sequences (or written as the statement $S(M)$ above),
  because $b$ is a different sequence. It also needs $a_4 = 4$, so it silently relies on the
  case $N = 4$. That case is not optional, since $N = 8 \to 4$.
* **"$N$ odd: same alternation idea"**: **this is a gap.** For $N = 3$ the alternation comes from
  "$d_{k+1} = d_k$ or $d_{k+2} = d_k$". For $N \geq 5$ the analogous constraint, from the bad
  pair $\{1, N-1\}$, is "$d_{k+1} = d_k$ or $d_{k+N-1} = d_k$". It does not propagate.
  The conclusion is true, though. The computer confirms that for odd $N$ the values are forced to
  alternate ($e$ on odd indices, $0$ on even ones) up to about $2N$. The right justification is
  $(\star)$, which again comes from the half sequence.
* **$N = 4$**: now closed by hand (Lemme 3). The earlier draft only had a computer check.

---

## Computer checks (python3, scripts not kept)

1. **Exact symbolic case-split prover** (`sym.py`, `symk.py`). The unknowns $d_N, \ldots, d_M$ are
   real variables. Each triple gives the disjunction "bad pair 1 is good, or pair 2 is good, or
   pair 3 is good". The prover branches on it, keeps the equalities by exact Gaussian elimination
   over $\mathbb{Q}$, and keeps the inequalities ($e \neq 0$ and every "this pair is bad"). A branch
   closes when a triple is forced to be all bad, or an inequality becomes $0 = 0$.
   - $d_1 = d_2 = 0$, $d_3 \neq 0$ is refuted using indices $\leq 12$. With indices $\leq 11$ it is
     not refuted, so a finite window really has to look ahead.
   - $d_1 = d_2 = d_3 = 0$, $d_4 \neq 0$ is refuted with indices $\leq 13$, not with $\leq 12$.
   - For general $N$ the refutation needs about $2N+2$ indices ($N = 5$: 12, $N = 7$: 16,
     $N = 9$: 20).
2. **Every hand argument was replayed by the same prover, restricted to the triples it cites.**
   - Lemme 3, case $k \geq 5$: triples $(2,3,k-1)$, $(1,3,k)$, $(1,3,k+1)$, $(1,k,k+1)$,
     $(2,k-1,k+2)$, checked for $k = 5, \ldots, 10$ and $15$.
   - Lemme 3, case $k = 4$: both sub-cases.
   - The odd step: from $(\star)$, the triples $(2,M-2,M)$, $(4,M-4,M)$, $(1,M,M+2)$,
     $(1,M-1,M+3)$ alone give a contradiction, checked for every odd $M$ from 5 to 39.
3. **Integer brute force** (values in $\{-2, \ldots, 2\}$) on finite windows $[1, M]$. Only the
   prefix up to about $M/2$ is forced to be $0$. This is a warning about finite truncations: for
   instance, $d = 0$ on $[1, M-1]$ with $d_M = 1$ breaks no triple inside $[1, M]$.

---

## Naive attempts that fail (for the "failed attempts" sheet)

1. **"Strong induction on $n$, using only indices $\leq n$."** It cannot work. The sequence
   $d_1 = \cdots = d_{n-1} = 0$, $d_n = 1$ breaks no triple whose indices are all $\leq n$: the
   only bad pairs are those with sum $n$, and two such pairs never share an element and close a
   triangle.
   *Lesson:* the proof must look at indices beyond $n$, up to about $2n$.
   *Recovery:* use "jumps", "constant at infinity", or a whole auxiliary sequence.
2. **"Take $(1, 2, 3)$: one of $a_3 = 3$, $a_4 = a_1 + a_3$, $a_5 = a_2 + a_3$ holds, and the first
   one is the useful one, so $a_3 = 3$."** This is a logic error: you may not choose *which*
   alternative holds.
   *Recovery:* argue by contradiction. If $a_3 \neq 3$, the pair $\{1, 2\}$ is bad, and that is
   exactly what turns the hypothesis into a usable "or" for every $k$.
3. **"$b_n = a_{2n}/2$ satisfies the same hypothesis, so $b_n = n$, done."** This is circular. It
   also needs $b_2 = 2$, that is $a_4 = 4$, and it says nothing about odd indices.
   *Recovery:* put it inside an induction on $M$ for the statement "every admissible sequence is
   $0$ up to $M$". Prove $a_3$ and $a_4$ by hand, and add the odd-index argument.

**Why $a_2 = 2$ matters.** $a = (1, 3, 3, 4, 5, \ldots)$ (i.e. $a_n = n$ except $a_2 = 3$) satisfies
the hypothesis, because every bad pair contains the index 2. A proof that never uses $a_2$ is
therefore impossible.

---

## What suits a junior

* **Fully suitable:** the reformulation with $d_n$ and the triangle-free picture (T); the jump
  language and (S); the Lemme 0 (three large indices); Lemme 2. These are short, visual, and
  reusable.
* **Suitable but demanding:** Lemme 3. It is plain "chasing" of good and bad pairs, about ten
  lines, and makes a good guided exercise.
* **The conceptual hurdle:** the half-sequence step. The induction is on a statement about *all*
  sequences ("every admissible sequence vanishes up to $M$"), not about one fixed sequence. This
  idea deserves its own warm-up exercise.

---
id: "41517"
title: "Cinq nombres écrits avec des 1 et des 2"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [double-comptage, denombrement, paires, majoration, encadrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73582 ; журнал «Квант», 1970, № 10, задача М47"
  url: "https://problems.ru/view_problem_details_new.php?id=73582"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/73582.html"
---

## Statement

Avec les chiffres $1$ et $2$, on a écrit cinq nombres de $n$ chiffres. Deux nombres quelconques parmi ces cinq ont des chiffres identiques à exactement $m$ rangs (positions) ; mais il n'y a aucun rang où les cinq nombres ont tous le même chiffre.

Montrer que $\frac{2}{5} \leqslant \frac{m}{n} \leqslant \frac{3}{5}$.

## Hints

1. Écrire les cinq nombres les uns sous les autres : on regarde colonne par colonne.
2. Dans une colonne, il y a cinq chiffres égaux à $1$ ou $2$, mais pas tous égaux. Combien de paires de nombres ont le même chiffre dans cette colonne ?
3. Compter de deux façons le nombre total de couples (paire de nombres, rang où ils coïncident).

## Solution

**Dans une colonne.** Les cinq chiffres sont des $1$ et des $2$, pas tous égaux. S'il y a $k$ chiffres $1$ ($1 \leqslant k \leqslant 4$) et $5 - k$ chiffres $2$, le nombre de paires de nombres qui ont le même chiffre dans cette colonne est
$$\binom{k}{2} + \binom{5-k}{2}.$$
Pour $k = 1$ ou $4$ : $0 + 6 = 6$. Pour $k = 2$ ou $3$ : $1 + 3 = 4$. Dans chaque colonne, il y a donc entre $4$ et $6$ paires de nombres qui coïncident.

**Total sur les $n$ colonnes.** Le nombre $T$ de couples (paire de nombres, colonne où ils coïncident) vérifie donc $4n \leqslant T \leqslant 6n$.

**L'autre comptage.** Il y a $5 \times 4 : 2 = 10$ paires de nombres, et chacune coïncide à exactement $m$ rangs. Donc $T = 10m$.

**Conclusion.** $4n \leqslant 10m \leqslant 6n$, c'est-à-dire $\frac{2}{5} \leqslant \frac{m}{n} \leqslant \frac{3}{5}$.

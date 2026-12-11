---
id: "41783"
title: "Tout entier est un terme ou une somme de deux termes"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, majoration, suites, paires]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73697 ; журнал «Квант», 1972, № 9, задача М162 (автор Ю. Г. Ерошкин)"
  url: "https://problems.ru/view_problem_details_new.php?id=73697"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/73697.html"
---

## Statement

Une suite strictement croissante d'entiers naturels $a_1 < a_2 < a_3 < \cdots$ a la propriété suivante : **tout** entier naturel est soit un terme de la suite, soit la somme de deux termes de la suite (qui peuvent être égaux).

Montrer que $a_n \leqslant n^2$ pour tout $n \geqslant 1$.

## Hints

1. Fixez $n$ et regardez seulement les $n - 1$ premiers termes $a_1, \ldots, a_{n-1}$. Combien de sommes de deux de ces termes peut-on former ?
2. Combien de nombres de $1$ à $n^2$ sont, soit l'un de ces termes, soit une de ces sommes ?
3. Il reste un entier $m \leqslant n^2$ qui n'est ni l'un des termes $a_1, \ldots, a_{n-1}$, ni une somme de deux d'entre eux. Que dire de $m$ ?

## Solution

Fixons $n \geqslant 1$. Considérons les $n - 1$ premiers termes $a_1, \ldots, a_{n-1}$ et toutes les sommes $a_i + a_j$ avec $1 \leqslant i \leqslant j \leqslant n - 1$. Il y a $\frac{(n-1)n}{2}$ telles sommes (choisir deux indices éventuellement égaux : $n - 1$ cas $i = j$, plus $\binom{n-1}{2}$ cas $i < j$).

Le nombre total de nombres ainsi obtenus est au plus
$$(n - 1) + \frac{n(n-1)}{2} = \frac{(n-1)(n+2)}{2} < n^2 .$$

Il y a $n^2$ entiers de $1$ à $n^2$, donc au moins un d'entre eux, notons-le $m$, n'est **ni** l'un des termes $a_1, \ldots, a_{n-1}$, **ni** une somme de deux d'entre eux. D'après l'hypothèse, $m$ est quand même un terme de la suite, ou une somme de deux termes.

- Si $m$ est un terme $a_k$, comme ce n'est pas l'un des $n-1$ premiers, $k \geqslant n$, donc $a_n \leqslant a_k = m \leqslant n^2$.
- Si $m = a_i + a_j$ est une somme de deux termes, l'un des deux au moins a un indice $\geqslant n$, disons $j \geqslant n$ (sinon $m$ serait une somme de deux des $n - 1$ premiers termes). Alors $m > a_j \geqslant a_n$, d'où $a_n < m \leqslant n^2$.

Dans les deux cas, $a_n \leqslant n^2$.

**Conclusion : $a_n \leqslant n^2$ pour tout $n$.**

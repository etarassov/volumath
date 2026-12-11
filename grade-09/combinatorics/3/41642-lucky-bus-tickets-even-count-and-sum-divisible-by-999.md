---
id: "41642"
title: "Les tickets chanceux : leur nombre est pair, leur somme est divisible par 999"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, bijection, symetrie, paires, chiffres, divisibilite]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 32040 ; Турнир им. Ломоносова, 7-й, 1984, задача 6. Les tickets de bus russes à six chiffres sont gardés tels quels"
  url: "https://problems.ru/view_problem_details_new.php?id=32040"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/32040.html"
---

## Statement

Les tickets de bus portent un numéro de six chiffres, de $000000$ à $999999$. Un ticket est dit **chanceux** si la somme de ses trois premiers chiffres est égale à celle de ses trois derniers (par exemple $123\,150$ ou $004\,310$, mais pas $123\,456$).

Montrer que :

a) le nombre de tickets chanceux est pair ;

b) la somme des numéros de tous les tickets chanceux est divisible par $999$.

## Hints

1. À un ticket, associez un autre ticket chanceux en remplaçant chaque chiffre $c$ par $9 - c$.
2. Vérifiez que cette opération renvoie bien un ticket chanceux, et que le ticket obtenu est toujours différent du ticket de départ.
3. Que vaut la somme d'un ticket et de son associé ?

## Solution

À un ticket $N$ de chiffres $c_1 c_2 c_3 c_4 c_5 c_6$, on associe le ticket $N'$ de chiffres $9 - c_1, \ldots, 9 - c_6$.

**$N'$ est chanceux si $N$ l'est.** La somme des trois premiers chiffres de $N'$ est $27 - (c_1 + c_2 + c_3)$, celle des trois derniers est $27 - (c_4 + c_5 + c_6)$. Elles sont égales si $c_1 + c_2 + c_3 = c_4 + c_5 + c_6$.

**$N' \neq N$.** Sinon $c_1 = 9 - c_1$, soit $c_1 = 4{,}5$, ce qui est impossible pour un chiffre.

Et $(N')' = N$. Les tickets chanceux se regroupent donc en **paires** $\{N, N'\}$ : toutes différentes, deux à deux sans élément commun.

**a)** Les tickets chanceux se rangent en paires, leur nombre est pair.

**b)** Dans une paire, chaque chiffre de $N$ et le chiffre de même position dans $N'$ ont pour somme $9$, donc
$$N + N' = 999\,999 = 999 \times 1\,001 .$$
La somme de tous les tickets chanceux est (nombre de paires) $\times 999\,999$, qui est un multiple de $999$.

On peut aussi le vérifier avec un ordinateur : il y a $55\,252$ tickets chanceux, soit $27\,626$ paires.

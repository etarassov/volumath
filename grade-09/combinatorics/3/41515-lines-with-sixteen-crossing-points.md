---
id: "41515"
title: "Des droites avec seize points d'intersection"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [droites, points-d-intersection, paires, double-comptage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65482 ; Московская математическая регата, 2015/16, 11 класс, задача 11.3.3"
  url: "https://problems.ru/view_problem_details_new.php?id=65482"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65482.html"
---

## Statement

On trace $n$ droites dans le plan. Deux d'entre elles se coupent toujours, mais quatre d'entre elles ne passent jamais par un même point.

Au total, il y a $16$ points d'intersection, et par $6$ de ces points passent trois droites.

Trouver $n$.

## Hints

1. Si trois droites ne passaient jamais par un même point, combien y aurait-il de points d'intersection pour $n$ droites ?
2. Un point où passent trois droites remplace combien de points d'intersection « ordinaires » ?
3. Compte de deux façons les paires de droites.

## Solution

**Compter les paires de droites.** Chaque paire de droites se coupe en un point, et il y a $\frac{n(n-1)}{2}$ paires de droites.

Regardons maintenant les $16$ points d'intersection.

- Par chacun des $16 - 6 = 10$ points « ordinaires » passent exactement deux droites : chacun correspond à $1$ paire.
- Par chacun des $6$ autres points passent trois droites, qui forment $3$ paires : chacun correspond à $3$ paires.

Chaque paire de droites est comptée une fois et une seule, en son point d'intersection. Donc

$$\frac{n(n-1)}{2} = 10 \times 1 + 6 \times 3 = 28,$$

c'est-à-dire $n(n-1) = 56 = 8 \times 7$. Comme $n(n-1)$ augmente avec $n$, la seule solution est $n = 8$.

**Réponse.** $n = 8$.

## Going further

On peut aussi imaginer qu'on « bouge » un peu les droites pour que trois d'entre elles ne passent plus jamais par un même point. Chaque point triple éclate alors en $3$ points ordinaires, ce qui ajoute $2$ points. On obtient $16 + 6 \times 2 = 28$ points pour des droites en position générale, d'où le même calcul.

Le calcul dit seulement que, si une telle figure existe, elle a $8$ droites. Chercher à la dessiner est un bon défi de construction pour qui a fini.

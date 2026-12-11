---
id: "42124"
title: "Au plus 3S − 6 lignes"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, graphe-planaire, formule-euler, inegalite, demonstration]
adapted_from: null
see_also: ["42123", "42125", "42127"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30798 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 20 (la задача 30799, sur le cas d'un graphe non connexe, est traitée en complément)"
  url: "https://problems.ru/view_problem_details_new.php?id=30798"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30798.html"
---

## Statement

On considère un dessin plan d'un seul tenant, formé de $S \geqslant 3$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités), deux points étant reliés par au plus une ligne.

Montrer que $A \leqslant 3S - 6$.

On admet la **formule d'Euler** : pour un dessin du plan d'un seul tenant, formé de $S$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités), et qui découpe le plan en $F$ régions, **la région extérieure comprise**,

$$S - A + F = 2 .$$

## Hints

1. Notons $F$ le nombre de régions. Chaque région est bordée par au moins trois lignes ; que peut-on en déduire sur $2A$ et $3F$ ?
2. Remplacez $F$ à l'aide de la formule d'Euler.

## Solution

Notons $F$ le nombre de régions du plan (la région extérieure comprise).

**Comptons les côtés des régions.** Chaque région est bordée par au moins $3$ lignes (il n'y a ni ligne qui boucle, ni deux lignes entre les mêmes points, et $S \geqslant 3$). Chaque ligne borde deux régions (une de chaque côté, éventuellement la même). En comptant de deux façons le nombre de couples (ligne, côté de cette ligne), on obtient $2A \geqslant 3F$.

**Formule d'Euler.** $S - A + F = 2$ donc $F = 2 - S + A$. En remplaçant dans l'inégalité :

$$2A \geqslant 3(2 - S + A) = 6 - 3S + 3A, \qquad \text{donc} \qquad A \leqslant 3S - 6 . \qquad \blacksquare$$

## Going further

Et si le dessin n'est pas d'un seul tenant ? Si $S \geqslant 3$, on peut ajouter des lignes entre les morceaux séparés, sans créer de croisement, jusqu'à obtenir un dessin d'un seul tenant. Ce nouveau dessin vérifie l'inégalité, et il a plus de lignes que le premier : l'inégalité $A \leqslant 3S - 6$ est donc vraie aussi pour le premier. (Elle est fausse pour $S = 2$ points reliés par un segment.)

---
id: "41410"
title: "Ranger cent enfants en six opérations"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [algorithme, ordre, permutations, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66102 ; Турнир городов, 38-й турнир (2016/17), весенний тур, базовый вариант, 8-9 класс, задача 4 (автор И.И. Богданов)"
  url: "https://problems.ru/view_problem_details_new.php?id=66102"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/66102.html"
---

## Statement

$100$ enfants de tailles toutes différentes sont alignés. On a le droit de choisir $50$ enfants **qui se suivent** dans la rangée et de les réordonner entre eux comme on veut ; les autres ne bougent pas.

Comment, en seulement six opérations de ce type, être sûr de ranger tous les enfants du plus grand au plus petit, de gauche à droite, quelle que soit la rangée de départ ?

## Hints

1. Découpe la rangée en quatre blocs de $25$ places : $A$, $B$, $C$, $D$. Une opération peut porter sur deux blocs voisins.
2. À chaque opération, range les $50$ enfants choisis du plus grand au plus petit.
3. Commence par $AB$, puis $BC$, puis $CD$. Où se trouvent alors les $25$ plus petits enfants ?

## Solution

Appelons $A$, $B$, $C$, $D$ les quatre blocs de $25$ places, de gauche à droite. À chaque opération, on prend deux blocs voisins et on range leurs $50$ enfants du plus grand au plus petit.

**Les 25 plus petits vont dans $D$.** Faisons les opérations sur $AB$, puis $BC$, puis $CD$.

- Après $AB$, les enfants de $A \cup B$ qui font partie des $25$ plus petits de toute la rangée sont rangés à droite de $AB$, donc dans $B$ : il ne reste plus aucun des $25$ plus petits dans $A$. (Il y en a au plus $25$, ils tiennent dans $B$.)
- Après $BC$, de même, plus aucun des $25$ plus petits n'est dans $B$ : ils sont tous dans $C$ ou $D$.
- Après $CD$, les $25$ plus petits, qui sont tous dans $C \cup D$, sont rangés à droite, c'est-à-dire qu'ils remplissent exactement $D$, dans le bon ordre.

Le bloc $D$ est désormais définitif.

**Les 25 suivants vont dans $C$.** On recommence avec $AB$ puis $BC$, sur les $75$ enfants restants. Le même raisonnement montre que les $25$ plus petits d'entre eux finissent dans $C$, bien rangés.

**Les 50 plus grands.** Il reste $A$ et $B$, qui contiennent les $50$ plus grands enfants. Une dernière opération sur $AB$ les range.

En tout : $AB$, $BC$, $CD$, $AB$, $BC$, $AB$, soit **six opérations**, et la rangée est triée du plus grand au plus petit.

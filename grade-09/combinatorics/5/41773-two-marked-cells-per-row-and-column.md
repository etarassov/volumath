---
id: "41773"
title: "Deux cases marquées par ligne et par colonne"
grade: 9
theme: combinatorics
difficulty: 5
duration_min: 45
tags: [denombrement, graphe, partition, cycle, quadrillage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78599 ; Московская математическая олимпиада, 1966 (29-я), 1-й вариант, 9-11 классы, 2-й тур, задача 5"
  url: "https://problems.ru/view_problem_details_new.php?id=78599"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78599.html"
---

## Statement

Sur un quadrillage de $11 \times 11$ cases, on marque $22$ cases de façon qu'il y ait **exactement deux** cases marquées dans chaque ligne et exactement deux dans chaque colonne.

Deux dispositions sont dites **équivalentes** si on peut passer de l'une à l'autre en échangeant plusieurs fois des lignes entre elles et des colonnes entre elles.

Combien y a-t-il de dispositions deux à deux non équivalentes ?

## Hints

1. Partez d'une case marquée. Allez sur l'autre case marquée de sa ligne, puis sur l'autre case marquée de sa colonne, et ainsi de suite en alternant. Que se passe-t-il à la fin ?
2. Combien de lignes (et de colonnes) un tel « circuit » utilise-t-il au minimum ?
3. Montrez que deux dispositions dont les circuits utilisent les mêmes nombres de lignes sont équivalentes, et que le contraire est impossible. Il reste à compter les façons d'écrire $11$ comme somme de nombres $\geqslant 2$.

## Solution

**Les circuits.** Partons d'une case marquée $c_1$. Allons sur l'autre case marquée de sa ligne, puis sur l'autre case marquée de la colonne de cette case, puis de nouveau sur l'autre case marquée de la ligne, etc. En alternant ainsi ligne et colonne, on finit par revenir à la case $c_1$ : il n'y a que $22$ cases marquées, et on ne peut jamais retomber sur une case déjà visitée sans que ce soit $c_1$, puisque chaque case marquée a une seule « autre case marquée » dans sa ligne et une seule dans sa colonne. On obtient un **circuit** qui passe par $m$ lignes et $m$ colonnes, avec $2m$ cases marquées.

On a $m \geqslant 2$ : avec $m = 1$, la ligne aurait ses deux cases marquées dans la même colonne, ce qui est absurde.

Les circuits partagent les $11$ lignes (et les $11$ colonnes) en groupes : chaque ligne appartient à un seul circuit. Si les circuits utilisent $m_1, m_2, \ldots, m_s$ lignes, alors $m_1 + m_2 + \cdots + m_s = 11$ avec tous les $m_i \geqslant 2$.

**Deux dispositions sont équivalentes si et seulement si elles ont les mêmes nombres $m_i$** (à l'ordre près).

- Échanger des lignes ou des colonnes ne casse pas les circuits : ils gardent le même nombre de lignes. Deux dispositions équivalentes ont donc les mêmes $m_i$.
- Réciproquement, si deux dispositions ont les mêmes $m_i$, on range dans chacune les lignes et les colonnes circuit après circuit, en suivant chaque circuit : le circuit de $m$ lignes devient la même figure dans un carré $m \times m$ (deux diagonales voisines). Les deux dispositions deviennent identiques : elles sont équivalentes.

Il reste à compter les façons d'écrire $11$ comme une somme de nombres $\geqslant 2$, sans tenir compte de l'ordre :

- une seule partie : $11$ ;
- deux parties : $9 + 2$ ; $8 + 3$ ; $7 + 4$ ; $6 + 5$ ;
- trois parties : $7 + 2 + 2$ ; $6 + 3 + 2$ ; $5 + 4 + 2$ ; $5 + 3 + 3$ ; $4 + 4 + 3$ ;
- quatre parties : $5 + 2 + 2 + 2$ ; $4 + 3 + 2 + 2$ ; $3 + 3 + 3 + 2$ ;
- cinq parties : $3 + 2 + 2 + 2 + 2$.
Cela fait $1 + 4 + 5 + 3 + 1 = 14$ façons.

**Réponse : $14$ dispositions non équivalentes.**

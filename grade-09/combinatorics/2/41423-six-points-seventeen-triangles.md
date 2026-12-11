---
id: "41423"
title: "Six points et dix-sept triangles"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, construction, alignement, triangle]
adapted_from: null
see_also: ["0153"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35768 ; источник на сайте указан только как «web-сайт»"
  url: "https://problems.ru/view_problem_details_new.php?id=35768"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35768.html"
---

## Statement

Placer six points dans le plan de façon qu'il y ait exactement $17$ triangles dont les trois sommets sont parmi ces six points.

## Hints

1. Si trois des points ne sont jamais alignés, combien y a-t-il de triangles ?
2. Que se passe-t-il quand trois des points sont alignés ?
3. Il faut donc exactement trois triplets de points alignés. Pense aux milieux des côtés d'un triangle.

## Solution

**Sans alignement.** Si trois des six points ne sont jamais alignés, tout choix de trois points donne un triangle. Avec l'ordre, il y a $6 \times 5 \times 4 = 120$ choix, et chaque groupe de trois points est compté $6$ fois : cela fait $20$ triangles.

**Effet d'un alignement.** Chaque triplet de points alignés fait perdre exactement un triangle. Pour passer de $20$ à $17$, il faut donc exactement trois triplets de points alignés (et aucune droite contenant quatre des points, qui ferait perdre $4$ triangles d'un coup).

**Une construction.** Prenons un triangle $ABC$ et les milieux $I$, $J$, $K$ de ses côtés $[BC]$, $[CA]$, $[AB]$. Les triplets alignés sont exactement $\{A, K, B\}$, $\{B, I, C\}$ et $\{C, J, A\}$ : les trois côtés du grand triangle. Aucune autre droite ne contient trois de ces six points (par exemple $I$, $J$, $K$ forment un triangle, et la droite $(AI)$ ne passe par aucun autre des points).

On obtient $20 - 3 = 17$ triangles.

**Réponse : les trois sommets d'un triangle et les milieux de ses trois côtés.**

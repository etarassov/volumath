---
id: "41834"
title: "Colorier avec k + 1 couleurs des points reliés par des segments"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, coloriage, degre, algorithme, algorithme-glouton, demonstration]
adapted_from: null
see_also: ["41919"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35222 ; сайт (без указания источника)"
  url: "https://problems.ru/view_problem_details_new.php?id=35222"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/35222.html"
---

## Statement

Sur une feuille, on a dessiné plusieurs points, et relié certains couples de points par des segments. De **chaque point** partent **au plus $k$ segments** ($k$ est un entier).

Démontrer qu'on peut colorier les points avec $k + 1$ couleurs de façon que deux points reliés par un segment aient toujours des couleurs différentes.

## Hints

1. Colorie les points un par un, dans un ordre quelconque.
2. Quand tu colories un point, combien de ses voisins déjà coloriés peut-il avoir, au plus ?
3. Combien de couleurs sont alors interdites pour ce point ?

## Solution

Numérotons les points dans un ordre quelconque et colorions-les **un par un**, dans cet ordre. Quand vient le tour d'un point $P$, certains de ses voisins (points reliés à $P$ par un segment) sont déjà coloriés. Il y en a au plus $k$, puisque de $P$ partent au plus $k$ segments. Ces voisins utilisent donc **au plus $k$ couleurs** différentes. Comme on dispose de $k + 1$ couleurs, il en reste au moins une qui n'est portée par aucun voisin déjà colorié : on colorie $P$ avec elle.

Tous les points sont ainsi coloriés, et à chaque étape le point colorié a une couleur différente de celle de chacun de ses voisins déjà coloriés. Deux points reliés par un segment sont donc de couleurs différentes : celui qui est colorié en second évite la couleur du premier.

**Conclusion :** $k + 1$ couleurs suffisent.

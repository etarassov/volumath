---
id: "42210"
title: "Une fourmi sur les arêtes d'un cube : 25 passages, puis 20"
grade: 8
theme: coloring
difficulty: 3
duration_min: 20
tags: [coloriage, coloriage-alterne, parite, cube, graphe]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98166 ; олимпиада Название Турнир городов Турнир Номер 14 Дата 1992/1993 вариант Вариант весенний тур, тренировочный вариант, 8-9 класс Задача Номер 4"
  url: "https://problems.ru/view_problem_details_new.php?id=98166"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98166.html"
---
## Statement

Une fourmi se promène sur les arêtes d'un cube en fil de fer, sans jamais faire demi-tour. Peut-il arriver qu'elle soit passée $25$ fois par l'un des sommets et exactement $20$ fois par chacun des sept autres ?

## Hints

1. Colorie les huit sommets du cube en noir et blanc de façon que deux sommets voisins (reliés par une arête) n'aient jamais la même couleur.
2. Quand la fourmi avance d'une arête, que se passe-t-il pour la couleur du sommet où elle se trouve ?
3. Compte les passages par des sommets noirs et les passages par des sommets blancs. De combien peuvent-ils différer, au plus ?

## Solution

**Colorions les sommets en damier.** Colorions un sommet en noir et ses trois voisins en blanc. Les trois sommets qui sont à deux arêtes du premier sont voisins de sommets blancs : on les colorie en noir. Le dernier sommet, opposé au premier, est voisin de ces trois sommets noirs : on le colorie en blanc. On obtient quatre sommets noirs et quatre sommets blancs, et chaque arête relie un sommet noir à un sommet blanc.

**Ce que cela impose à la fourmi.** À chaque déplacement, la fourmi passe d'un sommet noir à un sommet blanc, ou d'un blanc à un noir. Les passages sur les sommets sont donc alternativement noirs et blancs. Quand on compte tous les passages de la fourmi sur les sommets, le nombre de passages par des sommets noirs et celui des passages par des sommets blancs diffèrent donc d'au plus $1$.

**Ce qui est demandé.** Supposons que la fourmi soit passée $25$ fois par un sommet $S$ et $20$ fois par chacun des sept autres. Disons que $S$ est noir (le raisonnement est le même s'il est blanc).

- Passages par des sommets noirs : $25 + 3 \times 20 = 85$.
- Passages par des sommets blancs : $4 \times 20 = 80$.

La différence vaut $5$, qui est plus grand que $1$. C'est impossible.

**Conclusion.** Non, cela ne peut pas arriver.

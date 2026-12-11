---
id: "41331"
title: "Colorier un tableau 8×8 avec des coins de trois couleurs"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, coloriage, principe-multiplicatif, minoration, grille]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 110208 ; Всероссийская олимпиада по математике, 2006, окружной этап, 10 класс, задача 06.4.10.2 (автор Подлипский О.К.)"
  url: "https://problems.ru/view_problem_details_new.php?id=110208"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/110208.html"
---

## Statement

On colorie chaque case d'un tableau $8 \times 8$ avec l'une de trois couleurs. Un **coin** est la
figure de cinq cases obtenue en retirant d'un carré $3 \times 3$ un carré $2 \times 2$ situé dans un
de ses coins : c'est une rangée de trois cases et une colonne de trois cases qui ont une case commune
à un bout. Les coins peuvent être placés dans les quatre orientations.

Un coloriage est **bon** si chaque coin du tableau contient des cases des **trois** couleurs.
Démontrer qu'il y a au moins $6^8$ bons coloriages.

## Hints

1. Regarde un coin : quelle plus petite figure, bien simple, contient-il toujours ?
2. Un coin contient trois cases consécutives dans une même ligne. Comment colorier une ligne pour que
   trois cases consécutives aient toujours trois couleurs différentes ?
3. Combien y a-t-il de façons de colorier ainsi une ligne ? Et pour huit lignes ?

## Solution

Il suffit de **fabriquer** beaucoup de bons coloriages : nous n'avons pas besoin de les compter tous.

**Ce que contient un coin.** Quelle que soit son orientation, un coin est formé d'une rangée de trois cases
d'une même ligne et d'une colonne de trois cases, qui ont une case en commun. Il contient donc toujours
trois cases consécutives d'une même ligne. Si, dans chaque ligne, trois cases consécutives ont toujours
les trois couleurs, alors chaque coin contient bien les trois couleurs.

**Colorier une ligne.** Appelons $A$, $B$, $C$ les trois couleurs, dans un certain ordre, et colorions
les huit cases d'une ligne selon le motif
$$A\ B\ C\ A\ B\ C\ A\ B.$$
Trois cases consécutives de cette ligne portent toujours les trois couleurs. Pour décider de la ligne, il
suffit de choisir quelle couleur est $A$, laquelle est $B$, laquelle est $C$ : c'est un ordre des trois
couleurs, il y a $3 \times 2 \times 1 = 6$ choix. Deux choix différents donnent deux lignes différentes
(les trois premières cases ne sont pas les mêmes).

**Le tableau.** Les huit lignes se colorient indépendamment, chacune de $6$ façons, ce qui donne
$$6 \times 6 \times \cdots \times 6 = 6^8$$
coloriages du tableau, tous différents. Chacun est bon par ce qui précède.

**Conclusion.** Il y a au moins $6^8$ bons coloriages.

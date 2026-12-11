---
id: "42317"
title: "Colorier les bouts d'allumettes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, coloriage, raisonnement-par-l-absurde, contre-exemple, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 104033 ; ВМШ 57 школы, 7 класс, 2005/06, занятие 10 « Спички как игрушки »"
  url: "https://problems.ru/view_problem_details_new.php?id=104033"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/104033.html"
---

## Statement

Des allumettes fines, toutes de même longueur, sont posées sur une table. On veut colorier leurs extrémités de façon que :

- les deux extrémités d'une même allumette aient des **couleurs différentes** ;
- deux extrémités d'allumettes différentes qui **se touchent** aient la **même** couleur.

Est-ce toujours possible

a) avec deux couleurs ?

b) avec trois couleurs ?

## Hints

1. Pour a), trouvez une disposition de quelques allumettes pour laquelle deux couleurs ne suffisent pas.
2. Pour b), pensez à deux « losanges » formés chacun de deux triangles équilatéraux, partageant un sommet et orientés de façon que les deux sommets opposés à ce sommet soient à la distance d'une allumette.
3. Dans un triangle équilatéral, les trois sommets ont trois couleurs différentes. Que dit-on alors des deux sommets opposés d'un tel losange ?

## Solution

**Non, dans les deux cas.** On cherche un assemblage d'allumettes où la coloration est impossible.

**a) Deux couleurs.** Posons trois allumettes en triangle équilatéral. Un coloriage à deux couleurs des trois sommets donne deux sommets de la même couleur ; l'allumette qui joint ces deux sommets a alors deux extrémités de la même couleur, ce qui est interdit.

**b) Trois couleurs.** Posons un assemblage de $11$ allumettes ayant $7$ sommets (voir la figure). Soit $A$ un sommet. Autour de $A$, formons un triangle équilatéral $ABC$ puis un second triangle équilatéral $BCD$ de l'autre côté de $BC$ : le quadrilatère $ABDC$ est un losange de côté une allumette (cinq allumettes). Faisons de même avec un autre losange $AB'D'C'$ obtenu en faisant tourner le premier autour de $A$ d'un angle choisi pour que $D$ et $D'$ soient à distance d'une allumette. On pose enfin une allumette entre $D$ et $D'$. Cela fait $5 + 5 + 1 = 11$ allumettes.

![Un assemblage de onze allumettes : deux losanges partageant le sommet A, et une allumette entre D et D'.](42317-figure-1.svg)

Supposons qu'on ait colorié les sommets avec trois couleurs. Dans le triangle $ABC$, les trois sommets ont trois couleurs différentes (chaque allumette joint deux couleurs différentes). Dans le triangle $BCD$, $D$ a une couleur différente de celles de $B$ et de $C$ : c'est donc la couleur de $A$. De même $D'$ a la couleur de $A$. Mais l'allumette $DD'$ joint alors deux extrémités de la même couleur : contradiction. Ainsi trois couleurs ne suffisent pas pour cet assemblage.

(Les allumettes peuvent se croiser sur la table sans que cela pose problème : seules comptent les extrémités qui se touchent.)

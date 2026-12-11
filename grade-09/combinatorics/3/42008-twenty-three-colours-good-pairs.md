---
id: "42008"
title: "Vingt-trois couleurs sur une feuille : les paires de voisines"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [graphe, minimum, connexite, quadrillage, construction]
adapted_from: null
see_also: ["42007"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97990 ; Турнир городов, 10-й (1988/89), осенний тур, тренировочный вариант, 9-10 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=97990"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/97990.html"
---

## Statement

On colorie les cases d'une feuille quadrillée avec $23$ couleurs, **toutes les $23$ étant utilisées**. Deux cases sont voisines si elles ont un côté commun. Une paire de couleurs est dite **bonne** s'il existe deux cases voisines coloriées avec ces deux couleurs.

Quel est le plus petit nombre possible de paires bonnes ?

## Hints

1. Faites un dessin avec $23$ points, un par couleur, et reliez deux points quand la paire de couleurs est bonne.
2. Prenez deux couleurs quelconques et deux cases de ces couleurs. En allant de l'une à l'autre de case voisine en case voisine, que se passe-t-il sur votre dessin ?
3. Combien faut-il de traits pour relier $23$ points de façon que l'on puisse aller de n'importe lequel à n'importe quel autre ?

## Solution

**Réponse : $22$ paires.**

*Il y a au moins $22$ paires bonnes.* Dessinons $23$ points, un par couleur, et traçons un trait entre deux points quand la paire de couleurs est bonne. Prenons deux couleurs $A$ et $B$, une case $K$ de couleur $A$ et une case $L$ de couleur $B$. On peut aller de $K$ à $L$ en passant de case voisine en case voisine. Chaque fois que l'on passe d'une case à une voisine de **couleur différente**, la paire de ces deux couleurs est bonne, donc un trait relie les deux points correspondants. En suivant ces traits, on va donc de $A$ à $B$ sur le dessin.

Ainsi, sur le dessin, on peut aller de n'importe quel point à n'importe quel autre. Or, pour relier ainsi $23$ points, il faut au moins $22$ traits. (Pour le voir, partez d'un point $A$ et ajoutez les autres points un à un, dans l'ordre où l'on les atteint depuis $A$ : chaque nouveau point est atteint par un nouveau trait, et il y a $22$ points autres que $A$.) Il y a donc au moins $22$ paires bonnes.

*On peut atteindre $22$.* Colorions $22$ cases **sans côté commun deux à deux**, chacune avec une des $22$ premières couleurs (toutes différentes), et toutes les autres cases avec la $23^{\text{e}}$ couleur. Les seules paires de cases voisines de couleurs différentes sont alors formées d'une case spéciale et d'une case de la $23^{\text{e}}$ couleur : les paires bonnes sont exactement les $22$ paires « (couleur $i$, $23^{\text{e}}$ couleur) ». Il y en a $22$.

**Conclusion.** Le nombre minimal de paires bonnes est $22$.

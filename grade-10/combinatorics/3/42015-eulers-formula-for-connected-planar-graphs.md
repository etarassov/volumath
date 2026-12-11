---
id: "42015"
title: "La formule d'Euler : sommets − arêtes + faces = 2"
grade: 10
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, arbre, relation-d-euler, demonstration, recurrence]
adapted_from: null
see_also: ["42013", "2021"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30759 ; Иванов С.В., «Математический кружок», гл. 5 «Графы», № 38"
  url: "https://problems.ru/view_problem_details_new.php?id=30759"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30759.html"
---

## Statement

On dessine dans le plan un graphe **connexe** (on peut aller de n'importe quel sommet à n'importe quel autre en suivant les arêtes), de façon que **deux arêtes ne se croisent jamais** en dehors d'un sommet. Il a $V$ sommets et $E$ arêtes, et il découpe le plan en $F$ régions, la région extérieure (illimitée) comptant pour une.

Montrer la formule d'Euler :
$$V - E + F = 2 .$$

## Hints

1. Essayez d'abord sur de petits exemples : un triangle, un carré avec une diagonale, un point isolé.
2. Quand le dessin contient un cycle, que devient le nombre de régions quand on efface une arête de ce cycle ? Et le nombre $V - E + F$ ?
3. Quand il n'y a plus de cycle, le graphe est un arbre. Combien a-t-il d'arêtes, de régions ?

## Solution

On ne change pas $V$, mais on efface des arêtes **une par une** en choisissant, tant que c'est possible, une arête qui fait partie d'un cycle.

*Effet d'une suppression.* Une arête d'un cycle sépare deux régions différentes : l'une à l'intérieur du cycle, l'autre à l'extérieur. En l'effaçant, ces deux régions n'en forment plus qu'une, et le graphe reste connexe (on le contourne par le reste du cycle). Ainsi $E$ diminue de $1$ et $F$ diminue de $1$ : la quantité $V - E + F$ **ne change pas**.

*Fin du procédé.* On s'arrête quand il n'y a plus de cycle. Le graphe est alors connexe et sans cycle : c'est un arbre. Il ne partage pas le plan : il n'y a qu'une seule région, la région extérieure, donc $F = 1$. Il a $E = V - 1$ arêtes (un arbre à $V$ sommets a $V - 1$ arêtes : on enlève une feuille et son arête, et on recommence). Pour cet arbre,
$$V - E + F = V - (V - 1) + 1 = 2 .$$

Comme la quantité $V - E + F$ n'a pas varié, elle valait déjà $2$ au départ : pour le graphe de l'énoncé, $V - E + F = 2$.

## Going further

Appliquez la formule à un cube : il a $8$ sommets, $12$ arêtes, et son dessin à plat a $6$ faces. On trouve $8 - 12 + 6 = 2$. La formule est la même pour tout polyèdre convexe.

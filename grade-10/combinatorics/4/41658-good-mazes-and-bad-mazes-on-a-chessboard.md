---
id: "41658"
title: "Labyrinthes d'échiquier : y a-t-il plus de bons ou de mauvais ?"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, principe-multiplicatif, echiquier, labyrinthe, complementaire, comparaison]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98398 ; Турнир городов, 15-й, 1993/1994, осенний тур, основной вариант, 8-9 классы (автор Шаповалов А.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98398"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/98398.html"
---

## Statement

On appelle **labyrinthe** un échiquier $8 \times 8$ dans lequel on a placé des cloisons entre certaines paires de cases voisines (une cloison est posée entre deux cases qui ont un côté commun). Une tour ne peut pas traverser une cloison.

Un labyrinthe est **bon** si une tour peut visiter toutes les cases du plateau sans traverser de cloison (en partant de la case de son choix), et **mauvais** sinon.

Y a-t-il plus de labyrinthes bons ou de labyrinthes mauvais ?

## Hints

1. Combien de labyrinthes y a-t-il en tout ? Chaque emplacement de cloison est occupé ou libre.
2. Dans un labyrinthe mauvais, un cas évident : une case est complètement fermée. Pour une case de coin, combien de cloisons faut-il ?
3. Regardez les quatre coins de l'échiquier. Dans quelle proportion des labyrinthes aucun coin n'est-il fermé ?

## Solution

Il y a $2 \times 8 \times 7 = 112$ emplacements possibles de cloison (chaque ligne a $7$ paires de cases voisines horizontales, et de même pour les colonnes). Chacun est occupé ou libre : il y a $N = 2^{112}$ labyrinthes en tout.

**Un coin fermé rend le labyrinthe mauvais.** Une case de coin n'a que deux voisines. Si les deux cloisons correspondantes sont posées, la case est isolée, la tour ne peut pas y aller ni en repartir : le labyrinthe est mauvais.

**Proportion de labyrinthes où un coin donné n'est pas fermé.** Fixons un coin. Les deux cloisons qui l'entourent peuvent être posées ou non : $4$ possibilités, dont $3$ laissent le coin ouvert, et ces deux emplacements ne jouent aucun rôle pour les autres coins. Donc, pour un coin donné, les trois quarts des labyrinthes le laissent ouvert.

Les huit emplacements de cloison autour des quatre coins sont tous différents (les quatre coins sont éloignés les uns des autres). Les quatre événements « le coin est ouvert » sont donc indépendants au sens du comptage : la proportion de labyrinthes dont **aucun** des quatre coins n'est fermé est
$$\left(\frac{3}{4}\right)^4 = \frac{81}{256} < \frac{1}{2}.$$

Un labyrinthe bon n'a aucun coin fermé, donc il y a au plus $\frac{81}{256} N < \frac{N}{2}$ bons labyrinthes. Plus de la moitié des labyrinthes sont mauvais.

**Il y a plus de labyrinthes mauvais que de labyrinthes bons.**

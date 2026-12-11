---
id: "42111"
title: "Une tour qui avance d'une case à la fois"
grade: 8
theme: coloring
difficulty: 3
duration_min: 25
tags: [echiquier, parite, coloriage, circuit, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78246 ; Московская математическая олимпиада, 24-я, 1961, 1 вариант, 8 класс, 1 тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=78246"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78246.html"
---

## Statement

Une tour ne peut avancer que d'une seule case à la fois, vers une case voisine par un côté (en haut, en bas, à gauche ou à droite).

On considère un échiquier rectangulaire d'au moins deux lignes et deux colonnes. Montrer que la tour peut partir d'une case, passer exactement une fois par chacune des autres cases, puis revenir à sa case de départ, **si et seulement si** le nombre de cases de l'échiquier est pair.

## Hints

1. Colorez l'échiquier comme un damier. Que se passe-t-il pour la couleur de la case à chaque coup de la tour ?
2. Pour le sens « nombre pair $\Rightarrow$ c'est possible », essayez avec un échiquier de $4$ lignes et $5$ colonnes. Laissez la première colonne de côté pour le « retour ».
3. Pour que le nombre de cases soit pair, l'un des deux côtés de l'échiquier doit être pair. Dans votre parcours, ce côté doit être celui qui donne le nombre de lignes.

## Solution

**Si le nombre de cases est impair, c'est impossible.** Colorons l'échiquier en noir et blanc comme un damier. À chaque coup, la tour passe sur une case voisine par un côté : elle change donc de couleur. Pour revenir à sa case de départ, donc à la même couleur, elle doit faire un nombre **pair** de coups.

Un tour qui passe exactement une fois par chaque case et revient au départ compte autant de coups que de cases (un coup pour arriver sur chaque case, en comptant le retour au départ). Il faudrait donc un nombre pair de cases.

**Si le nombre de cases est pair, c'est possible.** Si le nombre de cases est pair, l'un des deux côtés est pair. Quitte à tourner l'échiquier, on peut supposer que **le nombre de lignes $m$ est pair** ; il y a $n \geqslant 2$ colonnes. Numérotons les lignes de $1$ à $m$ (de haut en bas) et les colonnes de $1$ à $n$ (de gauche à droite).

- On part de la case de la ligne $1$, colonne $1$ et on parcourt toute la ligne $1$ jusqu'à la colonne $n$.
- On descend d'une case, puis on parcourt la ligne $2$ de la colonne $n$ jusqu'à la colonne $2$, puis on descend et on parcourt la ligne $3$ de la colonne $2$ à la colonne $n$, et ainsi de suite en serpentant, **sans utiliser la colonne $1$** : les lignes paires sont parcourues vers la gauche, les lignes impaires vers la droite.
- Comme $m$ est pair, la dernière ligne $m$ est parcourue vers la gauche et on la termine dans la colonne $2$.
- On passe alors dans la colonne $1$ (ligne $m$) et on **remonte** la colonne $1$ jusqu'à la ligne $2$, puis on retrouve la case de départ (ligne $1$, colonne $1$).

![Parcours de la tour sur un échiquier de 4 lignes et 5 colonnes](42111-figure-1.svg)

Chaque case est visitée une fois : la ligne $1$ (toutes les colonnes), les lignes $2$ à $m$ (colonnes $2$ à $n$), et la colonne $1$ (lignes $2$ à $m$).

**Conclusion : le tour existe exactement quand le nombre de cases est pair.**

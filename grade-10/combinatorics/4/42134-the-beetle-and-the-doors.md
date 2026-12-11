---
id: "42134"
title: "Le scarabée et les portes à sens unique"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe-oriente, quadrillage, connexite, raisonnement-par-l-absurde, algorithme]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67162 ; Турнир городов, 44-й, 2022/23, осенний тур, сложный вариант, 10-11 класс, задача 4 (автор Перепечко А.Ю.)"
  url: "https://problems.ru/view_problem_details_new.php?id=67162"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/67162.html"
---

## Statement

Dans un carré quadrillé d'au moins $2 \times 2$ cases, deux cases voisines par un côté sont séparées par une porte, au départ fermée.

Un scarabée part d'une case et se promène de case en case en passant par les portes. Quand il traverse une porte fermée, il l'**ouvre dans le sens où il va**, et elle reste ouverte : une porte ouverte ne peut plus être traversée que dans ce sens-là.

Montrer que si, à un moment quelconque, le scarabée veut retourner dans sa case de départ, il peut toujours le faire.

## Hints

1. Si le scarabée peut atteindre une porte fermée, qu'a-t-il intérêt à faire ?
2. Appelez $D$ l'ensemble des cases que le scarabée peut atteindre à un moment donné. Que peut-on dire des portes entre $D$ et les autres cases quand il ne reste plus aucune porte fermée à sa portée ?
3. Combien de portes séparent un ensemble de cases du reste du quadrillage ? Qui a ouvert ces portes ?

## Solution

On dit qu'une case est *atteignable* si le scarabée peut y aller en ne traversant que des portes déjà ouvertes, dans le bon sens.

**Le scarabée peut ouvrir toutes les portes qui sont à sa portée.** Tant qu'il y a une porte fermée à côté d'une case atteignable, il va jusqu'à cette case et traverse la porte : elle est maintenant ouverte. À chaque fois le nombre de portes fermées diminue ; ce procédé s'arrête donc. Quand il s'arrête, aucune porte fermée n'est à côté d'une case atteignable.

**Toutes les cases sont alors atteignables.** Notons $D$ l'ensemble des cases atteignables à ce moment-là (sa case actuelle comprise) et $N$ l'ensemble des autres. Supposons que $N$ ne soit pas vide.

- Entre $D$ et $N$, il y a des portes (le quadrillage est d'un seul tenant). Aucune n'est fermée : une porte fermée à côté d'une case de $D$ serait à portée du scarabée.
- Aucune n'est ouverte de $D$ vers $N$ : sinon le scarabée pourrait passer dans $N$, qui ne serait pas hors de portée.
- Toutes ces portes sont donc ouvertes **de $N$ vers $D$**.
- Il y en a **au moins deux** : si l'on ne retirait qu'une porte, on pourrait encore aller de n'importe quelle case à n'importe quelle autre (chaque porte est un côté d'un carré de $2 \times 2$ cases, et on peut contourner la porte par les trois autres côtés du carré). Donc l'ensemble des portes entre $D$ et $N$ ne se réduit pas à une seule.

Chacune de ces portes a été ouverte par le scarabée, qui l'a traversée **de $N$ vers $D$**. Considérons les deux premières portes ouvertes ainsi, à des instants $t_1 < t_2$. Après $t_1$, le scarabée est dans $D$ ; avant $t_2$, il est dans $N$. Entre $t_1$ et $t_2$, il est donc passé de $D$ à $N$ en traversant une porte de $D$ vers $N$. Mais toutes les portes entre $D$ et $N$ sont ouvertes de $N$ vers $D$ : une porte ouverte garde son sens, et elle n'a jamais pu être traversée de $D$ vers $N$. Contradiction.

Donc $N$ est vide : **toutes les cases sont atteignables, en particulier la case de départ.** $\blacksquare$

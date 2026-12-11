---
id: "42117"
title: "Un arbre : n points, n − 1 segments"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [graphe, arbre, recurrence, connexite, demonstration]
adapted_from: null
see_also: ["42136", "42139"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78266 ; Московская математическая олимпиада, 24-я, 1961, 1 вариант, 9 класс, 2 тур, задача 3 (la source renvoie à la задача 31098 б) ; l'énoncé original omet la condition « tous les points sont reliés entre eux », sans laquelle il est faux (deux segments disjoints : 4 points, 2 segments) ; elle est ajoutée ici"
  url: "https://problems.ru/view_problem_details_new.php?id=78266"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78266.html"
---

## Statement

On place $n$ points dans le plan et on les relie par des segments de façon que :

- on puisse aller de n'importe quel point à n'importe quel autre en suivant des segments ;
- deux points quelconques ne soient jamais reliés par deux chemins différents (un chemin ne passe jamais deux fois par le même point).

Montrer que le nombre de segments est exactement $n - 1$.

## Hints

1. Essayez avec $2$, $3$, puis $4$ points. Que remarquez-vous ?
2. Existe-t-il toujours un point d'où ne part qu'un seul segment ? Pensez au plus long chemin possible.
3. Retirez ce point et son segment : la figure obtenue a-t-elle encore les deux propriétés de l'énoncé ?

## Solution

On raisonne par récurrence sur $n$.

Pour $n = 1$, il y a un point et aucun segment : $0 = 1 - 1$.

Soit $n \geqslant 2$, et supposons le résultat vrai pour $n - 1$ points.

**Il y a un point d'où ne part qu'un seul segment.** Les points sont reliés entre eux, donc il existe un chemin d'au moins un segment. Prenons un chemin $P_0, P_1, \ldots, P_k$ **le plus long possible** (sans point répété). Le point $P_0$ n'est relié à aucun point qui n'est pas sur ce chemin (on pourrait allonger le chemin). Il n'est pas non plus relié à un point $P_j$ avec $j \geqslant 2$ : sinon, $P_0$ et $P_j$ seraient reliés par deux chemins différents (le segment direct, et le chemin $P_0 P_1 \ldots P_j$). Donc $P_0$ n'est relié qu'à $P_1$.

**On le retire.** Enlevons $P_0$ et son unique segment. Il reste $n - 1$ points.

- On peut toujours aller d'un point à un autre : un chemin entre deux points restants ne passe jamais par $P_0$, car $P_0$ n'a qu'un seul segment et un chemin qui traverse un point utilise deux segments en ce point.
- Deux points restants ne sont pas reliés par deux chemins différents, sinon ce serait déjà le cas dans la figure de départ.

Par hypothèse de récurrence, il reste $n - 2$ segments. La figure de départ en comptait donc $(n - 2) + 1 = n - 1$. $\blacksquare$

## Going further

Une figure qui a ces deux propriétés s'appelle un **arbre**. Si l'on supprime la première condition (le fait que tout est relié), que devient le nombre de segments ? Par exemple pour deux segments disjoints, $4$ points.

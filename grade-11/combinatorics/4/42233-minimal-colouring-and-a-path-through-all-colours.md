---
id: "42233"
title: "Colorier au minimum, puis trouver un chemin qui passe par toutes les couleurs"
grade: 11
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, coloriage, chemin, demonstration, algorithme]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 105069 ; олимпиада Название Московская математическая олимпиада год Номер 62 Год 1999 вариант Класс 11 задача Номер 5"
  url: "https://problems.ru/view_problem_details_new.php?id=105069"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/105069.html"
---
## Statement

Un coloriage des sommets d'un graphe est dit **correct** si deux sommets reliés par une arête n'ont jamais la même couleur. Un graphe est correctement colorié avec $k$ couleurs, et on ne peut pas le colorier correctement avec moins de $k$ couleurs.

Montrer qu'il existe dans ce graphe un chemin sur lequel on rencontre les $k$ couleurs, **chacune exactement une fois**.

## Hints

1. Numérote les couleurs de $1$ à $k$. Un sommet de couleur $2$ qui n'a aucun voisin de couleur $1$ peut être repeint en couleur $1$. Le coloriage reste-t-il correct ?
2. Fais de même pour la couleur $3$ (repeindre en $2$ ceux qui n'ont pas de voisin de couleur $2$), puis $4$, et ainsi de suite jusqu'à $k$. Pourquoi reste-t-il toujours des sommets de chaque couleur ?
3. Que peut-on dire d'un sommet de couleur $k$ à la fin ? Et de son voisin de couleur $k-1$ ?

## Solution

On numérote les couleurs de $1$ à $k$.

**Une série de repeints.** Pour $i = 2, 3, \ldots, k$ dans cet ordre, on repeint en couleur $i - 1$ tous les sommets de couleur $i$ qui n'ont **aucun** voisin de couleur $i - 1$ (au moment où l'on fait cette étape).

- *Le coloriage reste correct.* Un sommet repeint de $i$ en $i-1$ n'avait aucun voisin de couleur $i-1$ : il ne touche donc pas de sommet de sa nouvelle couleur. Tous les sommets repeints à une même étape passent de $i$ à $i-1$ ; or ils n'étaient pas voisins entre eux (même couleur $i$ avant), donc deux sommets repeints ne sont pas voisins.
- *Il reste toujours $k$ couleurs.* Le coloriage obtenu après chaque étape est correct ; si une couleur disparaissait, on aurait colorié correctement avec moins de $k$ couleurs, ce qui est exclu. Donc, à l'étape $i$, il reste des sommets de couleur $i$ qui n'ont pas été repeints : chacun a un voisin de couleur $i-1$.
- *Un sommet est repeint au plus une fois.* À l'étape $i$ on ne touche qu'à des sommets de couleur $i$, qui deviennent de couleur $i-1$ ; ils ne seront plus touchés ensuite (les étapes suivantes touchent des couleurs plus grandes).

**Un chemin.** À la fin, prenons un sommet $v_k$ de couleur $k$. Il n'a pas été repeint (il serait de couleur $\le k-1$ s'il l'avait été) ; à l'étape $k$, il a été laissé en place parce qu'il avait un voisin $v_{k-1}$ de couleur $k-1$. Ce voisin $v_{k-1}$ n'a pas été repeint à l'étape $k$ (la couleur finale de $v_{k-1}$ est $k - 1$) : s'il avait été repeint de $k$ à $k-1$ à l'étape $k$, il aurait eu une couleur $k$ avant l'étape, c'est-à-dire la même couleur que $v_k$ dans le coloriage de départ, alors qu'ils sont voisins : c'est impossible. Ainsi $v_{k-1}$ avait la couleur $k - 1$ dès le départ et n'a jamais été repeint ; comme il est resté en place à l'étape $k-1$, il a lui-même un voisin $v_{k-2}$ de couleur $k-2$. On recommence le même raisonnement avec $v_{k-1}$ et $v_{k-2}$ (qui sont voisins), et ainsi de suite jusqu'à un sommet $v_1$ de couleur $1$.

Les sommets $v_k, v_{k-1}, \ldots, v_1$ portent chacun une couleur différente et chacun est voisin du suivant : c'est un chemin. De plus ces sommets n'ont pas été repeints, donc leurs couleurs de départ sont les mêmes.

**Conclusion.** Dans le coloriage de départ, ce chemin rencontre chacune des $k$ couleurs exactement une fois.

---
id: "42311"
title: "Effacer des segments pour qu'il en reste trois par nœud"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [quadrillage, double-comptage, minimum, majoration, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78514 ; Московская математическая олимпиада, 27-я, 1964, 7 класс, 1-й вариант, 1-й тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=78514"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/78514.html"
---

## Statement

Sur une feuille, on trace $11$ droites horizontales et $11$ droites verticales. Leurs points d'intersection sont appelés des **nœuds**, et un **segment** est la portion de droite qui joint deux nœuds voisins sur une même droite.

Quel est le plus petit nombre de segments qu'il faut effacer pour qu'en chaque nœud il reste au plus trois segments ?

## Hints

1. Combien de segments partent d'un nœud qui n'est pas au bord du quadrillage ? Il faut en effacer au moins un.
2. Combien de nœuds un segment peut-il « soulager » au maximum ?
3. Pour l'exemple, effacez des segments qui soulagent chacun deux nœuds à la fois, en les alignant bien.

## Solution

**Réponse : $41$ segments.**

**Il faut en effacer au moins $41$.** Un nœud est **intérieur** s'il n'est pas sur le bord de la figure ; il y en a $9 \times 9 = 81$, et chacun est au départ l'extrémité de quatre segments. Pour chacun de ces $81$ nœuds, il faut effacer au moins un des quatre segments qui en partent. Or un segment a deux extrémités : il ne peut soulager que deux nœuds intérieurs au plus. Il faut donc au moins $81 / 2 = \text{40,5}$ segments, c'est-à-dire au moins $41$.

**$41$ suffisent.** Numérotons les droites verticales de $1$ à $11$ de gauche à droite et les droites horizontales de $1$ à $11$ de haut en bas.

- Sur chacune des horizontales numéro $2, 3, \ldots, 10$ (soit $9$ droites), effaçons les segments situés entre les verticales $2$ et $3$, $4$ et $5$, $6$ et $7$, $8$ et $9$ : cela fait $9 \times 4 = 36$ segments. Chacun a ses deux extrémités sur des nœuds intérieurs, et ces segments soulagent tous les nœuds intérieurs des colonnes $2$ à $9$.
- Il reste les nœuds intérieurs de la verticale $10$ (lignes $2$ à $10$). Sur cette verticale, effaçons les segments entre les horizontales $2$ et $3$, $4$ et $5$, $6$ et $7$, $8$ et $9$, puis entre $9$ et $10$ : $5$ segments, qui soulagent les neuf nœuds de $2$ à $10$.

En tout $36 + 5 = 41$ segments sont effacés, et chaque nœud intérieur a perdu au moins un segment : il en reste au plus $3$ en chaque nœud (les nœuds du bord en ont au plus $3$ au départ).

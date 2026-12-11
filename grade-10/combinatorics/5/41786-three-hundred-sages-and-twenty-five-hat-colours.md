---
id: "41786"
title: "Trois cents sages et vingt-cinq couleurs de chapeaux"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 50
tags: [strategie, parite, permutations, invariant, construction]
adapted_from: null
see_also: ["41765"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67032 ; Московская математическая олимпиада, 2022 (85-я), 11 класс, задача 6 ; Турнир городов, 43-й турнир (2021/22), весенний тур, сложный вариант, 10-11 класс, задача 6 (автор А. В. Грибалко)"
  url: "https://problems.ru/view_problem_details_new.php?id=67032"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/67032.html"
---

## Statement

Un sultan réunit $300$ sages et leur propose une épreuve. Il y a des chapeaux de $25$ couleurs différentes, connues des sages à l'avance. Le sultan annonce qu'on va mettre sur la tête de chaque sage un chapeau d'une de ces couleurs, de telle sorte que, si l'on note pour chaque couleur le nombre de chapeaux de cette couleur, ces $25$ nombres soient **tous différents**.

Chaque sage voit les chapeaux de tous les autres, mais pas le sien. Puis, tous en même temps, chacun annonce la couleur qu'il pense avoir sur la tête.

Les sages peuvent-ils se mettre d'accord à l'avance sur une stratégie qui garantisse qu'**au moins $150$** d'entre eux annoncent la bonne couleur ?

## Hints

1. Quelle est la somme des $25$ nombres, s'ils sont tous différents ? Que peut-on en déduire sur ces nombres ?
2. Que peut voir un sage ? Entre quelles deux couleurs hésite-t-il ?
3. Numérotez les couleurs de $0$ à $24$. Que dit la parité du nombre de paires « en désordre » (inversions) d'une disposition des nombres $a_0, \ldots, a_{24}$ quand on échange deux de ces nombres ?

## Solution

**Les nombres de chapeaux.** Les $25$ nombres $a_0, a_1, \ldots, a_{24}$ de chapeaux de chaque couleur sont des entiers positifs ou nuls, tous différents, de somme $300$. Or $0 + 1 + \cdots + 24 = 300$, et c'est la plus petite somme possible pour $25$ entiers différents : donc ces nombres sont exactement $0, 1, \ldots, 24$, dans un certain ordre. Ainsi la répartition réelle est une **permutation** des nombres $0, 1, \ldots, 24$ (on numérote les couleurs de $0$ à $24$ et $a_c$ est le nombre de chapeaux de la couleur $c$).

**Ce que voit un sage.** Un sage compte, parmi les $299$ chapeaux des autres, le nombre de chapeaux de chaque couleur. Son propre chapeau, de couleur $i$, est ajouté à ceux-là pour donner les vrais nombres. Il constate donc que, parmi les nombres qu'il voit, deux couleurs $i$ et $j$ ont le même nombre $k$ de chapeaux visibles, et que tous les autres nombres sont différents. Sa couleur est $i$ ou $j$, et il en déduit deux répartitions possibles :

- soit $a_i = k + 1$ et $a_j = k$ (son chapeau est de couleur $i$) ;
- soit $a_i = k$ et $a_j = k + 1$ (son chapeau est de couleur $j$).

**La parité.** Ces deux répartitions sont des permutations de $0, 1, \ldots, 24$ qui ne diffèrent que par l'échange de deux nombres ($k$ et $k+1$). Or, quand on échange deux nombres d'une ligne, la parité du nombre de paires en désordre (un plus grand à gauche d'un plus petit) change (voir l'exercice 41765). Les deux répartitions possibles ont donc des **parités différentes** : l'une est paire, l'autre impaire.

**La stratégie.** Avant l'épreuve, les sages se numérotent de $1$ à $300$. Les sages de numéro **pair** (il y en a $150$) décident de toujours choisir celle des deux répartitions possibles qui est **paire**, et d'annoncer la couleur correspondante. Les sages de numéro **impair** (il y en a $150$) choisissent toujours celle qui est **impaire**.

La vraie répartition a une parité bien déterminée.

- Si elle est paire, les $150$ sages de numéro pair choisissent la bonne : ils annoncent tous la bonne couleur.
- Si elle est impaire, les $150$ sages de numéro impair annoncent la bonne couleur.

Dans les deux cas, au moins $150$ sages ont raison.

**Réponse : oui, ils le peuvent.**

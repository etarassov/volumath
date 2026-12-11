---
id: "41768"
title: "Les nains, les tasses et la table tournante"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [double-comptage, moyenne, disposition-circulaire, construction, maximum]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 66576 ; Московская математическая олимпиада, 2020 (83-я), 11 класс, задача 3 (автор М. С. Лобанов)"
  url: "https://problems.ru/view_problem_details_new.php?id=66576"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/66576.html"
---

## Statement

Quinze nains sont assis autour d'une table ronde **tournante**. Sur la table sont posées $8$ tasses blanches et $7$ tasses noires. Les nains portent $8$ bonnets blancs et $7$ bonnets noirs. Chaque nain prend la tasse dont la couleur est celle de son bonnet et la pose devant lui. Ensuite, la table tourne d'un angle choisi au hasard (un nombre quelconque de quinzièmes de tour, éventuellement zéro).

Les nains choisissent eux-mêmes comment s'asseoir, mais ne savent pas de combien la table va tourner. Quel est le plus grand nombre de places où la couleur de la tasse et celle du bonnet sont les mêmes qu'ils peuvent **garantir** après la rotation ?

## Hints

1. Écrivez en une ligne les couleurs des tasses, et sous cette ligne ses quinze rotations. Combien de rotations différentes y a-t-il ?
2. Pour une place donnée, dans combien de rotations (autres que l'identité) la tasse de cette place a-t-elle la même couleur que dans la disposition d'origine ?
3. Faites la somme du nombre de coïncidences pour les quatorze rotations non triviales, puis divisez par $14$.

## Solution

Notons $B$ (blanc) et $N$ (noir). Après que chaque nain a posé la tasse de sa couleur, les tasses sont disposées autour de la table exactement comme les bonnets. Puis la table tourne de $k$ quinzièmes de tour, avec $k$ entre $0$ et $14$ : le nombre de places où les couleurs coïncident est le nombre de coïncidences entre la disposition $D$ des bonnets (une ligne de $15$ lettres, vue en cercle) et la même disposition décalée de $k$ crans.

**On ne peut pas garantir plus de $7$.** Quelle que soit la disposition $D$, comptons le nombre total de coïncidences pour les $14$ rotations non triviales ($k = 1, \ldots, 14$).

- Prenons une place où le bonnet est noir. Quand $k$ varie de $0$ à $14$, la tasse qui arrive à cette place est successivement chacune des $15$ tasses de la table, donc chacune des $7$ tasses noires arrive une fois. Une de ces fois est $k = 0$. Cette place est donc « noir contre noir » pour exactement $6$ des $14$ rotations non triviales.
- De même, une place où le bonnet est blanc est « blanc contre blanc » pour $8 - 1 = 7$ rotations non triviales.

Le nombre total de coïncidences sur les $14$ rotations non triviales est donc $7 \times 6 + 8 \times 7 = 98$. En moyenne, cela fait $98 / 14 = 7$ coïncidences par rotation ; il existe donc une rotation avec au plus $7$ coïncidences. Les nains ne peuvent rien garantir de plus que $7$.

**On peut garantir $7$.** Prenons la disposition (dans le sens des aiguilles d'une montre)
$$B\,B\,B\,B\,N\,B\,N\,B\,B\,N\,N\,B\,N\,N\,N.$$
Elle contient bien $8$ lettres $B$ et $7$ lettres $N$. En comparant cette ligne à chacun de ses $14$ décalages non triviaux (c'est un calcul direct, on compte les places où les deux lignes ont la même lettre), on trouve toujours exactement $7$ coïncidences. Avec la rotation nulle, on a $15$ coïncidences. Dans tous les cas, il y en a au moins $7$.

**Réponse : $7$.**

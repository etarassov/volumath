---
id: "41514"
title: "Colorier exactement un tiers du carré"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, coloriage]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65346 ; Заочная олимпиада по теории вероятностей и статистике, 2013, задача 6"
  url: "https://problems.ru/view_problem_details_new.php?id=65346"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/65346.html"
---

## Statement

Un carré est découpé en $9$ petits carrés égaux, et chacun d'eux est coupé en deux triangles par une de ses diagonales, comme sur la figure.

![Un carré découpé en neuf petits carrés, chacun coupé par une diagonale en deux triangles](41514-figure-1.svg)

On veut colorier exactement un tiers de l'aire du grand carré, en coloriant certains des petits triangles en entier (on ne colorie jamais un morceau de triangle).

De combien de façons peut-on le faire ?

## Hints

1. Combien y a-t-il de petits triangles ? Ont-ils tous la même aire ?
2. Combien de triangles faut-il colorier pour couvrir un tiers du carré ?
3. Il reste à compter les façons de choisir ces triangles. Compte d'abord en tenant compte de l'ordre de choix, puis corrige.

## Solution

**Combien de triangles colorier.** Il y a $9 \times 2 = 18$ petits triangles, tous de même aire (chacun est la moitié d'un petit carré). Un tiers du carré correspond donc à $18 : 3 = 6$ triangles. Il faut choisir $6$ triangles parmi les $18$, sans tenir compte de l'ordre.

**Compter avec l'ordre.** Si on choisit les triangles un par un, on a $18$ choix pour le premier, $17$ pour le deuxième, …, $13$ pour le sixième :

$$18 \times 17 \times 16 \times 15 \times 14 \times 13.$$

**Corriger.** Un même ensemble de $6$ triangles a été obtenu autant de fois qu'il y a d'ordres possibles pour ses $6$ éléments, soit $6 \times 5 \times 4 \times 3 \times 2 \times 1 = 720$ fois. Le nombre de coloriages est donc

$$\frac{18 \times 17 \times 16 \times 15 \times 14 \times 13}{720}.$$

On simplifie : $720 = 6 \times 5 \times 4 \times 3 \times 2$, et $18 : 6 = 3$, $15 : (5 \times 3) = 1$, $16 : (4 \times 2) = 2$. Il reste $3 \times 17 \times 2 \times 14 \times 13 = 18\,564$.

**Réponse.** Il y a $18\,564$ façons de colorier exactement un tiers du carré.

## Going further

La direction des diagonales n'a aucune importance : seul compte le fait d'avoir $18$ triangles de même aire. Le nombre trouvé se note $\binom{18}{6}$. Comme choisir les $6$ triangles coloriés revient à choisir les $12$ qui restent blancs, on a aussi $\binom{18}{6} = \binom{18}{12}$.

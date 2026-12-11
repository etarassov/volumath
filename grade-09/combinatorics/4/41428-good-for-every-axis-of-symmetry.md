---
id: "41428"
title: "Une numérotation bonne pour chaque axe de symétrie"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [permutations, symetrie, polygone-regulier, ordre]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79433 ; Московская математическая олимпиада, 46-я (1983), 8 класс, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=79433"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79433.html"
---

## Statement

On écrit les nombres $1, 2, \ldots, 1983$ aux sommets d'un polygone régulier à $1983$ côtés, un nombre par sommet.

Chaque axe de symétrie du polygone passe par un sommet et partage les autres sommets en deux groupes, symétriques l'un de l'autre. On dit que la numérotation est **bonne pour cet axe** si chaque nombre d'un des deux groupes est plus grand que le nombre qui lui est symétrique (le même groupe gagne toutes les comparaisons).

Existe-t-il une numérotation bonne pour tous les axes de symétrie à la fois ?

## Hints

1. Essaie avec un pentagone et les nombres $1$ à $5$.
2. Regarde l'axe qui passe par le sommet $1983$. Appelle $a_1, a_2, \ldots$ les nombres d'un côté et $b_1, b_2, \ldots$ leurs symétriques, en partant du sommet $1983$.
3. Regarde ensuite l'axe qui passe « entre » $1983$ et $a_1$ : il échange $1983$ et $a_1$, $b_1$ et $a_2$, etc.

## Solution

Le polygone a $1983 = 2 \times 991 + 1$ sommets. Chaque axe passe par un sommet et par le milieu du côté opposé.

**Analyse.** Supposons qu'une bonne numérotation existe. Prenons l'axe qui passe par le sommet portant $1983$, et tournons à partir de ce sommet : notons $a_1, a_2, \ldots, a_{991}$ les nombres rencontrés d'un côté, et $b_1, b_2, \ldots, b_{991}$ leurs symétriques, de l'autre côté. Quitte à échanger les noms, le groupe des $a$ gagne :
$$a_1 > b_1, \quad a_2 > b_2, \quad \ldots, \quad a_{991} > b_{991}.$$

Autour du polygone, les sommets se suivent dans l'ordre
$$b_{991}, \ldots, b_2, b_1, 1983, a_1, a_2, \ldots, a_{991},$$
et $a_{991}$ est voisin de $b_{991}$.

Prenons maintenant l'axe qui passe par le sommet $b_{991}$. Il passe aussi par le milieu du côté opposé, c'est-à-dire le côté entre $1983$ et $a_1$. Il échange donc $1983$ et $a_1$, $b_1$ et $a_2$, $b_2$ et $a_3$, …, $b_{990}$ et $a_{991}$. Comme $1983 > a_1$, c'est le groupe contenant $1983$, c'est-à-dire les $b$, qui gagne pour cet axe :
$$b_1 > a_2, \quad b_2 > a_3, \quad \ldots, \quad b_{990} > a_{991}.$$

En mettant bout à bout les deux séries d'inégalités :
$$1983 > a_1 > b_1 > a_2 > b_2 > \cdots > a_{991} > b_{991}.$$
Ce sont $1983$ nombres différents rangés en ordre décroissant : la numérotation est forcément
$$a_1 = 1982, \ b_1 = 1981, \ a_2 = 1980, \ \ldots, \ a_{991} = 2, \ b_{991} = 1.$$
Autrement dit, en partant de $1983$, on descend en alternant d'un côté à l'autre : les nombres pairs d'un côté, les impairs de l'autre.

**Vérification.** Plaçons le polygone sur son cercle circonscrit, et soit $\alpha$ l'angle entre deux sommets voisins, vus du centre. Prenons sur le cercle le point $T$ situé entre le sommet $1983$ et le sommet $a_1 = 1982$, au quart de l'arc qui les sépare, du côté de $1983$.

En tournant à partir de $T$, les sommets se rencontrent dans l'ordre de leur distance à $T$ : le sommet $1983$ (à $\frac{1}{4}\alpha$), puis $1982$ (à $\frac{3}{4}\alpha$ de l'autre côté), puis $1981$ (à $\frac{5}{4}\alpha$), puis $1980$ (à $\frac{7}{4}\alpha$), et ainsi de suite, en alternant les côtés. Autrement dit, **plus un sommet est proche de $T$, plus son nombre est grand.**

Les axes de symétrie font avec le centre des angles multiples de $\frac{1}{2}\alpha$, donc aucun ne passe par $T$. Prenons un axe quelconque : $T$ est strictement d'un côté. Si deux sommets $X$ et $X'$ sont symétriques par rapport à cet axe, celui qui est du même côté que $T$ est plus proche de $T$ que l'autre, donc porte le plus grand nombre. C'est donc toujours la moitié qui contient $T$ qui gagne : la numérotation est bonne pour cet axe.

**Oui, une telle numérotation existe, et elle est unique** (à la symétrie près qui échange les deux côtés) : $1983$ en haut, puis $1982, 1980, \ldots, 2$ d'un côté et $1981, 1979, \ldots, 1$ de l'autre.

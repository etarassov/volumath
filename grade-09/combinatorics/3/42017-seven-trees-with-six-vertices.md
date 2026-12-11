---
id: "42017"
title: "Sept arbres à six sommets : deux sont identiques"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, arbre, principe-des-tiroirs, disjonction-de-cas, denombrement]
adapted_from: null
see_also: ["42013"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30813 ; Генкин С.А., Итенберг И.В., Фомин Д.В., «Ленинградские математические кружки», гл. 13 «Графы-2», № 35"
  url: "https://problems.ru/view_problem_details_new.php?id=30813"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30813.html"
---

## Statement

Un **arbre** est un dessin formé de points (les *sommets*) reliés par des traits (les *arêtes*), dans lequel on peut aller d'un sommet à n'importe quel autre en suivant les traits, sans qu'il y ait de trajet fermé (de « boucle »). Deux arbres sont **identiques** si l'on peut passer de l'un à l'autre en déplaçant les sommets sans toucher aux liens (autrement dit, ils ont exactement la même forme).

Dima a dessiné au tableau sept arbres, chacun ayant six sommets. Montrer que deux d'entre eux sont identiques.

## Hints

1. Combien y a-t-il de formes différentes d'arbres à six sommets ? Si c'est six, on conclut avec le principe des tiroirs.
2. Classez les arbres selon la longueur de leur plus long chemin, mesurée en nombre d'arêtes.
3. Un arbre à six sommets a cinq arêtes. Si le plus long chemin est court, quelles formes sont possibles ?

## Solution

Montrons qu'il n'existe que **six** formes d'arbres à six sommets. Comme Dima en a dessiné sept, le principe des tiroirs donne deux arbres de même forme.

Classons les arbres à six sommets selon la longueur $\ell$ du plus long chemin (en nombre d'arêtes). On a $2 \le \ell \le 5$.

- **$\ell = 5$.** Le plus long chemin passe par les six sommets : l'arbre est une chaîne. **Une** forme (figure, n° 1).
- **$\ell = 2$.** Aucun chemin de trois arêtes : tous les sommets sont voisins d'un même sommet central (un sommet qui a deux voisins différents d'un autre sommet ne laisse que cette possibilité). L'arbre est une « étoile » à cinq branches. **Une** forme (n° 2).
- **$\ell = 3$.** Le plus long chemin est $X - U - V - Y$. Chacun des deux autres sommets doit être accroché à $U$ ou à $V$ : s'il l'était à $X$ ou à $Y$, le chemin s'allongerait, et s'il n'était accroché qu'à l'autre sommet restant, il y aurait un morceau détaché. On les accroche tous les deux à $U$, ou tous les deux à $V$ (cas identiques par symétrie), ou un à chacun. **Deux** formes : un des deux sommets centraux porte $3$ feuilles et l'autre $1$ (n° 3), ou chacun en porte $2$ (n° 4).
- **$\ell = 4$.** Le plus long chemin est $a - b - c - d - e$, et le sixième sommet est accroché à $b$, à $c$ ou à $d$ (s'il l'était à $a$ ou à $e$, le chemin s'allongerait). Les cas $b$ et $d$ sont symétriques. **Deux** formes (n° 5 et 6).

Au total $1 + 1 + 2 + 2 = 6$ formes.

![Les six arbres à six sommets](42017-figure-1.svg)

**Conclusion.** Il y a six formes possibles pour sept arbres : deux arbres ont la même forme.

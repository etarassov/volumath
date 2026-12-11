---
id: "41340"
title: "Triplets de points qui se coupent en un seul point"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [ensembles, maximum, disjonction-de-cas, paires, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78058 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 02.027 ; Московская математическая олимпиада, 1955, 10 класс, тур 2, задача 4 ; la solution imprimée affirme « au plus six » triplets dans le second cas, ce qui est faux (le plan de Fano en a sept) : réponse inchangée, preuve refaite"
  url: "https://problems.ru/view_problem_details_new.php?id=78058"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78058.html"
---

## Statement

On dispose de $1955$ points. On choisit des triplets de ces points (des groupes de trois points) de sorte
que deux triplets quelconques aient **exactement un** point commun. Quel est le plus grand nombre de
triplets qu'on peut choisir ?

## Hints

1. Essaie avec peu de points : $5$ points, $7$ points. Comment obtenir beaucoup de triplets ?
2. Si tous les triplets passent par un même point $A$, que doivent être les deux autres points de chaque
   triplet ?
3. Prends un triplet $\{A, B, C\}$. Chaque autre triplet en contient un seul des trois points. Distingue
   le cas où tous contiennent le même point, et celui où deux points différents sont utilisés.
4. Dans le second cas, montre qu'il y a très peu de triplets.

## Solution

Prenons un triplet $\{A, B, C\}$ de la famille. Chacun des autres triplets a exactement un point commun
avec lui : il contient exactement un des points $A$, $B$, $C$.

**Premier cas : tous les autres triplets contiennent le même point, disons $A$.** Alors tous les triplets
contiennent $A$, et chacun s'écrit $\{A, P, Q\}$. Deux tels triplets ont $A$ en commun, donc **aucun
autre** : les paires $\{P, Q\}$ sont disjointes. Ces paires sont formées avec les $1954$ points différents
de $A$, donc il y en a au plus $1954 / 2 = 977$.

**Ce nombre est atteint.** On groupe $1954$ points (tous sauf $A$) en $977$ paires disjointes, et on
ajoute $A$ à chaque paire : on obtient $977$ triplets qui se coupent deux à deux en $A$ seulement.

**Second cas : les autres triplets n'utilisent pas tous le même point.** Il existe alors un triplet contenant
$A$ et un triplet contenant $B$ (après avoir renommé les points). Notons-les $T_1 = \{A, D, E\}$ et $T_2$.
Le triplet $T_2$ contient $B$ mais ni $A$ ni $C$, et il rencontre $T_1$ en un seul point, qui est $D$ ou $E$ ;
quitte à échanger les noms $D$ et $E$, c'est $D$ : $T_2 = \{B, D, F\}$, avec $F \ne E$.

Soit $T$ un autre triplet de la famille, différent de $\{A, B, C\}$, $T_1$, $T_2$.

- Si $T$ contient $A$ : il rencontre $T_2$ en un seul point, qui n'est pas $B$ (il ne contient qu'un seul des
  points $A, B, C$). Ce n'est pas $D$ non plus, sinon $T$ et $T_1$ auraient les deux points $A$ et $D$ en
  commun. Donc $T$ contient $F$, c'est-à-dire $\{A, F\}$. Deux tels triplets auraient deux points communs :
  il y en a **au plus un**.
- Si $T$ contient $B$ : de même, il rencontre $T_1$ en un seul point, qui n'est pas $A$ ; ce n'est pas $D$
  (sinon $T$ et $T_2$ partageraient $B$ et $D$), donc c'est $E$. Les triplets de ce genre contiennent
  $\{B, E\}$ : il y en a **au plus un**.
- Si $T$ contient $C$ : il rencontre $T_1$ en $D$ ou $E$, et $T_2$ en $D$ ou $F$. Ou bien il contient $D$
  (et alors ni $E$ ni $F$) : deux tels triplets auraient $C$ et $D$ en commun, il y en a **au plus un** ;
  ou bien il contient $E$ et $F$, c'est $\{C, E, F\}$ : **au plus un**.

Au total, il y a au plus $3 + 1 + 1 + 2 = 7$ triplets dans ce cas, bien moins que $977$.

**Conclusion.** Le plus grand nombre de triplets est $977$.

---
id: "42109"
title: "Un cube en fil de fer : combien de morceaux, quelle longueur ?"
grade: 8
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, degre, parite, cube]
adapted_from: null
see_also: ["2023"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31097 ; Иванов С.В., « Математический кружок », глава 5 « Графы », задача 29"
  url: "https://problems.ru/view_problem_details_new.php?id=31097"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31097.html"
---

## Statement

On veut fabriquer l'armature d'un cube : ses $12$ arêtes, chacune de longueur $1 \,\text{cm}$. Chaque morceau de fil est une ligne brisée qui suit les arêtes du cube, sans passer deux fois sur la même arête ; on soude les morceaux entre eux aux sommets.

![Le cube et ses huit sommets](42109-figure-1.svg)

a) Avec combien de morceaux de fil, au minimum, peut-on fabriquer l'armature ?

b) Quelle est la plus grande longueur d'un morceau de fil que l'on peut découper dans cette armature ? (Le morceau suit les arêtes sans passer deux fois sur la même ; on coupe aux sommets.)

## Hints

1. En chaque sommet du cube, combien d'arêtes se rejoignent ? Un morceau de fil qui passe par un sommet sans s'y arrêter y utilise combien d'arêtes ?
2. Combien de sommets le cube a-t-il où le nombre d'arêtes est impair ? Chaque morceau a deux bouts.
3. Pour b), regardez ce qu'il reste de l'armature quand on a retiré le morceau le plus long.

## Solution

En chaque sommet du cube arrivent $3$ arêtes, un nombre impair. Un morceau de fil qui **traverse** un sommet (il y arrive et il en repart) y utilise deux arêtes. Donc, pour un morceau de fil, le nombre d'arêtes utilisées en un sommet est pair, sauf si ce sommet est l'un des deux bouts du morceau.

**a) Au moins quatre morceaux.** Chacun des $8$ sommets a trois arêtes. Si un sommet n'était le bout d'aucun morceau, ses trois arêtes seraient utilisées deux par deux : c'est impossible. Chaque sommet est donc le bout d'au moins un morceau. Comme un morceau n'a que deux bouts, il faut au moins $8 \div 2 = 4$ morceaux.

**Quatre morceaux suffisent.** Avec les notations de la figure, on prend :

- le morceau $A \to B \to C \to D \to A \to E \to F \to G \to H \to D$ (neuf arêtes) ;
- les trois arêtes restantes $BF$, $CG$ et $EH$, chacune formant un morceau.

Cela fait $9 + 3 = 12$ arêtes, chacune une seule fois. **Le minimum est $4$ morceaux.**

**b) Au plus $9\,\text{cm}$.** Prenons un morceau de fil découpé dans l'armature, et regardons ce qu'il reste : les arêtes de l'armature qui ne sont pas dans ce morceau. En un sommet du cube, le morceau utilise un nombre pair d'arêtes, sauf à ses deux bouts. Il y a donc au moins $8 - 2 = 6$ sommets où le morceau utilise un nombre pair d'arêtes (par exemple $0$ ou $2$) ; en ces sommets, il reste $3 - 0 = 3$ ou $3 - 2 = 1$ arêtes, un nombre **impair**, donc au moins une arête.

Ainsi au moins $6$ sommets portent au moins une arête restante. Une arête a deux extrémités, elle touche donc au plus $2$ de ces sommets : il reste **au moins $6 \div 2 = 3$ arêtes**. Le morceau découpé a donc au plus $12 - 3 = 9$ arêtes, soit au plus $9\,\text{cm}$.

Cette longueur est atteinte : le morceau de neuf arêtes du a) convient.

**Réponses : a) $4$ morceaux ; b) $9\,\text{cm}$.**

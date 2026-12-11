---
id: "41251"
title: "Des hochets avec trois perles rouges et sept bleues"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [denombrement, partition, rotation, symetrie, reformulation]
adapted_from: null
see_also: ["41252", "41312"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78489 ; Московская математическая олимпиада, 1963 (7-й класс, 2-й тур, задача 1)"
  url: "https://problems.ru/view_problem_details_new.php?id=78489"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78489.html"
---

## Statement

Une usine fabrique des hochets : un anneau sur lequel sont enfilées trois perles rouges et sept
perles bleues. Deux hochets sont considérés comme identiques si l'on peut passer de l'un à l'autre
en **faisant glisser les perles le long de l'anneau** ou en **retournant** l'anneau.

Combien de hochets différents l'usine peut-elle fabriquer ?

## Hints

1. Les trois perles rouges partagent les sept perles bleues en trois groupes, certains pouvant être vides. Quelle est la somme des tailles de ces groupes ?
2. Quand on fait tourner l'anneau, que deviennent les trois groupes ? Et quand on le retourne ?
3. Avec trois groupes, les rotations donnent les permutations circulaires et le retournement donne les autres : l'ordre des groupes n'a donc plus d'importance.

## Solution

Posons les trois perles rouges sur l'anneau. Elles partagent les $7$ perles bleues en **trois
groupes** (des perles bleues consécutives), de tailles $a$, $b$, $c$, éventuellement nulles, avec
$$a + b + c = 7 .$$
Un hochet est décrit par ces trois nombres, lus dans le sens des aiguilles d'une montre.

- Faire tourner l'anneau change le point de départ de la lecture : $(a, b, c)$ devient $(b, c, a)$ ou $(c, a, b)$.
- Retourner l'anneau lit les groupes dans l'autre sens : $(a, b, c)$ devient $(c, b, a)$, et on obtient avec les rotations les six permutations possibles de $(a, b, c)$.

Deux hochets sont donc identiques si et seulement si leurs triplets $(a, b, c)$ sont les mêmes
**à l'ordre près**. Il reste à compter les façons d'écrire $7$ comme somme de trois entiers positifs
ou nuls, sans tenir compte de l'ordre. En les rangeant du plus grand au plus petit :

$$7 = 7+0+0 = 6+1+0 = 5+2+0 = 5+1+1 = 4+3+0 = 4+2+1 = 3+3+1 = 3+2+2 .$$

Pour n'en oublier aucune, on les a rangées selon le plus grand terme : $7$, $6$, $5$, $4$, puis $3$ ; une fois
ce plus grand terme choisi, on répartit le reste entre deux termes qui ne le dépassent pas (par exemple,
quand le plus grand terme est $5$, il reste $2 = 2+0 = 1+1$). Le plus grand terme ne peut pas être
inférieur à $3$, car $2+2+2 = 6 < 7$.

**L'usine peut fabriquer $8$ hochets différents.**

## Going further

Et avec trois perles rouges et huit perles bleues ?

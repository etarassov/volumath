---
id: "41454"
title: "Quadrilatères convexes parmi n points"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, double-comptage, combinaisons, geometrie-combinatoire, coefficients-binomiaux]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 58316 ; Прасолов В.В., «Задачи по планиметрии», МЦНМО, 2001, гл. 27 «Индукция и комбинаторика», § 2, задача 27.010"
  url: "https://problems.ru/view_problem_details_new.php?id=58316"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/58316.html"
---

## Statement

Dans le plan, on place $n > 4$ points dont trois quelconques ne sont jamais alignés.

Montrer qu'il y a au moins $\dfrac{1}{n-4}\binom{n}{5}$ quadrilatères convexes dont les quatre sommets sont parmi ces points.

## Hints

1. Commence par le cas de $5$ points : montre que parmi cinq points, trois à trois non alignés, on trouve toujours quatre sommets d'un quadrilatère convexe.
2. Pour cela, regarde l'enveloppe convexe des cinq points : un polygone à $3$, $4$ ou $5$ sommets.
3. Ensuite, compte de deux façons les couples (groupe de cinq points, quadrilatère convexe parmi ses points).

## Solution

**Étape 1 : cinq points contiennent un quadrilatère convexe.** Soient cinq points, trois à trois non alignés. L'enveloppe convexe de l'ensemble est un polygone dont les sommets sont certains de ces points.

- Si elle a au moins $4$ sommets, quatre de ces sommets forment un quadrilatère convexe.
- Si elle a $3$ sommets $A$, $B$, $C$, les deux autres points $D$ et $E$ sont à l'intérieur du triangle $ABC$. La droite $DE$ ne passe par aucun sommet (trois points ne sont jamais alignés) et coupe le triangle en deux : elle a d'un côté un sommet, disons $A$, et de l'autre côté les deux autres, $B$ et $C$. Montrons que $B$, $C$, $D$, $E$ sont en position convexe : aucun de ces points n'est à l'intérieur du triangle formé par les trois autres. Les points $B$ et $C$ sont des sommets de $ABC$, donc ne peuvent être à l'intérieur d'un triangle contenu dans $ABC$ (les triangles $CDE$ et $BDE$ en sont). Le point $D$ ne peut pas être à l'intérieur du triangle $BCE$ : ce triangle est situé tout entier du côté de $B$ et $C$ par rapport à la droite $DE$, avec pour seul point sur cette droite le sommet $E$, alors que $D$ est sur la droite $DE$ et n'est pas $E$. De même pour $E$ dans le triangle $BCD$. Donc $B$, $C$, $D$, $E$ sont les sommets d'un quadrilatère convexe.

**Étape 2 : double comptage.** Comptons les couples $(G, Q)$ où $G$ est un groupe de $5$ points et $Q$ un quadrilatère convexe dont les sommets sont dans $G$.

- Il y a $\binom{n}{5}$ groupes $G$, et chacun donne au moins un quadrilatère $Q$ (étape 1). Il y a donc au moins $\binom{n}{5}$ couples.
- Un quadrilatère convexe $Q$ donné est contenu dans exactement $n - 4$ groupes $G$ : on lui ajoute un des $n - 4$ autres points.

Si $q$ est le nombre de quadrilatères convexes, le nombre de couples est $q \times (n-4)$, et donc
$$q \,(n-4) \geq \binom{n}{5}, \qquad q \geq \frac{1}{n-4}\binom{n}{5}.$$

**Il y a au moins $\dfrac{1}{n-4}\binom{n}{5}$ quadrilatères convexes.**

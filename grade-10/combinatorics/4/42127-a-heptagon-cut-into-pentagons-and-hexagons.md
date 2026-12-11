---
id: "42127"
title: "Un heptagone découpé en pentagones et hexagones"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, graphe-planaire, formule-euler, polygone, double-comptage, minoration]
adapted_from: null
see_also: ["42124"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 30805 ; Генкин С.А., Итенберг И.В., Фомин Д.В., « Ленинградские математические кружки », 1994, глава 13 « Графы-2 », задача 27"
  url: "https://problems.ru/view_problem_details_new.php?id=30805"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/30805.html"
---

## Statement

Un heptagone est découpé en pentagones convexes et en hexagones convexes. De plus, chaque sommet de l'heptagone est un sommet d'**au moins deux** polygones de la découpe.

Montrer qu'il y a au moins $13$ pentagones.

On admet la **formule d'Euler** : pour un dessin du plan d'un seul tenant, formé de $S$ points reliés par $A$ lignes qui ne se coupent pas (sauf en leurs extrémités), et qui découpe le plan en $F$ régions, **la région extérieure comprise**,

$$S - A + F = 2 .$$

## Hints

1. Dessinez la découpe comme un graphe : les sommets des polygones sont les points, leurs côtés (éventuellement coupés en morceaux) sont les lignes. En chaque point, combien de lignes arrivent au minimum ?
2. Notez $a$ le nombre de pentagones, $b$ le nombre d'hexagones. Combien y a-t-il de régions ? Que vaut le nombre de côtés de toutes les régions ?
3. Combinez la formule d'Euler, l'inégalité sur les degrés et le compte des côtés.

## Solution

Notons $a$ le nombre de pentagones et $b$ le nombre d'hexagones. Considérons le dessin : ses points $S$ sont les sommets des polygones, ses lignes (au nombre de $A$) sont les morceaux de côtés entre deux sommets consécutifs, et le plan est découpé en $F = a + b + 1$ régions (les $a + b$ polygones et l'extérieur de l'heptagone).

**En chaque point arrivent au moins $3$ lignes.**

- Un sommet de l'heptagone est un sommet d'au moins deux polygones : il y arrive les deux côtés de l'heptagone et au moins une ligne à l'intérieur.
- Un point à l'intérieur de l'heptagone qui est sommet d'un polygone convexe : l'angle de ce polygone en ce point est strictement inférieur à $180^\circ$, donc les autres polygones doivent remplir le reste de l'angle plein : il y a au moins trois lignes.
- Un point d'un côté de l'heptagone qui est sommet d'un polygone : il y arrive les deux morceaux du côté, et au moins une ligne à l'intérieur.

En additionnant, sur tous les points, le nombre de lignes qui y arrivent, on compte chaque ligne deux fois : $2A \geqslant 3S$, soit $S \leqslant \dfrac{2A}{3}$.

**Formule d'Euler.** $2 = S - A + F \leqslant \dfrac{2A}{3} - A + F = F - \dfrac{A}{3}$, donc $A \leqslant 3F - 6 = 3a + 3b - 3$.

**Comptons les côtés des régions.** Un pentagone est bordé par au moins $5$ lignes (ses côtés peuvent être coupés en morceaux), un hexagone par au moins $6$, et l'extérieur par au moins $7$ (le contour de l'heptagone). Chaque ligne borde deux régions, donc

$$2A \geqslant 5a + 6b + 7 .$$

**Conclusion.** Avec $2A \leqslant 6a + 6b - 6$, on trouve

$$5a + 6b + 7 \leqslant 6a + 6b - 6, \qquad \text{donc} \qquad a \geqslant 13 . \qquad \blacksquare$$

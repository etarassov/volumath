---
id: "41161"
title: "Deux angles inscrits sur papier quadrillé"
grade: 10
theme: geometry
difficulty: 1
duration_min: 10
tags: [angle-inscrit, quadrillage, cercle]
adapted_from: null
see_also: ["41163"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Маги и Джинны», листок «Углы в окружности» (К. Т. Гадахабадзе)"
  reference: "mathcool-2026-08-10-ugly-v-okruzhnosti.pdf, задача 1"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-10-ugly-v-okruzhnosti.pdf"
---

## Statement

![Deux cercles tracés sur un quadrillage, avec trois points A, B, C sur chacun et l'angle ABC marqué](41161-figure-1.svg)

Sur du papier quadrillé, on a tracé deux cercles. Les points $A$ et $C$ sont des nœuds du quadrillage, le point $B$ est sur le cercle. Trouver, dans chaque cas, la mesure de l'angle inscrit $\widehat{ABC}$.

## Hints

1. Repère le centre $O$ de chaque cercle sur le quadrillage.
2. Que vaut l'angle au centre $\widehat{AOC}$ ? Regarde les segments $[OA]$ et $[OC]$ : ce sont des demi-diagonales de carrés.
3. Sur quel arc $AC$ l'angle $\widehat{ABC}$ s'appuie-t-il : celui qui contient $B$, ou l'autre ?

## Solution

**a)** Le centre $O$ du cercle est le centre de la case du milieu. Les segments $[OA]$ et $[OC]$ sont les diagonales de deux carrés de $3 \times 3$ demi-cases, l'une dirigée vers le bas à gauche, l'autre vers le bas à droite : elles sont perpendiculaires, donc $\widehat{AOC} = 90^\circ$. L'arc $AC$ qui ne contient pas $B$ mesure donc $90^\circ$, et l'angle inscrit qui s'appuie dessus vaut la moitié :

$$\widehat{ABC} = 45^\circ.$$

**b)** Le centre $O$ est un nœud du quadrillage, et de même $[OA]$ et $[OC]$ sont les diagonales de deux carrés de $2 \times 2$ cases, perpendiculaires : $\widehat{AOC} = 90^\circ$. Mais cette fois $B$ est sur le petit arc $AC$. L'angle $\widehat{ABC}$ s'appuie donc sur le **grand** arc $AC$, celui qui ne contient pas $B$, qui mesure $360^\circ - 90^\circ = 270^\circ$ :

$$\widehat{ABC} = 135^\circ.$$

**À retenir.** Un angle inscrit s'appuie sur l'arc qui ne contient pas son sommet. Quand le sommet est sur le petit arc, l'angle est obtus.

---
id: "41165"
title: "Un pentagone dont un côté est égal au rayon"
grade: 10
theme: geometry
difficulty: 2
duration_min: 15
tags: [angle-inscrit, pentagone, arcs, triangle-equilateral]
adapted_from: null
see_also: ["41163", "41164"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Маги и Джинны», листок «Углы в окружности» (К. Т. Гадахабадзе)"
  reference: "mathcool-2026-08-10-ugly-v-okruzhnosti.pdf, задача 5"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-10-ugly-v-okruzhnosti.pdf"
---

## Statement

Le pentagone $ABCDE$ est inscrit dans un cercle, et son côté $[AE]$ a la même longueur que le rayon du cercle.

Trouver la somme des angles de ce pentagone aux sommets $B$ et $D$.

## Hints

1. Soit $O$ le centre du cercle. Quelle est la nature du triangle $OAE$ ? Combien mesure l'arc $AE$ ?
2. Écris chacun des angles en $B$ et en $D$ comme la moitié d'un arc.
3. En additionnant ces deux arcs, chaque partie du cercle est comptée une fois, sauf une qui l'est deux fois.

## Solution

**Réponse : $210^\circ$.**

Soit $O$ le centre du cercle. Le triangle $OAE$ a ses trois côtés égaux au rayon : il est équilatéral, donc $\widehat{AOE} = 60^\circ$ et l'arc $AE$ (celui qui ne contient pas les autres sommets) mesure $60^\circ$.

Les cinq arcs entre deux sommets voisins, $\text{arc}\,AB$, $\text{arc}\,BC$, $\text{arc}\,CD$, $\text{arc}\,DE$ et $\text{arc}\,EA$, mesurent en tout $360^\circ$.

- L'angle en $B$, $\widehat{ABC}$, s'appuie sur l'arc $CDEA$ : $\widehat{ABC} = \frac{1}{2}\left(\text{arc}\,CD + \text{arc}\,DE + \text{arc}\,EA\right)$.
- L'angle en $D$, $\widehat{CDE}$, s'appuie sur l'arc $EABC$ : $\widehat{CDE} = \frac{1}{2}\left(\text{arc}\,EA + \text{arc}\,AB + \text{arc}\,BC\right)$.

En additionnant, chacun des cinq arcs apparaît une fois, et l'arc $EA$ une seconde fois :

$$\widehat{ABC} + \widehat{CDE} = \frac{1}{2}\left(360^\circ + 60^\circ\right) = 210^\circ.$$

## Going further

1. Montrer de la même façon que dans tout pentagone inscrit, la somme des angles en $B$ et en $D$ vaut $180^\circ$ plus la moitié de l'arc $AE$.

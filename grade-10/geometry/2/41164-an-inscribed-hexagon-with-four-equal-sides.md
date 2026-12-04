---
id: "41164"
title: "Un hexagone inscrit avec quatre côtés égaux"
grade: 10
theme: geometry
difficulty: 2
duration_min: 15
tags: [angle-inscrit, hexagone, arcs, corde]
adapted_from: null
see_also: ["41165"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Маги и Джинны», листок «Углы в окружности» (К. Т. Гадахабадзе)"
  reference: "mathcool-2026-08-10-ugly-v-okruzhnosti.pdf, задача 4"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-10-ugly-v-okruzhnosti.pdf"
---

## Statement

L'hexagone $ABCDEF$ est inscrit dans un cercle. Son angle en $A$ mesure $160^\circ$, et $BC = CD = DE = EF$.

Trouver la mesure de l'angle en $C$ de cet hexagone.

## Hints

1. L'angle $\widehat{FAB}$ est inscrit. Sur quel arc s'appuie-t-il, et combien mesure cet arc ?
2. Des cordes égales sous-tendent des arcs égaux. Combien mesure chacun des arcs $BC$, $CD$, $DE$, $EF$ ?
3. Sur quel arc s'appuie l'angle $\widehat{BCD}$ ?

## Solution

**Réponse : $100^\circ$.**

L'angle $\widehat{FAB} = 160^\circ$ est inscrit et s'appuie sur l'arc $BCDEF$, celui qui ne contient pas $A$. Cet arc mesure donc $2 \times 160^\circ = 320^\circ$.

Les cordes $[BC]$, $[CD]$, $[DE]$, $[EF]$ sont égales, donc elles sous-tendent des arcs égaux. L'arc $BCDEF$ est fait de ces quatre arcs, qui mesurent chacun $320^\circ \div 4 = 80^\circ$.

Ce qui reste du cercle, les arcs $FA$ et $AB$ ensemble, mesure $360^\circ - 320^\circ = 40^\circ$.

L'angle $\widehat{BCD}$ s'appuie sur l'arc $DEFAB$, celui qui ne contient pas $C$ :

$$\text{arc}\,DE + \text{arc}\,EF + \left(\text{arc}\,FA + \text{arc}\,AB\right) = 80^\circ + 80^\circ + 40^\circ = 200^\circ.$$

Donc $\widehat{BCD} = 200^\circ \div 2 = 100^\circ$.

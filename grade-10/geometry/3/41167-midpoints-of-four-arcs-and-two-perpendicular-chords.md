---
id: "41167"
title: "Les milieux de quatre arcs et deux cordes perpendiculaires"
grade: 10
theme: geometry
difficulty: 3
duration_min: 20
tags: [angle-inscrit, arcs, corde, perpendiculaire]
adapted_from: null
see_also: ["41166"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Маги и Джинны», листок «Углы в окружности» (К. Т. Гадахабадзе)"
  reference: "mathcool-2026-08-10-ugly-v-okruzhnosti.pdf, задача 7"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-10-ugly-v-okruzhnosti.pdf"
---

## Statement

On marque quatre points sur un cercle. Ils découpent le cercle en quatre arcs. On relie les milieux de ces quatre arcs par deux cordes qui se coupent.

Démontrer que ces deux cordes sont perpendiculaires.

## Hints

1. Appelle $a$, $b$, $c$, $d$ les mesures des quatre arcs, dans l'ordre. Que vaut $a + b + c + d$ ?
2. Nomme $K$, $L$, $M$, $N$ les milieux des arcs, dans l'ordre, et $X$ le point où se coupent $[KM]$ et $[LN]$. Calcule les angles du triangle $XKL$ en $K$ et en $L$.
3. Chacun de ces deux angles est inscrit : sur quel arc s'appuie-t-il, et combien mesure cet arc en fonction de $a$, $b$, $c$, $d$ ?

## Solution

Appelons $P$, $Q$, $R$, $S$ les quatre points, dans l'ordre sur le cercle, et $a$, $b$, $c$, $d$ les mesures des arcs $PQ$, $QR$, $RS$, $SP$ (ceux qui ne contiennent pas d'autre point marqué). On a $a + b + c + d = 360^\circ$.

Soit $K$, $L$, $M$, $N$ les milieux de ces quatre arcs. Ils sont dans cet ordre sur le cercle, donc les cordes $[KM]$ et $[LN]$ se coupent ; appelons $X$ leur point d'intersection.

Calculons deux angles du triangle $XKL$.

- L'angle $\widehat{XKL} = \widehat{MKL}$ est inscrit et s'appuie sur l'arc $LM$, qui est fait de la moitié de l'arc $QR$ et de la moitié de l'arc $RS$. Il mesure donc $\frac{1}{2}\left(\frac{b}{2} + \frac{c}{2}\right) = \frac{b + c}{4}$.
- De même, $\widehat{XLK} = \widehat{NLK}$ s'appuie sur l'arc $NK$ (qui ne contient pas $L$), fait de la moitié de l'arc $SP$ et de la moitié de l'arc $PQ$. Il mesure $\frac{d + a}{4}$.

La somme des angles du triangle $XKL$ donne

$$\widehat{KXL} = 180^\circ - \frac{b + c}{4} - \frac{a + d}{4} = 180^\circ - \frac{360^\circ}{4} = 90^\circ.$$

**Les deux cordes sont perpendiculaires.**

## Going further

1. Retrouver ce résultat en une ligne avec le théorème : l'angle entre deux cordes qui se coupent est la demi-somme des arcs qu'elles interceptent.

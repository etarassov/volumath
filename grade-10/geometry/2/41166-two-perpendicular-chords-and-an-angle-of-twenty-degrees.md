---
id: "41166"
title: "Deux cordes perpendiculaires et un angle de 20°"
grade: 10
theme: geometry
difficulty: 2
duration_min: 15
tags: [angle-inscrit, perpendiculaire, somme-des-angles]
adapted_from: null
see_also: ["41167"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Маги и Джинны», листок «Углы в окружности» (К. Т. Гадахабадзе)"
  reference: "mathcool-2026-08-10-ugly-v-okruzhnosti.pdf, задача 6"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-10-ugly-v-okruzhnosti.pdf"
---

## Statement

Un cercle passe par les sommets $A$ et $C$ du triangle $ABC$, et recoupe ses côtés $[AB]$ et $[BC]$ en $K$ et $E$. Les segments $[AE]$ et $[CK]$ sont perpendiculaires, et $\widehat{ABC} = 20^\circ$.

Trouver la mesure de l'angle $\widehat{KCB}$.

## Hints

1. Fais une figure et appelle $x$ l'angle cherché $\widehat{KCE}$.
2. Les angles $\widehat{KCE}$ et $\widehat{KAE}$ s'appuient sur le même arc.
3. Soit $P$ le point d'intersection de $[AE]$ et $[CK]$. Calcule l'angle $\widehat{AEB}$ à l'aide du triangle $PEC$, puis écris la somme des angles du triangle $ABE$.

## Solution

**Réponse : $35^\circ$.**

Notons $x = \widehat{KCB} = \widehat{KCE}$, et $P$ le point d'intersection de $[AE]$ et $[CK]$.

- Les angles inscrits $\widehat{KAE}$ et $\widehat{KCE}$ s'appuient sur le même arc $KE$, donc $\widehat{BAE} = \widehat{KAE} = x$.
- Dans le triangle $PEC$, rectangle en $P$, on a $\widehat{PEC} = 90^\circ - x$. Les points $B$, $E$, $C$ sont alignés, donc $\widehat{AEB} = 180^\circ - \widehat{AEC} = 180^\circ - (90^\circ - x) = 90^\circ + x$.
- La somme des angles du triangle $ABE$ donne

$$20^\circ + x + (90^\circ + x) = 180^\circ, \quad \text{donc} \quad 2x = 70^\circ.$$

L'angle cherché mesure $\widehat{KCB} = 35^\circ$.

**Avec les arcs.** L'angle entre deux cordes qui se coupent est la demi-somme des arcs qu'elles interceptent, et l'angle entre deux sécantes issues d'un point extérieur en est la demi-différence :

$$90^\circ = \frac{1}{2}\left(\text{arc}\,AC + \text{arc}\,KE\right) \quad \text{et} \quad 20^\circ = \frac{1}{2}\left(\text{arc}\,AC - \text{arc}\,KE\right).$$

D'où $\text{arc}\,KE = 70^\circ$ et $\widehat{KCE} = 35^\circ$.

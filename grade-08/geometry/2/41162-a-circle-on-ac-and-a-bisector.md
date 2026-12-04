---
id: "41162"
title: "Un cercle de diamètre [AC] et une bissectrice"
grade: 8
theme: geometry
difficulty: 2
duration_min: 10
tags: [cercle-de-diametre, bissectrice, triangle-isocele, cas-d-egalite]
adapted_from: null
see_also: ["41168"]
same_as: []
created: 2026-12-04
source:
  name: "MathCool, Грузия, август 2026 г., группа «Маги и Джинны», листок «Углы в окружности» (К. Т. Гадахабадзе)"
  reference: "mathcool-2026-08-10-ugly-v-okruzhnosti.pdf, задача 2"
  url: ""
  original_language: "ru"
  local_copy: "sources/originals/mathcool/mathcool-2026-08-10-ugly-v-okruzhnosti.pdf"
---

## Statement

Le cercle de diamètre $[AC]$ coupe le côté $[AB]$ du triangle $ABC$ en un point $K$, et $\widehat{ACK} = \widehat{BCK}$.

Démontrer que le triangle $ABC$ est isocèle.

## Hints

1. Le point $K$ est sur le cercle de diamètre $[AC]$. Que peut-on dire de l'angle $\widehat{AKC}$ ?
2. La droite $(CK)$ est donc à la fois une hauteur et une bissectrice du triangle $ABC$.
3. Compare les triangles $AKC$ et $BKC$.

## Solution

Le point $K$ est sur le cercle de diamètre $[AC]$, donc le triangle $AKC$ est rectangle en $K$ : $\widehat{AKC} = 90^\circ$. Comme $K$ est sur le segment $[AB]$, on a aussi $\widehat{BKC} = 90^\circ$.

Comparons les triangles $AKC$ et $BKC$ :

- ils ont le côté $[CK]$ en commun ;
- les angles en $C$ sont égaux : $\widehat{ACK} = \widehat{BCK}$, par hypothèse ;
- les angles en $K$ sont égaux : tous deux sont droits.

Ils ont un côté égal et les deux angles qui touchent ce côté égaux, donc ils sont égaux. En particulier $CA = CB$.

**Le triangle $ABC$ est isocèle en $C$.**

---
id: "41424"
title: "Les parallélogrammes d'un réseau de droites"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [denombrement, combinaisons, paires, quadrillage, reformulation]
adapted_from: null
see_also: ["3617"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60397 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», 2002, гл. 2 «Комбинаторика», § 3, задача 02.063"
  url: "https://problems.ru/view_problem_details_new.php?id=60397"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60397.html"
---

## Statement

On coupe un parallélogramme par deux familles de droites : $m$ droites parallèles à l'un de ses côtés, et $m$ droites parallèles à l'autre côté. On obtient un réseau de petits parallélogrammes.

Combien de parallélogrammes, petits ou grands, peut-on voir dans cette figure ? On compte tous ceux dont les quatre côtés sont portés par les droites de la figure, y compris le parallélogramme de départ.

## Hints

1. Un parallélogramme de la figure est déterminé par deux droites de chaque famille.
2. Attention : chaque famille ne contient pas $m$ droites, mais $m + 2$, car les côtés du parallélogramme de départ en font partie.

## Solution

Chaque famille de droites parallèles contient les $m$ droites tracées et les deux côtés du parallélogramme de départ qui leur sont parallèles : $m + 2$ droites en tout.

Un parallélogramme de la figure a deux côtés portés par deux droites de la première famille et deux côtés portés par deux droites de la seconde famille. Inversement, deux droites de chaque famille délimitent exactement un parallélogramme. Il suffit donc de choisir une paire de droites dans chaque famille.

Le nombre de paires parmi $m + 2$ droites est $\frac{(m+2)(m+1)}{2}$. Le nombre de parallélogrammes est donc
$$\left( \frac{(m+1)(m+2)}{2} \right)^2.$$

Par exemple, avec $m = 1$ (une droite de chaque sorte, qui découpe le parallélogramme en $4$), on trouve $3^2 = 9$ parallélogrammes : les $4$ petits, $4$ formés de deux petits, et le grand.

**Il y a $\left( \frac{(m+1)(m+2)}{2} \right)^2$ parallélogrammes.**

## Going further

C'est exactement le problème des rectangles d'un quadrillage, déguisé : un quadrillage est un réseau de droites horizontales et verticales, et seule compte la structure « deux familles de parallèles ».
